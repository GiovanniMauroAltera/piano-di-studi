"""Scarica le schede (programma) degli insegnamenti Ca' Foscari del curriculum Paesi arabi."""
import json
import re
import sys
import time
import html
import urllib.request

INSEGNAMENTI = {"LM3085": "743229", "LM055C": "743234", "LM056C": "743227", "LM057C": "743236",
                "LM3250": "743231", "LM6190": "761605", "LM4000": "743230", "LM6125": "718236",
                "LM0215": "761603", "LM8120": "718224", "LM5020": "761606", "LM2200": "761604"}
SEZIONI = ["Inquadramento dell'insegnamento nel percorso del corso di studio", "Risultati di apprendimento attesi",
           "Prerequisiti", "Contenuti", "Testi di riferimento", "Modalità di verifica dell'apprendimento",
           "Modalità di esame", "Graduazione dei voti", "Metodi didattici", "Altre informazioni",
           "Obiettivi Agenda 2030 per lo sviluppo sostenibile"]


def scarica(indirizzo):
    richiesta = urllib.request.Request(indirizzo, headers={"User-Agent": "Mozilla/5.0 (guida esami personale)"})
    return urllib.request.urlopen(richiesta, timeout=30).read().decode("utf-8", "replace")


def righe_pulite(pagina):
    inizio = pagina.find("<main")
    pagina = pagina[inizio:]
    pagina = re.sub(r"<script.*?</script>", "", pagina, flags=re.S)
    pagina = re.sub(r"<(br|/p|/li|/div|/h\d|/dt|/dd)[^>]*>", "\n", pagina)
    pagina = re.sub(r"<[^>]+>", "", pagina)
    pagina = html.unescape(pagina)
    righe = []
    for riga in pagina.split("\n"):
        riga = riga.strip()
        if riga != "":
            righe.append(riga)
    return righe


def dopo(righe, etichetta):
    for i in range(len(righe) - 1):
        if righe[i] == etichetta:
            return righe[i + 1]
    return ""


risultati = []
for codice in INSEGNAMENTI:
    numero = INSEGNAMENTI[codice]
    righe = righe_pulite(scarica("https://www.unive.it/data/insegnamento/" + numero + "/programma"))
    time.sleep(0.5)
    scheda = {"codice": codice, "link": "https://www.unive.it/data/insegnamento/" + numero}
    scheda["lingua"] = dopo(righe, "Lingua di insegnamento")
    scheda["periodo"] = dopo(righe, "Periodo")
    scheda["titolo_inglese"] = dopo(righe, "Titolo corso in inglese")
    sezione = None
    for riga in righe:
        if riga in SEZIONI:
            sezione = riga
            scheda[sezione] = ""
            continue
        if riga.startswith("Il/la docente ha il dovere") or riga.startswith("Cerca nel sito"):
            sezione = None
            continue
        if sezione:
            scheda[sezione] = scheda[sezione] + riga + "\n"
    # i docenti sono nella pagina principale
    principale = righe_pulite(scarica("https://www.unive.it/data/insegnamento/" + numero))
    time.sleep(0.5)
    docenti = []
    dentro = False
    for riga in principale:
        if riga == "Docenti":
            dentro = True
            continue
        if dentro:
            if riga.startswith("Corsi di studio") or riga.startswith("Materiali") or riga.startswith("Mutua"):
                break
            docenti.append(riga)
    scheda["docenti"] = docenti
    risultati.append(scheda)
    print(codice, len(scheda), "campi", file=sys.stderr)

json.dump(risultati, open("grezzo/cafoscari.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("salvati", len(risultati))
