"""Legge il PDF delle sedi Erasmus della Facoltà di Economia e scrive erasmus-economia.js.

È un PDF diverso da quello di I3S: altre colonne, niente «CdS consigliati», niente dipartimento, e le righe lunghe
continuano nella pagina dopo. Ci sono due tabelle una dopo l'altra (con colonne larghe in modo diverso), anche nella stessa pagina.
Prima si preparano le parole e le immagini del PDF in una cartella di lavoro (come per leggi_destinazioni.py):
    pdftotext -bbox -enc UTF-8 economia.pdf lavoro/parole.html
    pdftoppm -r 144 -gray economia.pdf lavoro/g
Poi:
    python leggi_economia.py lavoro ../../erasmus-economia.js
"""
import glob
import html
import json
import os
import re
import sys

import numpy as np
from PIL import Image

from leggi_destinazioni import nome_leggibile, persona, unisci

CARTELLA = os.path.dirname(os.path.abspath(__file__))
COLONNE = ["sca", "iso", "codice", "nome", "cognome", "nomeDocente", "area", "nomeArea", "nazione", "posti", "durata", "livello", "lingua", "info"]
# bordi delle colonne in punti: la prima tabella e la seconda (che ha la linea a 206 tra istituzione e docente)
BORDI_PRIMA = [57, 84, 98, 146, 269, 318, 375, 398, 444, 500, 536, 560, 582, 730, 780]
BORDI_SECONDA = [57, 84, 98, 144.5, 206, 249, 282, 304, 350.5, 392, 428, 452, 475, 532, 836]

LINGUE = {"English": "inglese", "German": "tedesco", "French": "francese", "Spanish": "spagnolo", "Portuguese": "portoghese", "Catalano": "catalano",
          "Greek": "greco", "Slovenian": "sloveno", "Polish": "polacco", "Norwegian": "norvegese", "Olandese": "olandese", "Dutch": "olandese",
          "Italian": "italiano", "Czech": "ceco", "Croatian": "croato", "Hungarian": "ungherese", "Romanian": "romeno", "Swedish": "svedese",
          "Finnish": "finlandese", "Slovak": "slovacco"}

# le nazioni come le scrive il PDF di I3S (e come le conoscono erasmus-luoghi.js e le traduzioni)
NAZIONI = {"REPUBBLICA CECA": "Repubblica Ceca", "REGNO UNITO": "Regno Unito"}

# sigle e parole che nome_leggibile() non sa scrivere (nel PDF i nomi sono quasi tutti in maiuscolo)
NOMI = [(" Sl (Cunef)", " (CUNEF)"), ("(Uned)", "(UNED)"), ("Educacion A Distancia", "Educación a Distancia"), ("Ism International", "ISM International"),
        ("Gmbh - Gemeinnuetzige", "gGmbH - Gemeinnützige"), ("Hwr-Hochschule Fur", "HWR - Hochschule für"), ("Srh Hochschule", "SRH Hochschule"),
        ("Tu Dresden", "TU Dresden"), ("Ebs - Ecole", "EBS - Ecole"), ("Cy Cergy", "CY Cergy"), ("Der Wirtschaft Fur Management Ggmbh", "der Wirtschaft für Management gGmbH"),
        ("(Fupl)", "(FUPL)"), ("Nebrissensis Sa", "Nebrissensis"), ("Comercial Y Marketing Esic", "Comercial y Marketing ESIC"), ("Superiores E Investigacion Esic", "Superiores e Investigación ESIC"),
        ("[former Sf TAMPERE01]", "[former SF TAMPERE01]"), ("Preparation A l'Administration et A la Gestion", "Préparation à l'Administration et à la Gestion"),
        ("Universite' de", "Université de"), ("Wirtschaft Und", "Wirtschaft und"), ("Uniwesytet", "Uniwersytet"), ("Kapodistriak Ò", "Kapodistriakò"),
        ("Frankfurt Am Main", "Frankfurt am Main"), ("Universitat Kaiserslautern", "Universität Kaiserslautern")]

