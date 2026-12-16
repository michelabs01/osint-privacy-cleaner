import os
import urllib.parse
import yaml

def load_config():
    config_file = "config.yaml" if os.path.exists("config.yaml") else "config.example.yaml"
    print(f"[*] Caricamento profilo da: {config_file}")
    with open(config_file, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def generate_dorks(profile):
    name = profile.get("full_name", "")
    email = profile.get("email", "")
    phone = profile.get("phone", "")
    phone_clean = phone.replace("+39", "").replace(" ", "").strip()

    return {
        "Nome e Cognome esatti": f'"{name}"',
        "Elenchi Telefonici (IT)": f'"{name}" site:paginebianche.it OR site:paginegialle.it',
        "Email sul Web": f'"{email}"',
        "Email in PDF / XLS / DOC": f'"{email}" filetype:pdf OR filetype:docx',
        "Email su Pastebin / Leak": f'"{email}" site:pastebin.com OR site:ghostbin.com',
        "Telefono (Internazionale)": f'"{phone}"',
        "Telefono (Nazionale)": f'"{phone_clean}"'
    }

def main():
    print("\n" + "="*62)
    print("  OSINT PRIVACY CLEANER - FASE 1: RICOGNIZIONE PASSIVA")
    print("="*62)

    config = load_config()
    profile = config.get("user_profile", {})
    dorks = generate_dorks(profile)

    print(f"\n[+] Target: {profile.get('full_name')} | {profile.get('email')}")
    print("[*] Apri questi link per verificare dove compaiono i dati:\n")

    for label, query in dorks.items():
        encoded_q = urllib.parse.quote(query)
        url = "https://google.com" + "/search?q=" + encoded_q
        print(f" -> {label}:")
        print(f"    {url}")

    print("="*62)
    print("[!] Verifica anche su: https://haveibeenpwned.com")
    print("="*62 + "\n")

if __name__ == "__main__":
    main()
