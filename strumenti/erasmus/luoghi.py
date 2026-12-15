"""Scrive erasmus-luoghi.js: per ogni Paese i prezzi rispetto all'Italia e la borsa, per ogni città clima, viaggio e link a Erappmus.

Dati di partenza (in questa cartella):
    prezzi.json            Eurostat, livelli dei prezzi per Paese (prezzi_paesi.py)
    geo.json, clima.json   Open-Meteo: coordinate, distanza da Roma e temperature medie (geo_citta.py, clima_citta.py)
    erappmus.json          le pagine di erappmus.com delle nostre città (solo i link)
    borsa e contributo viaggio: pagina della Sapienza, qui sotto
Uso: python luoghi.py ../../erasmus.js ../../erasmus-economia.js ../../erasmus-luoghi.js
(i file delle destinazioni possono essere più di uno: l'ultimo è quello da scrivere)
"""
import json
import sys

# https://www.uniroma1.it/it/pagina/contributi-mobilita-erasmus-studio-paesi-ue-svizzera-e-regno-unito (a.a. 2026/2027)
GRUPPO_1 = ["Austria", "Belgio", "Danimarca", "Finlandia", "Francia", "Germania", "Irlanda", "Islanda", "Lussemburgo", "Norvegia", "Olanda", "Svezia", "Regno Unito", "Svizzera"]
GRUPPO_2 = ["Bulgaria", "Cipro", "Croazia", "Estonia", "Grecia", "Lettonia", "Lituania", "Polonia", "Portogallo", "Repubblica Ceca", "Romania", "Slovacchia", "Slovenia", "Spagna", "Turchia", "Ungheria"]
FASCE_VIAGGIO = [[10, 28], [100, 211], [500, 309], [2000, 395], [3000, 580], [4000, 1188]]


def leggi(nome):
    return json.load(open(nome, encoding="utf-8"))


# il contributo viaggio; vicino al limite di una fascia (20 km) si danno tutti e due gli importi
def viaggio(km):
    importi = []
    for prova in [km - 20, km, km + 20]:
        importo = 0
        for (da, euro) in FASCE_VIAGGIO:
            if prova >= da:
                importo = euro
        if importo not in importi:
            importi.append(importo)
    return importi


def main():
    destinazioni = []
    for nome in sys.argv[1:-1]:
        testo = open(nome, encoding="utf-8").read()
        destinazioni = destinazioni + json.loads(testo[testo.index("{"):testo.rindex("}") + 1])["destinazioni"]
    prezzi = leggi("prezzi.json")
    geo = leggi("geo.json")
    clima = leggi("clima.json")
    link = leggi("erappmus.json")
    paesi = {}
    citta = {}
    sedi = {}
    senza = []
    for d in destinazioni:
        n = d["nazione"]
        if n not in paesi:
            paesi[n] = {"prezzi": prezzi[n]}
            if n in GRUPPO_1:
                paesi[n]["borsa"] = 400
            elif n in GRUPPO_2:
                paesi[n]["borsa"] = 350
            else:
                raise SystemExit("manca il gruppo della borsa: " + n)
        c = d["citta"]
        if c not in citta:
            t = clima[c]
            citta[c] = {"km": geo[c]["km"], "viaggio": viaggio(geo[c]["km"]), "clima": [t["10"][:2], t["01"][:2], t["05"][:2]]}
            if c in link:
                citta[c]["link"] = link[c]
            else:
                senza.append(c + " (" + n + ")")
        # se il sito ha proprio il comune della sede (Cergy, Freising) il link va lì
        if "sede" in d and not d.get("piuSedi") and d["sede"] in link:
            sedi[d["sede"]] = link[d["sede"]]
    righe = ["// Erasmus: prezzi e borsa per Paese; distanza, viaggio, clima e link a Erappmus per città.",
             "// Generato da strumenti/erasmus/luoghi.py: non modificare a mano. Fonti: Eurostat 2025 (prc_ppp_ind_1),",
             "// Sapienza (contributi 2026/2027), Open-Meteo con dati Copernicus ERA5 (CC BY 4.0), elenco di erappmus.com.",
             "var ERASMUS_PAESI = {"]
    pezzi = []
    for n in sorted(paesi):
        pezzi.append(json.dumps(n, ensure_ascii=False) + ": " + json.dumps(paesi[n], ensure_ascii=False))
    righe.append(",\n".join(pezzi) + "\n};\nvar ERASMUS_CITTA = {")
    pezzi = []
    for c in sorted(citta):
        pezzi.append(json.dumps(c, ensure_ascii=False) + ": " + json.dumps(citta[c], ensure_ascii=False))
    righe.append(",\n".join(pezzi) + "\n};")
    righe.append("var ERASMUS_SEDI_LINK = " + json.dumps(sedi, ensure_ascii=False) + ";")
    open(sys.argv[-1], "w", encoding="utf-8", newline="\n").write("\n".join(righe) + "\n")
    print("paesi", len(paesi), "citta", len(citta), "con link", len(citta) - len(senza), "sedi", sedi)
    print("senza pagina:", ", ".join(senza).encode("ascii", "replace").decode())
    for c in citta:
        if len(citta[c]["viaggio"]) > 1:
            print("vicino al limite:", c, citta[c]["km"], citta[c]["viaggio"])


main()
