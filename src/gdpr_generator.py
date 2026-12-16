import os, json, csv
from datetime import datetime, timedelta
import yaml

def load_data():
    cfg_path = "config.yaml" if os.path.exists("config.yaml") else "config.example.yaml"
    with open(cfg_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    with open("brokers.json", "r", encoding="utf-8") as f:
        brokers = json.load(f)
    with open("templates/gdpr_erasure_it.txt", "r", encoding="utf-8") as f:
        template = f.read()
    return config, brokers, template

def main():
    print("\n" + "="*62)
    print("  OSINT PRIVACY CLEANER - FASE 2: GENERATORE ISTANZE GDPR")
    print("="*62)
    config, brokers, template = load_data()
    p = config["user_profile"]
    out_dir = config["settings"]["output_dir"]
    os.makedirs(out_dir, exist_ok=True)
    today = datetime.now()
    deadline = today + timedelta(days=30)
    csv_path = "logs/tracking_status.csv"

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Azienda", "Email_DPO", "Data_Invio", "Scadenza_30gg", "Stato"])
        for b in brokers:
            safe = b["name"].split()[0].lower()
            fp = os.path.join(out_dir, f"gdpr_request_{safe}.txt")
            txt = template.format(
                company_name=b["name"], full_name=p["full_name"],
                address=p["address"], email=p["email"], phone=p["phone"],
                tax_id_hint=p.get("tax_id_hint", "N/D"),
                current_date=today.strftime("%d/%m/%Y")
            )
            open(fp, "w", encoding="utf-8").write(txt)
            w.writerow([b["name"], b["dpo_email"], today.strftime("%Y-%m-%d"), deadline.strftime("%Y-%m-%d"), "DA INVIARE"])
            print(f"[+] Generata istanza: {b['name']} -> {fp}")

    print("="*62)
    print(f"[*] Registro scadenze (30 gg) salvato in: {csv_path}\n")

if __name__ == "__main__":
    main()
