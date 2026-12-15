"""Legge i «Percorsi formativi» della Sapienza di più anni di immatricolazione (pagine study-plan del catalogo,
anche quelle dell'archivio) e li salva in coorti.json.

Uso: python leggi_coorti.py CARTELLA_PAGINE
Nella cartella ci sono le pagine scaricate, con nome ANNO_CODICE.html, per esempio 2024_32344.html:
    curl -sL "https://corsidilaurea.uniroma1.it/it/archive/2024/32344/study-plan" -o 2024_32344.html

Come sono fatte le pagine: ogni riga è un insegnamento. Un esame diviso in moduli ha una riga «gruppo» con il suo codice
(data-group-id) seguita dalle righe dei moduli senza codice: i moduli diventano un esame solo. Le righe
«A SCELTA DELLO STUDENTE» sono i CFU a scelta libera. I gruppi di esami opzionali sono nelle finestre (modal).
"""
import glob
import html
import json
import os
import re
import sys


def pulito(testo):
    testo = re.sub(r"<[^>]+>", " ", testo)
    return " ".join(html.unescape(testo).split())


def numero(testo):
    cifre = re.sub(r"\D", "", testo)
    if cifre == "":
        return 0
    return int(cifre)


def leggi_righe(pezzo):
    """Le righe della tabella: gruppi (esami a moduli) e attività, nell'ordine della pagina."""
    righe = []
    for tr in re.findall(r"<tr([^>]*)>(.*?)</tr>", pezzo, re.S):
        attributi, dentro = tr
        gruppo = "data-group-id" in attributi and "group" in attributi
        attivita = "data-activity-id" in attributi
        if not gruppo and not attivita:
            continue
        nome = re.search(r'class="activity-name">(.*?)</span>', dentro, re.S)
        codice = re.search(r'class="activity-code">(.*?)</span>', dentro, re.S)
        celle = re.findall(r"<td[^>]*>(.*?)</td>", dentro, re.S)
        if not nome or len(celle) < 4:
            continue
        lingua = re.search(r"\[(ITA|ENG|FRA)\]", dentro)
        righe.append({
            "gruppo": gruppo,
            "codice": pulito(codice.group(1)) if codice else "",
            "nome": pulito(nome.group(1)),
            "anno": numero(pulito(celle[1])),
            "sem": numero(pulito(celle[2])),
            "cfu": numero(pulito(celle[3])),
            "lingua": lingua.group(1) if lingua else "",
        })
    return righe


def esami_da_righe(righe):
    """Mette insieme moduli e semestri: restituisce gli esami e i CFU a scelta libera."""
    esami = []
    per_codice = {}
    liberi = 0
    gruppo_aperto = None
    for r in righe:
        if r["gruppo"] and r["codice"] == "":
            continue                                   # intestazione della finestra di un gruppo opzionale
        if r["gruppo"]:
            gruppo_aperto = r
            chiave = r["codice"]
            if chiave in per_codice:
                if per_codice[chiave]["sem"] != r["sem"]:
                    per_codice[chiave]["sem"] = "annuale"
                continue
            esame = {"id": r["codice"], "nome": r["nome"], "cfu": r["cfu"], "anno": r["anno"], "sem": r["sem"], "lingua": r["lingua"], "moduli": []}
            per_codice[chiave] = esame
            esami.append(esame)
            continue
        if r["codice"] == "":
            nome = r["nome"].lower()
            if nome.startswith("a scelta dello studente") or nome.startswith("elective course") or nome.startswith("attività a scelta"):
                liberi = liberi + r["cfu"]
                gruppo_aperto = None
                continue
            if gruppo_aperto is None:
                raise SystemExit("modulo senza esame: " + r["nome"])
            padre = per_codice[gruppo_aperto["codice"]]
            padre["moduli"].append(r["nome"])
            if r["sem"] != gruppo_aperto["sem"]:
                padre["sem"] = "annuale"
            continue
        gruppo_aperto = None
        if r["codice"] in per_codice:
            # stesso esame in due semestri: annuale
            if per_codice[r["codice"]]["sem"] != r["sem"]:
                per_codice[r["codice"]]["sem"] = "annuale"
            continue
        esame = {"id": r["codice"], "nome": r["nome"], "cfu": r["cfu"], "anno": r["anno"], "sem": r["sem"], "lingua": r["lingua"], "moduli": []}
        per_codice[r["codice"]] = esame
        esami.append(esame)
    return esami, liberi


