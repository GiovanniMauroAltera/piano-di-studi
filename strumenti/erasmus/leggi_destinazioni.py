"""Legge il PDF delle destinazioni Erasmus (tabella con le righe) e scrive erasmus.js.

Prima si preparano due cose dal PDF, in una cartella di lavoro (serve il pdftotext di Poppler, per -bbox):
    pdftotext -bbox -enc UTF-8 destinazioni.pdf lavoro/parole.html      le parole con la loro posizione
    pdftoppm -r 144 -gray destinazioni.pdf lavoro/g                     le pagine come immagini
Poi:
    python leggi_destinazioni.py lavoro ../../erasmus.js

Le linee della tabella si cercano nelle immagini: ogni parola finisce nella cella in cui si trova.
"""
import glob
import html
import json
import os
import re
import sys

import numpy as np
from PIL import Image

# la cartella di lavoro e il file da scrivere (si danno quando lo script parte da solo; leggi_economia.py usa solo le funzioni)
LAVORO = ""
USCITA = ""

# bordi delle colonne in punti, uguali in tutte le pagine
BORDI = [51, 112, 184, 270, 327, 429, 492, 587, 636, 685, 734, 795, 902, 1075]
COLONNE = ["dip", "codice", "nome", "nazione", "dipStraniero", "isced", "docente", "posti", "durata", "livello", "lingua", "cds", "info"]
ALTEZZA_TESTATA = 33

# i corsi di laurea: nel PDF lo stesso corso è scritto in più modi, qui ogni scrittura porta al corso giusto
CDS = {
    "informatica-l": ["Informatica", "L"],
    "applied-l": ["Applied Computer Science and Artificial Intelligence", "L"],
    "informatica-automatica-l": ["Ingegneria informatica e automatica", "L"],
    "gestionale-l": ["Ingegneria gestionale", "L"],
    "elettronica-l": ["Ingegneria elettronica", "L"],
    "telecomunicazioni-l": ["Ingegneria delle telecomunicazioni", "L"],
    "informazione-l": ["Ingegneria dell'informazione", "L"],
    "matematica-ia-l": ["Scienze matematiche per l'intelligenza artificiale", "L"],
    "data-analytics-l": ["Statistica e Data Analytics", "L"],
    "sess-l": ["Statistica, economia e scienze sociali", "L"],
    "sfsa-l": ["Statistica, finanza e scienze attuariali", "L"],
    "ds-lm": ["Data Science", "LM"],
    "statistiche-lm": ["Scienze statistiche – Statistical Sciences", "LM"],
    "sma-lm": ["Statistical Methods and Applications – Metodi statistici e applicazioni", "LM"],
    "attuariali-lm": ["Scienze attuariali e finanziarie – Actuarial and Financial Sciences", "LM"],
    "cs-lm": ["Computer Science – Informatica", "LM"],
    "cyber-lm": ["Cybersecurity", "LM"],
    "ingegneria-informatica-lm": ["Engineering in Computer Science and Artificial Intelligence – Ingegneria informatica e intelligenza artificiale", "LM"],
    "robotica-lm": ["Artificial Intelligence and Robotics – Intelligenza artificiale e robotica", "LM"],
    "controllo-lm": ["Control Engineering – Ingegneria automatica", "LM"],
    "gestionale-lm": ["Ingegneria gestionale – Management Engineering", "LM"],
    "elettronica-lm": ["Ingegneria elettronica – Electronics Engineering", "LM"],
    "telecomunicazioni-lm": ["Telecommunication Engineering – Ingegneria delle telecomunicazioni", "LM"],
}

