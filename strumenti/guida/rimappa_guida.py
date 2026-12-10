"""Porta guida.js, valutazioni.json e motivi.json sui codici d'esame del piano 2026/27.

Usa MIGRAZIONE_ESAMI di corsi.js (codice vecchio -> nuovo), aggiunge gli esami di esami_extra.json
e toglie quelli che non sono più in nessun corso. Va lanciato dopo costruisci.py e prima di difficolta.py.
Uso (dalla cartella strumenti/guida): python rimappa_guida.py
"""
import json
import re

testo_corsi = open("../../corsi.js", encoding="utf-8").read()
migrazione = json.loads(testo_corsi[testo_corsi.index("var MIGRAZIONE_ESAMI = ") + len("var MIGRAZIONE_ESAMI = "):testo_corsi.rindex("}") + 1])

# esami attuali con i loro CFU
attuali = {}
for trovato in re.finditer(r'\{ id: "([^"]+)", nome: "([^"]+)", cfu: (\d+)([^}]*)\}', testo_corsi):
    if "senzaVoto" in trovato.group(4):
        continue
    attuali[trovato.group(1)] = int(trovato.group(3))


def rimappa(dati, cfu_vecchi):
    """dati: id -> valore. Se due codici vecchi vanno sullo stesso nuovo, vince quello con gli stessi CFU."""
    nuovi = {}
    for vecchio in dati:
        if vecchio.startswith("_"):
            nuovi[vecchio] = dati[vecchio]
            continue
        nuovo = migrazione.get(vecchio, vecchio)
        if nuovo not in attuali:
            continue
        if nuovo in nuovi and cfu_vecchi.get(vecchio) != attuali[nuovo]:
            continue
        nuovi[nuovo] = dati[vecchio]
    return nuovi


testo_guida = open("../../guida.js", encoding="utf-8").read()
guida = json.loads(testo_guida[testo_guida.index("{"):testo_guida.rindex("}") + 1])
# CFU degli esami vecchi: dalla guida non si sanno, si prendono dal vecchio elenco se c'è
try:
    cfu_vecchi = json.load(open("cfu_vecchi.json", encoding="utf-8"))
except FileNotFoundError:
    cfu_vecchi = {}

guida = rimappa(guida, cfu_vecchi)
extra = json.load(open("esami_extra.json", encoding="utf-8"))
for chiave in extra:
    if not chiave.startswith("_"):
        guida[chiave] = extra[chiave]
mancano = []
for id_esame in attuali:
    if id_esame not in guida:
        mancano.append(id_esame)
print("esami nella guida:", len(guida), "· senza scheda:", mancano)
intestazione = testo_guida[:testo_guida.index("var GUIDA")]
open("../../guida.js", "w", encoding="utf-8", newline="\n").write(intestazione + "var GUIDA = " + json.dumps(guida, ensure_ascii=False, indent=1) + ";\n")

for nome in ["valutazioni.json", "motivi.json"]:
    dati = json.load(open(nome, encoding="utf-8"))
    dati = rimappa(dati, cfu_vecchi)
    json.dump(dati, open(nome, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(nome, len(dati) - 1, "esami")