def leggi_modale(pagina, id_modale):
    inizio = pagina.find('<div class="modal fade" id="' + id_modale + '"')
    if inizio < 0:
        return None
    fine = len(pagina)
    for segno in ['class="modal fade', "</fieldset>"]:
        posto = pagina.find(segno, inizio + 10)
        if 0 <= posto < fine:
            fine = posto
    pezzo = pagina[inizio:fine]
    titolo = re.search(r"([^<>]*deve acquisire\s*(\d+)\s*CFU[^<]*)", pezzo)
    nome = re.search(r'class="modal-title"[^>]*>(.*?)</', pezzo, re.S)
    esami, _ = esami_da_righe(leggi_righe(pezzo))
    testo_titolo = pulito(nome.group(1)) if nome else ""
    cfu = int(titolo.group(2)) if titolo else 0
    # nelle pagine 2024/25 la frase «deve acquisire N CFU» a volte è sbagliata: vale il titolo «Gruppo opzionale F per 9 CFU» (o «Optional group B for 18 CFU/ECTS»)
    nel_titolo = re.search(r"(?:Gruppo opzionale|Optional group)\s+[A-Z]\d?\s+(?:per|for)\s+(\d+)\s*CFU", testo_titolo)
    if nel_titolo:
        cfu = int(nel_titolo.group(1))
    lettera = re.search(r"(?:Gruppo opzionale|Optional group)\s+([A-Z]\d?)\b", testo_titolo)
    return {"titolo": testo_titolo, "lettera": lettera.group(1) if lettera else "", "regola": pulito(titolo.group(1)) if titolo else "",
            "cfu": cfu, "esami": esami}


def leggi_pagina(percorso):
    pagina = open(percorso, encoding="utf-8").read()
    titolo = re.search(r"<h3>Curricula per l'anno(.*?)</h3>", pagina, re.S)
    curricula = {}
    pezzi = re.split(r'<fieldset\s+class="collapsible curriculum', pagina)
    for pezzo in pezzi[1:]:
        nome = re.search(r'class="panel-title[^"]*"[^>]*>(.*?)</a>', pezzo, re.S)
        nome = pulito(nome.group(1)) if nome else "?"
        pezzo = pezzo.split("</fieldset>")[0]
        senza_modali = pezzo.split('<div class="modal fade')[0]
        esami, liberi = esami_da_righe(leggi_righe(senza_modali))
        gruppi = []
        for id_modale in sorted(set(re.findall(r'data-target="#(modal-[^"]+)"', pezzo))):
            modale = leggi_modale(pagina, id_modale)
            if modale:
                gruppi.append(modale)
        curricula[nome] = {"esami": esami, "liberi": liberi, "gruppi": gruppi}
    return {"titolo": pulito(titolo.group(1)) if titolo else "", "curricula": curricula}


def main():
    cartella = sys.argv[1]
    risultato = {}
    for percorso in sorted(glob.glob(os.path.join(cartella, "*_*.html"))):
        nome = os.path.basename(percorso)[:-5]
        if not re.match(r"^\d{4}_\d+$", nome):
            continue
        risultato[nome] = leggi_pagina(percorso)
        print(nome, risultato[nome]["titolo"])
        for c in risultato[nome]["curricula"]:
            cur = risultato[nome]["curricula"][c]
            totale = sum(e["cfu"] for e in cur["esami"]) + cur["liberi"] + sum(g["cfu"] for g in cur["gruppi"])
            print("   ", c[:40], "| esami", len(cur["esami"]), "| liberi", cur["liberi"], "| gruppi", [(g["lettera"], g["cfu"], len(g["esami"]), sum(e["cfu"] for e in g["esami"])) for g in cur["gruppi"]], "| totale CFU", totale)
    json.dump(risultato, open("coorti.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


main()
