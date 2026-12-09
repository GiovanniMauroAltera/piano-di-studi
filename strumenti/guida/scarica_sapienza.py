"""Scarica le schede degli insegnamenti dal catalogo Sapienza e le salva in grezzo/sapienza.json.
Per ogni corso legge l'elenco degli insegnamenti 2026 (e 2025 per quelli che mancano),
apre ogni scheda (?channel=0, o il primo canale) e tiene le sezioni con i titoli h4."""
import json
import re
import sys
import time
import html
import urllib.request

BASE = "https://corsidilaurea.uniroma1.it"
CORSI = ["33519", "33518", "33517"]
ANNI = ["2026", "2025"]


def scarica(indirizzo):
    for tentativo in range(3):
        try:
            richiesta = urllib.request.Request(indirizzo, headers={"User-Agent": "Mozilla/5.0 (guida esami personale)"})
            risposta = urllib.request.urlopen(richiesta, timeout=30)
            return risposta.read().decode("utf-8", "replace")
        except Exception as errore:
            print("  errore", errore, "riprovo", file=sys.stderr)
            time.sleep(2)
    return ""


def testo_pulito(pezzo):
    pezzo = re.sub(r"<br\s*/?>", "\n", pezzo)
    pezzo = re.sub(r"</(p|li|div)>", "\n", pezzo)
    pezzo = re.sub(r"<[^>]+>", "", pezzo)
    pezzo = html.unescape(pezzo)
    righe = []
    for riga in pezzo.split("\n"):
        riga = riga.strip()
        if riga != "":
            righe.append(riga)
    return "\n".join(righe)


def leggi_scheda(pagina):
    scheda = {}
    titolo = re.search(r"<h3[^>]*>(.*?)</h3>", pagina, re.S)
    if titolo:
        scheda["titolo"] = testo_pulito(titolo.group(1))
    # le sezioni: dal titolo h4 fino al titolo h4 successivo
    pezzi = re.split(r"<h4[^>]*>", pagina)
    for pezzo in pezzi[1:]:
        fine_titolo = pezzo.find("</h4>")
        if fine_titolo < 0:
            continue
        nome = testo_pulito(pezzo[:fine_titolo])
        contenuto = pezzo[fine_titolo + 5:]
        # fermarsi prima del piè di pagina
        taglio = contenuto.find("<footer")
        if taglio >= 0:
            contenuto = contenuto[:taglio]
        contenuto = testo_pulito(contenuto)
        if nome and nome != "Warning message":
            scheda[nome] = contenuto
    codici = re.findall(r"\b(1\d{6,7}|AAF\d{3,4})\b", pagina)
    scheda["codici"] = sorted(set(codici))
    return scheda


risultati = []
visti = {}
for corso in CORSI:
    for anno in ANNI:
        elenco = scarica(BASE + "/it/timeview/" + anno + "/" + corso + "/attendance/lessons-plan")
        link = re.findall(r'<a[^>]+href="(/it/timeview/' + anno + '/' + corso + r'/attendance/lesson/[^"]+)"[^>]*>(.*?)</a>', elenco, re.S)
        print(corso, anno, len(link), "insegnamenti", file=sys.stderr)
        for indirizzo, nome in link:
            nome = testo_pulito(nome)
            chiave = corso + "|" + nome.lower()
            if chiave in visti:
                continue
            pagina = scarica(BASE + indirizzo)
            canali = re.findall(r'href="(https://corsidilaurea\.uniroma1\.it' + re.escape(indirizzo) + r'\?channel=[^"]+)"[^>]*>(.*?)</a>', pagina, re.S)
            scheda_canali = []
            if len(canali) == 0:
                canali = [(BASE + indirizzo + "?channel=0", "Canale unico")]
            for indirizzo_canale, nome_canale in canali[:3]:
                time.sleep(0.4)
                pagina_canale = scarica(html.unescape(indirizzo_canale))
                scheda = leggi_scheda(pagina_canale)
                scheda["canale"] = testo_pulito(nome_canale)
                scheda["link"] = html.unescape(indirizzo_canale)
                scheda_canali.append(scheda)
            visti[chiave] = True
            risultati.append({"corso": corso, "anno": anno, "nome": nome, "pagina": BASE + indirizzo, "canali": scheda_canali})
            print("  ", anno, nome, len(scheda_canali), "canali", file=sys.stderr)

json.dump(risultati, open("grezzo/sapienza.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("salvati", len(risultati))
