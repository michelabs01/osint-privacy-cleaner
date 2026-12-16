import os, csv, json, smtplib, ssl
from email.message import EmailMessage
from datetime import datetime
import yaml

def load_cfg():
    p = "config.yaml" if os.path.exists("config.yaml") else "config.example.yaml"
    return yaml.safe_load(open(p, "r", encoding="utf-8"))

def send_email(smtp_cfg, to_addr, subject, body):
    if not smtp_cfg.get("enabled", False):
        return "SIMULATA (DRY-RUN)"
    msg = EmailMessage()
    msg["From"] = smtp_cfg["sender_email"]
    msg["To"] = to_addr
    msg["Subject"] = subject
    msg.set_content(body)
    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_cfg["server"], smtp_cfg["port"], context=ctx) as s:
        s.login(smtp_cfg["sender_email"], smtp_cfg["password"])
        s.send_message(msg)
    return "INVIATA"

def check_overdue_and_dispatch():
    print("\n" + "="*64)
    print("  OSINT PRIVACY CLEANER - FASE 3: DISPATCHER & CONTROLLO GARANTE")
    print("="*64)
    cfg = load_cfg()
    p = cfg["user_profile"]
    brokers = {b["name"]: b for b in json.load(open("brokers.json", encoding="utf-8"))}
    csv_path = "logs/tracking_status.csv"
    comp_dir = cfg["settings"]["complaints_dir"]
    os.makedirs(comp_dir, exist_ok=True)
    garante_tpl = open("templates/garante_reclamo_it.txt", encoding="utf-8").read()

    rows = list(csv.DictReader(open(csv_path, encoding="utf-8")))
    today = datetime.now().date()

    for r in rows:
        name = r["Azienda"]
        b_info = brokers.get(name, {})
        target = b_info.get("pec_email") or r["Email_DPO"]
        safe = name.split()[0].lower().replace("/", "_")
        req_file = os.path.join(cfg["settings"]["output_dir"], f"gdpr_request_{safe}.txt")

        if r["Stato"] == "DA INVIARE" and os.path.exists(req_file):
            body = open(req_file, encoding="utf-8").read()
            status = send_email(cfg["smtp_settings"], target, f"Istanza GDPR - {p['full_name']}", body)
            r["Stato"] = status
            print(f"[->] {name[:32]:<32} | Dest: {target:<28} | {status}")

        deadline = datetime.strptime(r["Scadenza_30gg"], "%Y-%m-%d").date()
        if today > deadline and r["Stato"] not in ["CHIUSA", "RECLAMO_GENERATO"]:
            c_file = os.path.join(comp_dir, f"reclamo_garante_{safe}.txt")
            c_txt = garante_tpl.format(
                full_name=p["full_name"], address=p["address"],
                tax_id_hint=p.get("tax_id_hint", "N/D"), email=p["email"],
                phone=p["phone"], request_date=r["Data_Invio"],
                company_name=name, target_email=target,
                current_date=today.strftime("%d/%m/%Y")
            )
            open(c_file, "w", encoding="utf-8").write(c_txt)
            r["Stato"] = "RECLAMO_GENERATO"
            print(f"[!] SCADUTA (>30gg): {name} -> Generato reclamo Garante: {c_file}")

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["Azienda", "Email_DPO", "Data_Invio", "Scadenza_30gg", "Stato"])
        w.writeheader()
        w.writerows(rows)
    print("="*64 + "\n")

if __name__ == "__main__":
    check_overdue_and_dispatch()