# scrittura nel PDF (minuscola, senza livello) -> corso. Se il livello manca vale quello della seconda lista
SCRITTURE_L = {
    "informatica": "informatica-l",
    "applied computer science and artificial intelligence": "applied-l",
    "ingegneria informatica e automatica": "informatica-automatica-l",
    "ingegneria gestionale": "gestionale-l",
    "ingegneria elettronica": "elettronica-l",
    "ngegneria elettronica": "elettronica-l",
    "ingegneria delle telecomunicazioni": "telecomunicazioni-l",
    "ingegneria delle comunicazioni": "telecomunicazioni-l",          # nome vecchio dello stesso corso
    "ingegneria dell'informazione": "informazione-l",
    "scienze matematiche per l'intelligenza artificiale": "matematica-ia-l",
    "statistica e data analytics": "data-analytics-l",
    "tatistica e data analytics": "data-analytics-l",
    "statistica, economia e scienze sociali": "sess-l",
    "statistica, finanza e scienze attuariali": "sfsa-l",
}
SCRITTURE_LM = {
    "data science": "ds-lm",
    "scienze statistiche – statistical sciences": "statistiche-lm",
    "statistical methods and applications": "sma-lm",
    "statistical methods and applications – metodi statistici e applicazioni": "sma-lm",
    "scienze attuariali e finanziarie – actuarial and financial sciences": "attuariali-lm",
    "computer science": "cs-lm",
    "informatica": "cs-lm",
    "computer science – informatica": "cs-lm",
    "cybersecurity": "cyber-lm",
    "engineering in computer science and artificial intelligence": "ingegneria-informatica-lm",
    "engineering in computer science and artificial intelligence – ingegneria informatica": "ingegneria-informatica-lm",
    "engineering in computer science and artificial intelligence – ingegneria informatica e intelligenza artificiale": "ingegneria-informatica-lm",
    "ingegneria informatica – computer science and engineering": "ingegneria-informatica-lm",   # nome vecchio
    "artificial intelligence and robotics": "robotica-lm",
    "artificial intelligence and robotics – intelligenza artificiale e robotica": "robotica-lm",
    "control engineering – ingegneria automatica": "controllo-lm",
    "ingegneria automatica – control engineering": "controllo-lm",
    "ingegneria gestionale": "gestionale-lm",
    "ingegneria gestionale – management engineering": "gestionale-lm",
    "ingegneria elettronica": "elettronica-lm",
    "ingegneria elettronica – electronic engineering": "elettronica-lm",
    "ingegneria elettronica – electronics engineering": "elettronica-lm",
    "telecommunication engineering": "telecomunicazioni-lm",
    "telecommunication engineering – ingegneria delle telecomunicazioni": "telecomunicazioni-lm",
}

LINGUE = {"English": "inglese", "German": "tedesco", "French": "francese", "Spanish": "spagnolo", "Portuguese": "portoghese", "Catalan": "catalano"}

# parole che restano minuscole o maiuscole nei nomi delle università (nel PDF sono quasi tutti in maiuscolo)
MINUSCOLE = ["de", "del", "la", "las", "da", "do", "di", "della", "of", "the", "and", "et", "des", "du", "i", "u", "v", "ve", "w", "zu", "für", "din", "si", "pour", "les", "le", "kai", "in"]
SIGLE = ["RWTH", "EPFL", "ESIEE", "ENSAE", "ENSEA", "EPITA", "ISEP", "AMU", "BME", "MCI", "FH", "KIT", "UNIE", "USI", "NKUA", "RUG", "UDS", "UPEC", "CESI", "IMT", "EUNEIZ", "URL", "OO", "MBH", "VI", "IV", "III", "UEMC"]


def pezzo_di_indirizzo(parola):
    return "http" in parola or "www." in parola or "@" in parola or "/" in parola


