"""Livelli dei prezzi per Paese rispetto all'Italia (Eurostat prc_ppp_ind_1, ultimo anno). Scrive prezzi.json."""
import json
import sys
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_ppp_ind_1?format=JSON&lang=EN&indic_ppp=PLI_EU27_2020&lastTimePeriod=1"
VOCI = {"tutto": "E011", "spesa": "A0101", "casa": "A0104", "mezzi": "A010703", "fuori": "A0111"}
PAESI = {"Austria": "AT", "Belgio": "BE", "Bulgaria": "BG", "Cipro": "CY", "Croazia": "HR", "Danimarca": "DK", "Estonia": "EE", "Finlandia": "FI", "Francia": "FR",
         "Germania": "DE", "Grecia": "EL", "Irlanda": "IE", "Islanda": "IS", "Lettonia": "LV", "Lituania": "LT", "Lussemburgo": "LU", "Norvegia": "NO", "Olanda": "NL", "Polonia": "PL", "Portogallo": "PT",
         "Regno Unito": "UK", "Repubblica Ceca": "CZ", "Romania": "RO", "Slovacchia": "SK", "Slovenia": "SI", "Spagna": "ES", "Svezia": "SE", "Svizzera": "CH",
         "Turchia": "TR", "Ungheria": "HU"}
indici = {}
for voce in VOCI:
    r = urllib.request.Request(BASE + "&ppp_cat18=" + VOCI[voce], headers={"User-Agent": "python-urllib"})
    d = json.loads(urllib.request.urlopen(r, timeout=60).read())
    posti = d["dimension"]["geo"]["category"]["index"]
    assert len(d["value"]) <= len(posti), d["size"]
    for sigla in posti:
        v = d["value"].get(str(posti[sigla]))
        indici.setdefault(sigla, {})[voce] = v
    print(voce, d["dimension"]["time"]["category"]["index"], d["updated"], "Italia", indici["IT"][voce])
uscita = {}
for p in PAESI:
    mio = indici.get(PAESI[p])
    if not mio or mio["tutto"] is None:
        print("MANCA", p)
        continue
    uscita[p] = {}
    for voce in VOCI:
        if mio[voce] is not None:
            uscita[p][voce] = round(mio[voce] / indici["IT"][voce] * 100 - 100)
for p in sorted(uscita, key=lambda x: uscita[x]["tutto"]):
    print(p, uscita[p])
json.dump(uscita, open("prezzi.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
