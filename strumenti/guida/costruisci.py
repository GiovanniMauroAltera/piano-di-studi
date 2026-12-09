"""Costruisce guida.js: per ogni esame i campi presi dalle schede ufficiali più i riassunti scritti a mano."""
import json
import re
import sys

abbinate = json.load(open("grezzo/abbinate.json", encoding="utf-8"))
riassunti = {}
for nome in ["riassunti_0.json", "riassunti_1.json", "riassunti_2.json"]:
    pezzo = json.load(open(nome, encoding="utf-8"))
    for chiave in pezzo:
        riassunti[chiave] = pezzo[chiave]
corsi_js = open(sys.argv[1], encoding="utf-8").read()
uscita = sys.argv[2]

# la lingua scritta in corsi.js («in inglese», «in italiano»)
lingua_app = {}
for riga in corsi_js.split("\n"):
    trovato = re.search(r'\{ id: "([^"]+)".*lingua: "in (\w+)"', riga)
    if trovato:
        lingua_app[trovato.group(1)] = trovato.group(2)


def campo(canale, inizio):
    for chiave in canale:
        if chiave.startswith(inizio):
            return canale[chiave]
    return ""


def maiuscole_nome(testo):
    parole = []
    for parola in testo.split():
        if parola.isupper() or parola.islower():
            pezzi = []
            for pezzo in parola.split("'"):
                pezzi.append(pezzo[:1].upper() + pezzo[1:].lower())
            parola = "'".join(pezzi)
        parole.append(parola)
    return " ".join(parole)


def pulisci_voce(riga):
    riga = riga.strip()
    riga = re.sub(r"^[-•◦⁃*–·\d.)\s]+", "", riga).strip()
    return riga


def taglia(testo, quanti):
    testo = " ".join(testo.split())
    if len(testo) <= quanti:
        return testo
    pezzo = testo[:quanti]
    fine = pezzo.rfind(". ")
    if fine > quanti * 0.5:
        return pezzo[:fine + 1]
    spazio = pezzo.rfind(" ")
    return pezzo[:spazio] + "…"


INIZI_DA_SALTARE = ["il corso", "the course", "obiettivi", "conoscenza", "capacità", "programma", "program", "syllabus",
                    "per l'outline", "for the outline", "readings", "il programma", "le lezioni", "lessons", "overview",
                    "arguments", "parte ", "part ", "modulo", "module", "settimana argomento", "insegnamento:", "voce:"]


def argomenti_da(programma):
    voci = []
    for riga in programma.split("\n"):
        riga = pulisci_voce(riga)
        minuscola = riga.lower()
        salta = False
        for inizio in INIZI_DA_SALTARE:
            if minuscola.startswith(inizio):
                salta = True
        if salta or len(riga) < 6 or len(riga) > 120:
            continue
        if riga.endswith(":"):
            riga = riga[:-1]
        if riga not in voci:
            voci.append(riga)
        if len(voci) >= 10:
            break
    if len(voci) < 3:
        return []
    return voci


def testi_da(testo):
    voci = []
    for riga in testo.split("\n"):
        riga = pulisci_voce(riga)
        if len(riga) < 25 or riga.endswith(":"):
            continue
        voci.append(taglia(riga, 170))
        if len(voci) >= 3:
            break
    return voci