# Unisce le righe di una cella. Excel va a capo dopo un trattino o in mezzo a una parola troppo lunga:
# in quei casi non ci va lo spazio. righe = [(testo, xFine)], destra = bordo destro della cella.
def unisci(righe, destra, indirizzi):
    testo = ""
    fine_prima = 0
    for (riga, fine) in righe:
        if testo == "":
            testo = riga
            fine_prima = fine
            continue
        ultima = testo.split(" ")[-1]
        prima = riga.split(" ")[0]
        attaccata = False
        if testo.endswith("-") and not testo.endswith(" -"):
            attaccata = True
        elif indirizzi and pezzo_di_indirizzo(ultima) and not prima.startswith("http") and not prima.startswith("www."):
            if prima[0] in "/-=&" or ultima[-1] in "&=?":
                attaccata = True
            elif ultima.endswith("/") and "@" not in prima and (prima[0].islower() or prima[0].isdigit()) and ("/" in prima or "-" in prima):
                attaccata = True
            elif "http" in ultima and "@" in prima:
                attaccata = False                                 # un indirizzo web e poi un'email: sono due cose
            elif fine_prima > destra - 12 and len(ultima) > 25:
                attaccata = True
        if attaccata:
            testo = testo + riga
        else:
            testo = testo + " " + riga
        fine_prima = fine
    return re.sub(r"\s+", " ", testo).strip()


def gruppi(indici):
    trovati = []
    for i in indici:
        if trovati and i - trovati[-1][-1] <= 3:
            trovati[-1].append(i)
        else:
            trovati.append([i])
    centri = []
    for g in trovati:
        centri.append((g[0] + g[-1]) / 4)      # 144 dpi -> punti
    return centri


def leggi_righe():
    documento = open(LAVORO + "/parole.html", encoding="utf-8").read()
    pagine = re.findall(r"<page[^>]*>(.*?)</page>", documento, re.S)
    immagini = sorted(glob.glob(LAVORO + "/g-*.pgm"))
    righe = []
    messe = 0
    for n in range(len(pagine)):
        scuro = np.array(Image.open(immagini[n])) < 140
        linee = gruppi(np.where(scuro[:, 104:2110].mean(axis=1) > 0.85)[0])
        parole = []
        for (a, b, c, d, testo) in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pagine[n]):
            parole.append([float(a), float(b), float(c), float(d), html.unescape(testo)])
        bordi = [linee[0] + ALTEZZA_TESTATA] + linee[2:]
        for k in range(len(bordi) - 1):
            celle = {}
            for colonna in COLONNE:
                celle[colonna] = []
            for p in parole:
                meta = (p[1] + p[3]) / 2
                if not (bordi[k] <= meta < bordi[k + 1]):
                    continue
                for c in range(len(COLONNE)):
                    if BORDI[c] - 1 <= p[0] < BORDI[c + 1] - 1:
                        celle[COLONNE[c]].append(p)
                        messe = messe + 1
            riga = {"pagina": n + 1}
            for c in range(len(COLONNE)):
                riga[COLONNE[c]] = testo_cella(celle[COLONNE[c]], BORDI[c + 1], COLONNE[c])
            righe.append(riga)
    print("righe:", len(righe), "parole messe nelle celle:", messe)
    return righe


def posizione(parola):
    return (round(parola[1]), parola[0])


def testo_cella(parole, destra, colonna):
    parole.sort(key=posizione)
    if colonna == "info":
        destra = 1060
    linee = []
    for p in parole:
        if linee and abs(linee[-1][0][1] - p[1]) < 3:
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
    return unisci(righe, destra, colonna in ["info", "lingua"])


def leggi_cds(testo):
    testo = testo.replace("’", "'")
    testo = re.sub(r"^\(LM\) ", "", testo)                        # due righe cominciano con un «(LM)» di troppo
    testo = re.sub(r"\((L|LM|L e LM)\)", r"(\1);", testo)         # qualche punto e virgola manca
    corsi = []
    for pezzo in testo.split(";"):
        pezzo = pezzo.strip(" .,")
        pezzo = re.sub(r"^e ", "", pezzo)
        if pezzo == "":
            continue
        trovato = re.match(r"^(.*?)\s*\((L|LM|L e LM)\)$", pezzo)
        if trovato:
            nome = trovato.group(1).lower()
            livello = trovato.group(2)
        else:
            nome = pezzo.lower()
            livello = "LM"
            if nome == "ingegneria elettronica":                  # Madrid 26: destinazione solo triennale
                livello = "L"
        nuovi = []
        if livello != "LM":
            nuovi.append(SCRITTURE_L[nome])
        if livello != "L":
            nuovi.append(SCRITTURE_LM[nome])
        for corso in nuovi:
            if corso not in corsi:
                corsi.append(corso)
    return corsi


