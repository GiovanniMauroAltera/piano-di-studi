"""Massima e minima media di ottobre, gennaio e maggio (Open-Meteo, dati ERA5, anni pari 2016-2024). Scrive clima.json.
Fa pause tra le richieste per restare nei limiti gratuiti: ci mette una decina di minuti.
Cerca solo le città che non sono ancora in clima.json (con --rifai tutte)."""
import json
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
geo = json.load(open("geo.json", encoding="utf-8"))
vecchio = json.load(open("clima.json", encoding="utf-8"))
citta = []
for c in geo:
    if c not in vecchio or "--rifai" in sys.argv:
        citta.append(c)
print("città da cercare:", len(citta))
somme = {}
for c in citta:
    somme[c] = {"10": [[], []], "01": [[], []], "05": [[], []]}
MESI = [("10", "31"), ("01", "31"), ("05", "31")]
for anno in range(2016, 2026):
    if anno % 2 == 1 and "--tutti" not in sys.argv:
        continue
    for (mese, fine) in MESI:
        for inizio in range(0, len(citta), 45):
            gruppo = citta[inizio:inizio + 45]
            q = {"latitude": ",".join(str(geo[c]["lat"]) for c in gruppo), "longitude": ",".join(str(geo[c]["lon"]) for c in gruppo),
                 "start_date": "%d-%s-01" % (anno, mese), "end_date": "%d-%s-%s" % (anno, mese, fine),
                 "daily": "temperature_2m_max,temperature_2m_min", "timezone": "UTC"}
            r = urllib.request.Request("https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode(q), headers={"User-Agent": "python-urllib"})
            risposte = json.loads(urllib.request.urlopen(r, timeout=120).read())
            for c, x in zip(gruppo, risposte):
                somme[c][mese][0] += [v for v in x["daily"]["temperature_2m_max"] if v is not None]
                somme[c][mese][1] += [v for v in x["daily"]["temperature_2m_min"] if v is not None]
            time.sleep(12)
    print(anno, "ok", flush=True)
uscita = vecchio
for c in citta:
    uscita[c] = {}
    for mese in somme[c]:
        mas, minime = somme[c][mese]
        uscita[c][mese] = [round(sum(mas) / len(mas)), round(sum(minime) / len(minime)), len(mas)]
json.dump(uscita, open("clima.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for c in citta:
    print(c, uscita[c])
