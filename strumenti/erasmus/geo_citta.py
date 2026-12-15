"""Coordinate delle città e distanza in linea d'aria dalla Sapienza (geocodifica di Open-Meteo). Scrive geo.json.
Le città che ci sono già in geo.json non si cercano di nuovo."""
import json
import math
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
DESTINAZIONI = []
for file_js in ["../../erasmus.js", "../../erasmus-economia.js"]:
    app = open(file_js, encoding="utf-8").read()
    DESTINAZIONI = DESTINAZIONI + json.loads(app[app.index("{"):app.rindex("}") + 1])["destinazioni"]
SIGLE = {"Austria": "AT", "Belgio": "BE", "Bulgaria": "BG", "Cipro": "CY", "Croazia": "HR", "Danimarca": "DK", "Estonia": "EE", "Finlandia": "FI", "Francia": "FR",
         "Germania": "DE", "Grecia": "GR", "Irlanda": "IE", "Islanda": "IS", "Lettonia": "LV", "Lituania": "LT", "Lussemburgo": "LU", "Norvegia": "NO", "Olanda": "NL", "Polonia": "PL", "Portogallo": "PT",
         "Regno Unito": "GB", "Repubblica Ceca": "CZ", "Romania": "RO", "Slovacchia": "SK", "Slovenia": "SI", "Spagna": "ES", "Svezia": "SE", "Svizzera": "CH",
         "Turchia": "TR", "Ungheria": "HU"}
ALTRI = {"Friburgo in Brisgovia": "Freiburg im Breisgau", "Corfù": "Corfu", "Las Palmas de Gran Canaria": "Las Palmas", "Vitoria": "Vitoria-Gasteiz", "La Coruña": "A Coruña",
         "Francoforte sul Meno": "Frankfurt am Main", "Avila": "Ávila", "Groninga": "Groningen", "Lovanio": "Leuven", "Treviri": "Trier", "Breslavia": "Wrocław",
         "Gand": "Gent", "Augusta": "Augsburg", "Dresda": "Dresden", "Magonza": "Mainz", "Cordova": "Córdoba", "Friburgo": "Fribourg",
         "Capodistria": "Koper", "Lussemburgo": "Luxembourg", "Iași": "Iasi", "San Cristóbal de La Laguna": "La Laguna"}


def prendi(url):
    richiesta = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
    return json.loads(urllib.request.urlopen(richiesta, timeout=60).read())


def km(a, b, c, d):
    a, b, c, d = map(math.radians, (a, b, c, d))
    h = math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))


luoghi = {}
for d in DESTINAZIONI:
    luoghi[d["citta"]] = d["nazione"]
uscita = json.load(open("geo.json", encoding="utf-8"))
for citta in sorted(luoghi):
    if citta in uscita:
        continue
    sigla = SIGLE[luoghi[citta]]
    scelta = None
    # il nome del posto, quando c'è, va cercato prima: «Augusta» in italiano trova anche Colonia
    for nome in [ALTRI.get(citta), citta]:
        if not nome:
            continue
        for lingua in ["it", "en"]:
            r = prendi("https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode({"name": nome, "count": 10, "language": lingua, "countryCode": sigla}))
            for x in r.get("results", []):
                if x["feature_code"].startswith("PPL") and (scelta is None or x.get("population", 0) > scelta.get("population", 0)):
                    scelta = x
            if scelta:
                break
        if scelta:
            break
    if not scelta:
        print("NON TROVATA", citta, sigla)
        continue
    uscita[citta] = {"lat": round(scelta["latitude"], 3), "lon": round(scelta["longitude"], 3), "quota": scelta.get("elevation"), "km": round(km(41.903, 12.515, scelta["latitude"], scelta["longitude"]))}
    print(citta, "|", scelta["name"], scelta.get("admin1"), sigla, scelta.get("population"), uscita[citta]["km"], "km")
    time.sleep(0.05)
json.dump(uscita, open("geo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
