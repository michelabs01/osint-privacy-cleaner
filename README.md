# 🛡️ OSINT Privacy Cleaner: Riprenditi i tuoi dati personali dal web

> **Laboratorio pratico di autodifesa digitale per individuare e cancellare le proprie tracce dai database commerciali, senza pagare abbonamenti.**

---

## 🤔 Di cosa stiamo parlando? (Spiegato semplice)
Ti sei mai chiesto come mai, pochi giorni dopo aver cercato un preventivo per un'assicurazione o aver ordinato un pacco online, inizi a ricevere **chiamate da call center sconosciuti**, SMS sospetti o pubblicità fin troppo precise?

La risposta ha un nome preciso: **Data Broker** (intermediari di dati). Sono aziende invisibili al grande pubblico che raccolgono, incrociano e rivendono informazioni su di te (numero di telefono, indirizzo, fornitore luce/gas, interessi) creando un profilo digitale completo da vendere ad agenzie di marketing e telemarketing.

### 💡 Esempi nella vita di tutti i giorni
* **La chiamata del call center "che sa troppo":** Ti chiamano proponendoti un cambio operatore luce/gas e conoscono già nome, indirizzo e attuale fornitore grazie a una lista acquistata da un data broker.
* **Lo spam infinito dopo una singola iscrizione:** Ti registri per un buono sconto online e, nelle righe minuscole della privacy, accetti la "cessione a partner commerciali". La tua email finisce subito in decine di database.
* **Il passato che non passa:** Cerchi il tuo nome su Google e trovi vecchi annunci o profili abbandonati ancora visibili a chiunque.

---

## 🚨 Dal furto di dati alla truffa: i 5 raggiri telefonici più diffusi oggi
1. **La voce clonata con l'IA (Voice Cloning):** Bastano pochi secondi della voce di un familiare per clonarla e simulare una finta emergenza con richiesta urgente di denaro.
2. **Il finto operatore Luce e Gas (Acea, Enel, ARERA):** Conoscono già indirizzo e gestore, e ti spingono ad accettare un nuovo contratto al telefono per evitare "aumenti obbligatori".
3. **Il finto pacco o rimborso Amazon / Corrieri:** Avvisano di un ordine sospetto o di oneri doganali da pagare, chiedendo i dati della carta.
4. **Il falso allarme da Banca o Polizia Postale (Spoofing):** Sul display compare il **vero numero** della tua banca falsificato e ti chiedono di spostare i soldi su un "conto sicuro" o dettare codici OTP.
5. **La chiamata muta o il "finto curriculum" su WhatsApp:** Chiamate mute per verificare se il numero è attivo o messaggi registrati per proporti finti lavori online.

## 🛡️ Come comportarsi al telefono: 5 regole d'oro
* **Non dire mai "Sì" per primo:** Rispondi sempre con **"Pronto?"** o **"Chi parla?"**.
* **Non confermare mai i tuoi dati:** Se chiedono *"Lei è il signor Mario Rossi?"*, rispondi *"Chi me lo chiede e per quale motivo?"*.
* **Mai fornire codici al telefono:** Nessun ente chiede mai codici POD/PDR, password o codici OTP via telefono.
* **Crea una "parola d'ordine" in famiglia:** Stabilisci una parola segreta con i familiari stretti per smascherare eventuali clonazioni vocali con IA.
* **Riattacca e richiama tu:** In caso di avvisi urgenti, riattacca e chiama il numero verde ufficiale sulla bolletta o sulla carta.

---

## 📞 Come arginare i disturbatori telefonici
1. **Registro Pubblico delle Opposizioni (RPO):** Vai su **[registrodelleopposizioni.it](https://registrodelleopposizioni.it)** e iscrivi il tuo numero tramite **SPID** o **CIE** per annullare i consensi passati (attivo entro 15 giorni).
2. **Su Android (Telefono di Google):** App **Telefono** > **Tre puntini** > **Impostazioni** > **ID chiamante e spam** > attiva **Visualizza ID chiamante e spam** e **Filtro chiamate spam**.
3. **Su iPhone (iOS):** **Impostazioni** > **App** > **Telefono** > attiva **Silenzia numeri sconosciuti**.

## ⚖️ Servizi a pagamento vs. Fai-da-te (GDPR)
In Europa il **GDPR (Art. 17 - Diritto all'oblio)** ti garantisce il diritto di cancellazione **gratuitamente** e obbliga le aziende a rispondere entro **30 giorni**.

| Caratteristica | Servizi Commerciali | Questo Lab (`michelabs01`) |
| :--- | :--- | :--- |
| **Costo** | 70€ – 150€ / anno | **0€ (Gratuito)** |
| **Privacy** | Consegni i tuoi dati a un'azienda esterna | **I tuoi dati restano solo sul tuo PC** |
| **Efficacia in UE/Italia** | Tarati principalmente sul mercato USA | **Mirati su normativa GDPR e PEC** |

---

## 🛠️ Il Laboratorio Pratico (`michelabs01`)

> 🔒 **Sicurezza Operativa (OpSec):** Tutti gli esempi e gli screenshot utilizzano l'identità fittizia di **Mario Rossi** (`mario.rossi@example.com`). Il file `config.yaml` è inserito nel `.gitignore` per proteggere i tuoi dati reali.

### Installazione e Configurazione
```bash
git clone https://github.com/michelabs01/osint-privacy-cleaner.git
cd osint-privacy-cleaner
pip install -r requirements.txt
cp config.example.yaml config.yaml
```

### Fase 1: Ricognizione Passiva (`osint_recon.py`)
```bash
python3 src/osint_recon.py
```
![Fase 1 OSINT Recon](assets/fase1_osint_recon.png)

### Fase 2: Generazione Istanze Legali GDPR (`gdpr_generator.py`)
```bash
python3 src/gdpr_generator.py
```
![Fase 2 GDPR Generator](assets/fase2_gdpr_generator.png)

---


### Fase 3: Invio PEC/SMTP e Controllo Scadenze Garante
Esegui python3 src/mail_dispatcher.py per inviare le istanze via PEC e generare i reclami al Garante dopo 30 giorni.

![Fase 3 Mail Dispatcher](assets/fase3_mail_dispatcher.png)

---

#### Esempio di Reclamo al Garante generato dopo 30 giorni
![Reclamo Garante Privacy](assets/fase4_reclamo_garante.png)

---
*Disclaimer: Progetto a scopo puramente educativo e di autodifesa digitale (Reg. UE 2016/679).*

## 📄 Moduli Pronti da Scaricare (Senza usare Python)
Se non vuoi usare il terminale, nella cartella **[moduli_pronti_da_scaricare](moduli_pronti_da_scaricare/)** trovi 3 modelli Word/Testo già impaginati con istruzioni passo-passo:
1. **01_Istanza_Cancellazione_GDPR.txt** – Da inviare all azienda per chiedere la cancellazione.
2. **02_Sollecito_Mancata_Risposta.txt** – Da inviare se non rispondono dopo 30 giorni.
3. **03_Reclamo_Garante_Privacy.txt** – Modulo ufficiale da inviare via PEC al Garante della Privacy.

---

