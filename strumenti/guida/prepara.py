"""Abbina le schede agli esami dell'app e prepara: grezzo/abbinate.json (id -> scheda) e estratti_N.txt da leggere."""
import json
import re
import sys

dati = json.load(open("grezzo/sapienza.json", encoding="utf-8"))
cafoscari = json.load(open("grezzo/cafoscari.json", encoding="utf-8"))
corsi_js = open(sys.argv[1], encoding="utf-8").read()


def norm(testo):
    testo = testo.lower().replace("'", "").replace("à", "a").replace("�", "a")
    testo = re.sub(r"[^a-z0-9 ]", " ", testo)
    return " ".join(testo.split())


esami = []
corso = None
for riga in corsi_js.split("\n"):
    trovato = re.search(r'codice: "(\w+)"', riga)
    if trovato:
        corso = trovato.group(1)
    trovato = re.search(r'\{ id: "([^"]+)", nome: "([^"]+)", cfu: (\d+)', riga)
    if trovato:
        esami.append({"id": trovato.group(1), "nome": trovato.group(2), "corso": corso, "senzaVoto": "senzaVoto" in riga})

per_codice = {}
for scheda in dati:
    for canale in scheda["canali"]:
        for codice in canale.get("codici", []):
            if codice not in per_codice:
                per_codice[codice] = []
            per_codice[codice].append((scheda, canale))


def preferisci_2026(lista):
    for scheda, canale in lista:
        if scheda["anno"] == "2026" and len(canale) > 6:
            return scheda, canale
    for scheda, canale in lista:
        if len(canale) > 6:
            return scheda, canale
    return lista[0]


abbinate = {}
for esame in esami:
    if esame["id"] in abbinate or esame["corso"] == "LMR40":
        continue
    trovate = []
    if esame["id"] in per_codice:
        trovate = per_codice[esame["id"]]
    else:
        for scheda in dati:
            if scheda["corso"] != esame["corso"]:
                continue
            nome = norm(scheda["nome"])
            mio = norm(esame["nome"])
            if nome == mio or nome.startswith(mio) or mio.startswith(nome):
                trovate.append((scheda, scheda["canali"][0]))
            elif mio == "economics of network industries" and nome.startswith("eni unit"):
                trovate.append((scheda, scheda["canali"][0]))
            elif mio == "probabilita e statistica" and nome == "probabilita":
                trovate.append((scheda, scheda["canali"][0]))
            elif mio == "development economics and finance" and nome == "development economics":
                trovate.append((scheda, scheda["canali"][0]))
    if len(trovate) == 0:
        print("nessuna scheda per", esame["id"], esame["nome"])
        continue
    # i moduli (I e II, unit 1 e 2) si tengono tutti
    moduli = []
    nomi_visti = []
    for scheda, canale in trovate:
        if scheda["nome"].lower() not in nomi_visti and scheda["anno"] == trovate[0][0]["anno"]:
            nomi_visti.append(scheda["nome"].lower())
            moduli.append((scheda, canale))
    if len(moduli) <= 1:
        moduli = [preferisci_2026(trovate)]
    abbinate[esame["id"]] = {"esame": esame, "parti": []}
    for scheda, canale in moduli:
        abbinate[esame["id"]]["parti"].append({"nome": scheda["nome"], "anno": scheda["anno"], "canale": canale})

for scheda in cafoscari:
    nome = ""
    for esame in esami:
        if esame["id"] == scheda["codice"]:
            nome = esame["nome"]
    abbinate[scheda["codice"]] = {"esame": {"id": scheda["codice"], "nome": nome, "corso": "LMR40"}, "cafoscari": scheda}

json.dump(abbinate, open("grezzo/abbinate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("abbinati", len(abbinate))


def campo(canale, inizio):
    for chiave in canale:
        if chiave.startswith(inizio):
            return canale[chiave]
    return ""


def corto(testo, quanti):
    testo = " ".join(testo.split())
    if len(testo) > quanti:
        return testo[:quanti] + "…"
    return testo


# estratti da leggere per scrivere i riassunti (le schede uguali una volta sola)
righe = []
gia = {}
for id_esame in abbinate:
    voce = abbinate[id_esame]
    if voce["esame"].get("senzaVoto"):
        continue
    if "cafoscari" in voce:
        s = voce["cafoscari"]
        chiave = "cf" + id_esame
        testo = "### " + id_esame + " | " + voce["esame"]["nome"] + "\n"
        testo = testo + "PROGRAMMA: " + corto(s.get("Contenuti", ""), 700) + "\n"
        testo = testo + "VERIFICA: " + corto(s.get("Modalità di verifica dell'apprendimento", ""), 450) + " [" + corto(s.get("Modalità di esame", ""), 40) + "]\n"
        testo = testo + "METODI: " + corto(s.get("Metodi didattici", ""), 200) + "\n"
    else:
        chiave = voce["parti"][0]["canale"].get("link", id_esame)
        if chiave in gia:
            righe.append("### " + id_esame + " | " + voce["esame"]["nome"] + " = come " + gia[chiave] + "\n")
            continue
        gia[chiave] = id_esame
        testo = "### " + id_esame + " | " + voce["esame"]["nome"] + "\n"
        for parte in voce["parti"]:
            c = parte["canale"]
            if len(voce["parti"]) > 1:
                testo = testo + "[modulo " + parte["nome"] + "]\n"
            testo = testo + "PROGRAMMA: " + corto(campo(c, "Programma"), 700) + "\n"
            testo = testo + "ESAME: " + corto(campo(c, "Modalit") if False else c.get("Modalità di esame", campo(c, "Modalit� di esame")), 400) + "\n"
            testo = testo + "SVOLGIMENTO: " + corto(c.get("Modalità di svolgimento", campo(c, "Modalit� di svolgimento")), 160) + "\n"
    righe.append(testo)

pezzo = 0
blocco = []
lunghezza = 0
for testo in righe:
    blocco.append(testo)
    lunghezza = lunghezza + len(testo)
    if lunghezza > 38000:
        open("estratti_" + str(pezzo) + ".txt", "w", encoding="utf-8").write("\n".join(blocco))
        pezzo = pezzo + 1
        blocco = []
        lunghezza = 0
if blocco:
    open("estratti_" + str(pezzo) + ".txt", "w", encoding="utf-8").write("\n".join(blocco))
print("estratti in", pezzo + 1, "file")