# codici scritti male nel PDF
CODICI = {"LUXLUX- VIL01": "LUX LUX-VIL01", "LUXLUX-VIL01": "LUX LUX-VIL01"}


def gruppi(indici):
    trovati = []
    for i in indici:
        if len(trovati) > 0 and i - trovati[-1][-1] <= 3:
            trovati[-1].append(i)
        else:
            trovati.append([i])
    centri = []
    for g in trovati:
        centri.append((g[0] + g[-1]) / 4)      # 144 dpi -> punti
    return centri


def posizione(parola):
    return (round(parola[1]), parola[0])


# le righe di testo di una cella: [(testo, xFine)]
def righe_cella(parole):
    parole.sort(key=posizione)
    linee = []
    for p in parole:
        if len(linee) > 0 and abs(linee[-1][0][1] - p[1]) < 3:
            linee[-1].append(p)
        else:
            linee.append([p])
    righe = []
    for linea in linee:
        testi = []
        fine = 0
        for p in linea:
            testi.append(p[4])
            fine = max(fine, p[2])
        righe.append((" ".join(testi), fine))
    return righe


def leggi_righe(lavoro):
    documento = open(lavoro + "/parole.html", encoding="utf-8").read()
    pagine = re.findall(r"<page[^>]*>(.*?)</page>", documento, re.S)
    immagini = sorted(glob.glob(lavoro + "/g-*.pgm"))
    righe = []
    for n in range(len(pagine)):
        scuro = np.array(Image.open(immagini[n])) < 140
        orizzontali = gruppi(np.where(scuro[:, 120:1600].mean(axis=1) > 0.6)[0])
        parole = []
        for (a, b, c, d, testo) in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pagine[n]):
            parole.append([float(a), float(b), float(c), float(d), html.unescape(testo)])
        for k in range(len(orizzontali) - 1):
            alto = orizzontali[k]
            basso = orizzontali[k + 1]
            if basso - alto < 6:
                continue
            # le linee verticali in questa riga dicono se è una riga della tabella, e di quale tabella
            banda = scuro[int(alto * 2) + 3:int(basso * 2) - 2, :]
            verticali = gruppi(np.where(banda.mean(axis=0) > 0.9)[0])
            if len(verticali) < 10:
                continue
            bordi = BORDI_PRIMA
            for v in verticali:
                if abs(v - 206) < 2:
                    bordi = BORDI_SECONDA
            celle = {}
            for c in range(len(COLONNE)):
                dentro = []
                for p in parole:
                    centro = (p[1] + p[3]) / 2
                    if alto <= centro < basso and bordi[c] - 1.5 <= p[0] < bordi[c + 1] - 1.5:
                        dentro.append(p)
                celle[COLONNE[c]] = righe_cella(dentro)
            celle["pagina"] = n + 1
            celle["bordi"] = bordi
            righe.append(celle)
    # la riga dei titoli si salta; una riga senza codice (Cod.Sca) continua quella prima, nella pagina dopo
    record = []
    for r in righe:
        primo = ""
        for (testo, fine) in r["sca"]:
            primo = primo + testo
        if primo.startswith("Cod.Sca"):
            continue
        if primo == "":
            for colonna in COLONNE:
                record[-1][colonna] = record[-1][colonna] + r[colonna]
            continue
        record.append(r)
    return record


def testo(righe, colonna, destra):
    indirizzi = colonna in ["info", "lingua"]
    return unisci(righe, destra, indirizzi)


def leggi_lingue(testo_lingua):
    trovate = []
    for (lingua, livello) in re.findall(r"(?:Lingua \d|Altra lingua)\s*:\s*([A-Za-z ]+?)\s*,\s*Livello\s*:\s*([ABC][12])?", testo_lingua):
        nuova = {"lingua": LINGUE[lingua], "livello": livello}
        doppia = False
        for t in trovate:
            if t["lingua"] == nuova["lingua"]:
                doppia = True
        if not doppia:
            trovate.append(nuova)
    return trovate