guida = {}
for id_esame in abbinate:
    voce = abbinate[id_esame]
    if voce["esame"].get("senzaVoto"):
        continue
    riassunto = riassunti.get(id_esame)
    scheda = {}
    if "cafoscari" in voce:
        s = voce["cafoscari"]
        docenti = []
        for riga in s["docenti"]:
            riga = re.sub(r"-\s*\d+h.*$", "", riga)
            parti = riga.split()
            if len(parti) >= 2:
                # prima il cognome (maiuscolo), poi il nome
                cognome = []
                nome = []
                for parte in parti:
                    if parte.isupper():
                        cognome.append(parte)
                    else:
                        nome.append(parte)
                docenti.append(maiuscole_nome(" ".join(nome + cognome)))
        scheda["docenti"] = docenti
        scheda["lingua"] = s["lingua"].lower()
        scheda["frequenza"] = "facoltativa"
        scheda["argomenti"] = argomenti_da(s.get("Contenuti", ""))
        scheda["prerequisiti"] = taglia(s.get("Prerequisiti", ""), 240)
        scheda["testi"] = testi_da(s.get("Testi di riferimento", ""))
        scheda["link"] = s["link"]
        scheda["fonte"] = "2026/27"
    else:
        docenti = []
        argomenti = []
        lingua = ""
        frequenza = ""
        for parte in voce["parti"]:
            canale = parte["canale"]
            for riga in campo(canale, "Docenti").split("\n"):
                nome = maiuscole_nome(riga.strip())
                if nome and nome not in docenti and len(nome) < 60:
                    docenti.append(nome)
            tutto = json.dumps(canale, ensure_ascii=False)
            trovato = re.search(r"Lingua(eng|ita|fra|spa)", tutto, re.I)
            if trovato and not lingua:
                lingua = {"eng": "inglese", "ita": "italiano", "fra": "francese", "spa": "spagnolo"}[trovato.group(1).lower()]
            # il docente coordinatore e i docenti dei moduli
            for chiave in canale:
                if chiave.startswith("Docente coordinatore"):
                    nome = maiuscole_nome(chiave.split(chr(10))[-1].strip())
                    if nome and nome not in docenti and ":" not in nome:
                        docenti.append(nome)
                if chiave.startswith("Modulo "):
                    for riga in str(canale[chiave]).split(chr(10)):
                        riga = riga.strip()
                        # i nomi dei docenti sono scritti tutti in maiuscolo, senza numeri
                        if not riga.isupper() or len(riga.split()) < 2 or re.search(r"[0-9/:]", riga):
                            continue
                        nome = maiuscole_nome(riga)
                        if nome not in docenti and len(nome) < 60:
                            docenti.append(nome)
            trovato = re.search(r"Presenza obbligatoria(Sì|Si|No)", tutto)
            if trovato and not frequenza:
                frequenza = "facoltativa"
                if trovato.group(1) != "No":
                    frequenza = "obbligatoria"
            for argomento in argomenti_da(campo(canale, "Programma")):
                if argomento not in argomenti and len(argomenti) < 10:
                    argomenti.append(argomento)
        primo = voce["parti"][0]["canale"]
        if not lingua and id_esame in lingua_app:
            lingua = lingua_app[id_esame]
        scheda["docenti"] = docenti
        scheda["lingua"] = lingua
        scheda["frequenza"] = frequenza
        scheda["argomenti"] = argomenti
        scheda["prerequisiti"] = taglia(campo(primo, "Prerequisiti"), 240)
        scheda["testi"] = testi_da(campo(primo, "Testi"))
        scheda["link"] = primo.get("link", "").replace("?channel=0", "")
        scheda["fonte"] = voce["parti"][0]["anno"] + "/" + str(int(voce["parti"][0]["anno"]) + 1)[2:]
    if riassunto:
        scheda["inBreve"] = riassunto["b"]
        scheda["pratica"] = riassunto["p"]
        scheda["esameTesto"] = riassunto["e"]
        scheda["esame"] = riassunto["m"]
        if riassunto.get("nota"):
            scheda["nota"] = riassunto["nota"]
        if riassunto.get("frequenza") and not scheda.get("frequenza"):
            scheda["frequenza"] = riassunto["frequenza"]
    # campi vuoti fuori
    pulita = {}
    for chiave in scheda:
        if scheda[chiave] not in ("", [], None):
            pulita[chiave] = scheda[chiave]
    guida[id_esame] = pulita

# esami con la stessa scheda (codici diversi, stesso corso): stessi riassunti
for id_esame in guida:
    if "inBreve" in guida[id_esame]:
        continue
    for altro in guida:
        if altro != id_esame and "inBreve" in guida[altro] and guida[altro].get("link") == guida[id_esame].get("link"):
            for chiave in ["inBreve", "pratica", "esameTesto", "esame", "nota"]:
                if chiave in guida[altro]:
                    guida[id_esame][chiave] = guida[altro][chiave]
            break
for id_esame in guida:
    if "inBreve" not in guida[id_esame]:
        print("senza riassunto:", id_esame, abbinate[id_esame]["esame"]["nome"])

testo = ("// Guida agli esami: per ogni esame (chiave = id in corsi.js) i dati delle schede ufficiali\n"
         "// (catalogo Sapienza corsidilaurea.uniroma1.it e unive.it), raccolti il 9 dicembre 2026.\n"
         "// inBreve, pratica ed esameTesto sono riassunti scritti apposta; il resto viene dalle schede.\n"
         "var GUIDA = " + json.dumps(guida, ensure_ascii=False, indent=1) + ";\n")
open(uscita, "w", encoding="utf-8", newline="\n").write(testo)
print("esami nella guida:", len(guida), "byte:", len(testo.encode("utf-8")))
