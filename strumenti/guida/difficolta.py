"""Calcola il punteggio di difficoltà di ogni esame e prepara la pagina con la classifica.

Cinque parti, ognuna da 1 a 10, con i pesi scelti dall'utente:
  Tipologia 20%  - dalle modalità d'esame della guida: più prove = più difficile, l'orale pesa più dello scritto,
                   solo lavori (progetti, homework, presentazioni) è il caso più facile
  Contenuto 35%  - quanto sono difficili gli argomenti (voto c in valutazioni.json)
  CFU/difficoltà 20% - difficoltà degli argomenti rispetto ai CFU (c / CFU, riportato su 1-10)
  CFU/grandezza  15% - quantità di materiale rispetto ai CFU (g / CFU, riportato su 1-10)
  CFU 10%        - più CFU = più difficile (6 -> 1, 12 -> 10)
Uso: python difficolta.py  (dalla cartella strumenti/guida)
"""
import json
import re

PESI = {"tipologia": 0.20, "contenuto": 0.35, "cfu_difficolta": 0.20, "cfu_grandezza": 0.15, "cfu": 0.10}
# quanto aggiunge ogni tipo di prova alla tipologia (si parte da 1, massimo 10)
PUNTI_PROVA = {"orale": 4, "scritto": 3, "pratica": 3, "progetto": 1.5, "homework": 1, "presentazione": 1}

testo_guida = open("../../guida.js", encoding="utf-8").read()
guida = json.loads(testo_guida[testo_guida.index("{"):testo_guida.rindex("}") + 1])
valutazioni = json.load(open("valutazioni.json", encoding="utf-8"))
corsi_js = open("../../corsi.js", encoding="utf-8").read()

# CFU, nome e corsi di ogni esame
info = {}
corso = ""
for riga in corsi_js.split("\n"):
    trovato = re.search(r'^    nome: "([^"]+)",', riga)
    if trovato:
        corso = trovato.group(1)
    trovato = re.search(r'\{ id: "([^"]+)", nome: "([^"]+)", cfu: (\d+)', riga)
    if trovato:
        id_esame = trovato.group(1)
        if id_esame not in info:
            info[id_esame] = {"nome": trovato.group(2), "cfu": int(trovato.group(3)), "corsi": []}
        if corso not in info[id_esame]["corsi"]:
            info[id_esame]["corsi"].append(corso)


def tipologia(prove):
    if len(prove) == 0:
        return None
    punti = 1
    for prova in prove:
        punti = punti + PUNTI_PROVA.get(prova, 1)
    if punti > 10:
        punti = 10
    return punti


def su_dieci(valore, minimo, massimo):
    if massimo == minimo:
        return 5.5
    return 1 + 9 * (valore - minimo) / (massimo - minimo)


righe = []
for id_esame in guida:
    if id_esame not in valutazioni or id_esame not in info:
        print("manca", id_esame)
        continue
    voce = guida[id_esame]
    righe.append({"id": id_esame, "nome": info[id_esame]["nome"], "corsi": info[id_esame]["corsi"],
                  "cfu": info[id_esame]["cfu"], "prove": voce.get("esame", []),
                  "c": valutazioni[id_esame]["c"], "g": valutazioni[id_esame]["g"],
                  "scheda_vuota": len(voce.get("esame", [])) == 0})

# i rapporti con i CFU, poi riportati su 1-10 rispetto a tutti gli esami
rapporti_c = []
rapporti_g = []
tutti_cfu = []
for riga in righe:
    rapporti_c.append(riga["c"] / riga["cfu"])
    rapporti_g.append(riga["g"] / riga["cfu"])
    tutti_cfu.append(riga["cfu"])

tipologie_note = []
for riga in righe:
    t = tipologia(riga["prove"])
    if t is not None:
        tipologie_note.append(t)
tipologie_note.sort()
mediana = tipologie_note[len(tipologie_note) // 2]

for riga in righe:
    t = tipologia(riga["prove"])
    if t is None:
        t = mediana
    riga["tipologia"] = round(t, 2)
    riga["contenuto"] = riga["c"]
    riga["cfu_difficolta"] = round(su_dieci(riga["c"] / riga["cfu"], min(rapporti_c), max(rapporti_c)), 2)
    riga["cfu_grandezza"] = round(su_dieci(riga["g"] / riga["cfu"], min(rapporti_g), max(rapporti_g)), 2)
    riga["punti_cfu"] = round(su_dieci(riga["cfu"], min(tutti_cfu), max(tutti_cfu)), 2)
    totale = (PESI["tipologia"] * riga["tipologia"] + PESI["contenuto"] * riga["contenuto"] +
              PESI["cfu_difficolta"] * riga["cfu_difficolta"] + PESI["cfu_grandezza"] * riga["cfu_grandezza"] +
              PESI["cfu"] * riga["punti_cfu"])
    riga["totale"] = round(totale, 2)

# classifica: dal più difficile
for a in range(len(righe)):
    for b in range(a + 1, len(righe)):
        if righe[b]["totale"] > righe[a]["totale"]:
            scambio = righe[a]
            righe[a] = righe[b]
            righe[b] = scambio

json.dump(righe, open("difficolta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("esami:", len(righe), "da", righe[-1]["totale"], "a", righe[0]["totale"], "· tipologia mediana per le schede vuote:", mediana)

pagina = open("classifica_modello.html", encoding="utf-8").read()
pagina = pagina.replace("/*DATI*/", "var ESAMI = " + json.dumps(righe, ensure_ascii=False) + ";")
open("classifica_difficolta.html", "w", encoding="utf-8").write(pagina)
print("pagina: classifica_difficolta.html")

# ---------- il file per l'app: difficolta.js ----------
SOGLIE = [4.95, 5.97]  # scelte dall'utente il 9/12/2026 (dopo i nuovi pesi): facile < 4,95 <= media < 5,97 <= difficile
motivi = json.load(open("motivi.json", encoding="utf-8"))
esami_app = {}
posizione = 0
for numero in range(len(righe)):
    riga = righe[numero]
    if numero == 0 or riga["totale"] != righe[numero - 1]["totale"]:
        posizione = numero + 1
    classe = "facile"
    if riga["totale"] >= SOGLIE[0]:
        classe = "media"
    if riga["totale"] >= SOGLIE[1]:
        classe = "difficile"
    motivo = motivi.get(riga["id"], {})
    esami_app[riga["id"]] = {
        "totale": riga["totale"], "classe": classe, "posizione": posizione,
        "tipologia": riga["tipologia"], "contenuto": riga["contenuto"], "grandezza": riga["g"],
        "cfuDifficolta": riga["cfu_difficolta"], "cfuGrandezza": riga["cfu_grandezza"], "puntiCfu": riga["punti_cfu"],
        "prove": riga["prove"], "cfu": riga["cfu"], "schedaVuota": riga["scheda_vuota"],
        "percheContenuto": motivo.get("c", ""), "percheGrandezza": motivo.get("g", "")
    }
    if not motivo:
        print("senza motivo:", riga["id"])
dati_app = {"soglie": SOGLIE, "pesi": PESI, "puntiProva": PUNTI_PROVA, "tipologiaMediana": mediana,
            "quanti": len(righe), "esami": esami_app}
open("../../difficolta.js", "w", encoding="utf-8", newline="\n").write(
    "// Difficoltà degli esami: punteggi calcolati da strumenti/guida/difficolta.py (non modificare a mano).\n"
    "var DIFFICOLTA = " + json.dumps(dati_app, ensure_ascii=False) + ";\n")
print("scritto difficolta.js")