def leggi_isced(area, nome_area):
    trovati = []
    for (codice, nome) in re.findall(r"(\d{2,4}) - (.*?)(?=,? \d{2,4} - |$)", nome_area):
        nome = nome.strip(" ,").replace(" ,", ",")
        trovati.append({"codice": codice, "nome": nome[0].upper() + nome[1:].lower()})
    if len(trovati) == 0:
        for codice in area.split(","):
            trovati.append({"codice": codice.strip(), "nome": ""})
    return trovati


def nome_economia(testo_nome):
    nome = nome_leggibile(testo_nome)
    for (sbagliato, giusto) in NOMI:
        nome = nome.replace(sbagliato, giusto)
    return nome


def metti_citta(d, tabella):
    voce = tabella.get(d["codice"])
    if voce is None:
        raise SystemExit("manca la città di " + d["codice"] + ": aggiungerla in citta_economia.json")
    d["citta"] = voce[0]
    if len(voce) > 1:
        d["sede"] = voce[1]
    if len(voce) > 2:
        d["piuSedi"] = True


def main():
    lavoro = sys.argv[1]
    uscita = sys.argv[2]
    record = leggi_righe(lavoro)
    # prima le città scritte per Economia, poi quelle di I3S
    tabella = json.load(open(os.path.join(CARTELLA, "citta.json"), encoding="utf-8"))
    economia = json.load(open(os.path.join(CARTELLA, "citta_economia.json"), encoding="utf-8"))
    for codice in economia:
        tabella[codice] = economia[codice]
    destinazioni = []
    for r in record:
        campi = {}
        for c in range(len(COLONNE)):
            campi[COLONNE[c]] = testo(r[COLONNE[c]], COLONNE[c], r["bordi"][c + 1])
        codice = CODICI.get(campi["codice"], campi["codice"])
        livelli = []
        for l in re.findall(r"[123]", campi["livello"]):
            livelli.append(int(l))
        nazione = NAZIONI.get(campi["nazione"], campi["nazione"].title())
        d = {
            "id": "ECO-" + campi["sca"],
            "dip": "",
            "codice": codice,
            "nome": nome_economia(campi["nome"]),
            "nazione": nazione,
            "dipStraniero": "",
            "isced": leggi_isced(campi["area"], campi["nomeArea"]),
            "docente": persona(campi["cognome"] + " " + campi["nomeDocente"]),
            "posti": int(campi["posti"]),
            "durata": int(campi["durata"]),
            "livello": livelli,
            "lingue": leggi_lingue(campi["lingua"]),
            "linguaTesto": campi["lingua"],
            "cds": [],
            "info": campi["info"],
            "pagina": r["pagina"],
        }
        metti_citta(d, tabella)
        destinazioni.append(d)
    testo_js = "// Destinazioni Erasmus+ 2027/2028 della Facoltà di Economia (Sapienza), dal PDF ufficiale.\n"
    testo_js = testo_js + "// Generato da strumenti/erasmus/leggi_economia.py: non modificare a mano.\n"
    testo_js = testo_js + "var ERASMUS_ECONOMIA = {\n\"anno\": \"2027/2028\",\n\"facolta\": \"Economia\",\n\"cds\": {},\n\"destinazioni\": [\n"
    linee = []
    for d in destinazioni:
        linee.append(json.dumps(d, ensure_ascii=False))
    testo_js = testo_js + ",\n".join(linee) + "\n]\n};\n"
    open(uscita, "w", encoding="utf-8", newline="\n").write(testo_js)
    print("destinazioni:", len(destinazioni), "· byte:", len(testo_js.encode("utf-8")))


if __name__ == "__main__":
    main()