def leggi_isced(testo):
    trovati = []
    for (codice, nome) in re.findall(r"(\d{4}) - (.*?)(?=,? \d{4} - |$)", testo):
        nome = nome.replace("inter- disciplinary", "inter-disciplinary").replace("Audio- visual", "Audio-visual")
        trovati.append({"codice": codice, "nome": nome[0].upper() + nome[1:].lower()})
    return trovati


def leggi_lingue(testo):
    trovate = []
    for (lingua, livello) in re.findall(r"(English|German|French|Spanish|Portuguese|Catalan) ([ABC][12])", testo):
        nuova = {"lingua": LINGUE[lingua], "livello": livello}
        doppia = False
        for t in trovate:
            if t["lingua"] == nuova["lingua"]:
                doppia = True
        if not doppia:
            trovate.append(nuova)
    return trovate


# «UNIVERSIDAD DE GRANADA» -> «Universidad de Granada»: solo i nomi scritti tutti in maiuscolo
def nome_leggibile(testo):
    testo = testo.replace("`", "'").replace("‘", "'")
    testo = testo.replace("FUNDACIO´ PUBLICA", "FUNDACIÓ PÚBLICA").replace("MATARO´", "MATARÓ").replace("ALBERT- LUDWIGS", "ALBERT-LUDWIGS")
    testo = testo.replace("FACHHOCHSCHULGES ELLSCHAFT", "FACHHOCHSCHULGESELLSCHAFT").replace("NATURVITENSKAPELIG E ", "NATURVITENSKAPELIGE ")
    testo = testo.replace("UNIVERSITE[FORMER", "UNIVERSITE [FORMER").replace("UNIVERISTY OF TECHNOLOGY-", "UNIVERSITY OF TECHNOLOGY - ").replace("UNIVESITE", "UNIVERSITE")
    testo = testo.replace("NUMERIQUE-ASSOCIATION", "NUMERIQUE - ASSOCIATION").replace("SCIENCES-FH", "SCIENCES - FH").replace("ATHINÒN -National", "ATHINÒN - National").replace("BARCELONA -(La Salle Campus Barcelona - URL )", "BARCELONA (La Salle Campus Barcelona - URL)").replace("ATHINON /ATHENS", "ATHINON / ATHENS")
    pezzi = re.split(r"([\s\-\[\]()&,\"/]+)", testo)
    uscita = ""
    for i in range(len(pezzi)):
        p = pezzi[i]
        if p == "" or not p.isupper() or p in SIGLE or "." in p or re.search(r"\d", p):
            uscita = uscita + p
        elif p.lower() in MINUSCOLE and i > 0 and "-" not in pezzi[i - 1]:
            uscita = uscita + p.lower()
        elif len(p) == 1 and p not in "IUVW":
            uscita = uscita + p
        elif re.match(r"^(L|D)'", p):
            testa = p[0].lower()
            if i == 0:
                testa = p[0]
            uscita = uscita + testa + "'" + p[2:].capitalize()
        else:
            uscita = uscita + p.capitalize()
    uscita = uscita.replace("Centralesupelec [former F Gif-YVE02]", "CentraleSupélec [former F GIF-YVE02]").replace("(Paris i)", "(Paris I)")
    uscita = uscita.replace("de las Palmas", "de Las Palmas").replace("Ingenieurs En ", "Ingenieurs en ").replace("(Ex A.V", "(ex A.V").replace("[Former", "[former").replace(" MBH", " mbH").replace("G.M.B.H", "GmbH")
    return re.sub(r" S\.(L|A)\.$", "", uscita)


