import sqlite3, smtplib, datetime
from email.message import EmailMessage
from asyncua.sync import Client

OPC_URL = "opc.tcp://192.168.10.21:4840"
DB = "/home/prod/supervision.db"
SMTP_PASSWORD = "Prod2024!"
CADENCE_NOMINALE = 12000  # bouteilles par heure

def main():
    # 1. Lecture de l'automate
    client = Client(OPC_URL)
    client.connect()
    produites = client.get_node("ns=2;s=L1.Compteur.Total").read_value()
    rebuts = client.get_node("ns=2;s=L1.Compteur.Rebuts").read_value()
    temps_marche = client.get_node("ns=2;s=L1.TempsMarche").read_value()  # minutes
    temps_requis = client.get_node("ns=2;s=L1.TempsRequis").read_value()  # minutes
    client.disconnect()

    # 2. Calcul du TRS
    dispo = temps_marche / temps_requis
    perf = produites / (CADENCE_NOMINALE * temps_marche / 60)
    qualite = (produites - rebuts) / produites
    trs = dispo * perf * qualite

    # 3. Enregistrement en base
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS trs (ts TEXT, ligne TEXT, valeur REAL)")
    con.execute("INSERT INTO trs VALUES (?, 'L1', ?)",
                (datetime.datetime.now().isoformat(), trs))
    con.commit()
    con.close()

    # 4. Alerte par e-mail
    if trs < 0.65:
        msg = EmailMessage()
        msg["Subject"] = f"TRS L1 bas : {trs:.0%}"
        msg["From"] = "supervision@eauxduplateau.fr"
        msg["To"] = "chef.equipe@eauxduplateau.fr"
        msg.set_content(f"Le TRS de la ligne 1 est de {trs:.0%}.")
        with smtplib.SMTP("smtp.eauxduplateau.fr", 587) as s:
            s.starttls()
            s.login("supervision", SMTP_PASSWORD)
            s.send_message(msg)

if __name__ == "__main__":
    main()