def persona(testo):
    parti = []
    for p in testo.split(" "):
        if p.startswith("D'"):
            parti.append("D'" + p[2:].capitalize())
        else:
            parti.append(p.replace("’", "'").capitalize())
    return " ".join(parti)


# piccole correzioni di indirizzi attaccati al testo nel PDF
def sistema_info(testo):
    testo = testo.replace("cit.tum.de)https", "cit.tum.de) https").replace("epita.frBachelor", "epita.fr Bachelor")
    testo = testo.replace("https://www.set u.ie/global/stud y-at", "https://www.setu.ie/global/study-at").replace("https://www.uc m.es/english/la nguage", "https://www.ucm.es/english/language")
    testo = testo.replace("'incomings@", "incomings@").replace("CIVI PARTNER", "CIVIS PARTNER").replace("studentsshould", "students should")
    return testo


# la città non è nel PDF: sta in citta.json, per codice Erasmus o per un solo accordo («E BILBAO01-1»)
def metti_citta(d, tabella):
    voce = tabella.get(d["codice"] + "-" + d["id"].split("-")[-1])
    if voce is None:
        voce = tabella.get(d["codice"])
    if voce is None:
        raise SystemExit("manca la città di " + d["id"] + ": aggiungerla in citta.json")
    d["citta"] = voce[0]
    if len(voce) > 1:
        d["sede"] = voce[1]
    if len(voce) > 2:
        d["piuSedi"] = True


def main():
    righe = leggi_righe()
    tabella = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "citta.json"), encoding="utf-8"))
    extra = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extra.json"), encoding="utf-8"))
    destinazioni = []
    quante = {}
    for r in righe:
        codice = r["codice"]
        quante[codice] = quante.get(codice, 0) + 1
        livelli = []
        for l in re.findall(r"[123]", r["livello"]):
            livelli.append(int(l))
        info = sistema_info(r["info"])
        d = {
            "id": codice.replace(" ", "-") + "-" + str(quante[codice]),
            "dip": r["dip"],
            "codice": codice,
            "nome": nome_leggibile(r["nome"]),
            "nazione": r["nazione"].title(),
            "dipStraniero": r["dipStraniero"],
            "isced": leggi_isced(r["isced"]),
            "docente": persona(r["docente"]),
            "posti": int(r["posti"]),
            "durata": int(r["durata"]),
            "livello": livelli,
            "lingue": leggi_lingue(r["lingua"]),
            "linguaTesto": sistema_info(r["lingua"]),
            "cds": leggi_cds(r["cds"]),
            "info": info,
            "pagina": r["pagina"],
        }
        metti_citta(d, tabella)
        if d["id"] in extra:
            d["x"] = extra[d["id"]]
        if len(d["lingue"]) == 0:
            d["linguaTesto"] = ""                                 # Istanbul 06: nel PDF c'è scritto «1, 2, 3» per errore
        if "NO TESI" in info:
            d["noTesi"] = True
        if re.search(r"solo I semestre", info):
            d["soloPrimo"] = True
        if "CIVIS" in info.upper():
            d["civis"] = True
        destinazioni.append(d)
    uscita = "// Destinazioni Erasmus+ 2027/2028 della Facoltà I3S (Sapienza), dal PDF ufficiale.\n"
    uscita = uscita + "// Generato da strumenti/erasmus/leggi_destinazioni.py: non modificare a mano.\n"
    uscita = uscita + "var ERASMUS = {\n\"anno\": \"2027/2028\",\n\"cds\": " + json.dumps(CDS, ensure_ascii=False) + ",\n\"destinazioni\": [\n"
    linee = []
    for d in destinazioni:
        linee.append(json.dumps(d, ensure_ascii=False))
    uscita = uscita + ",\n".join(linee) + "\n]\n};\n"
    open(USCITA, "w", encoding="utf-8", newline="\n").write(uscita)
    print("destinazioni:", len(destinazioni), "· byte:", len(uscita.encode("utf-8")))



if __name__ == "__main__":
    LAVORO = sys.argv[1]
    USCITA = sys.argv[2]
    main()
