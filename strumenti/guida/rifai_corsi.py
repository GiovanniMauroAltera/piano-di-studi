"""Rifà i corsi della Sapienza in corsi.js dai piani ufficiali 2026/27 (piani.json) e prepara
la tabella codice vecchio -> codice nuovo per spostare i dati già inseriti dagli utenti."""
import json
import re
import sys

percorso_corsi = sys.argv[1]
vecchio = open(percorso_corsi, encoding="utf-8").read()
piani = json.load(open("piani.json", encoding="utf-8"))


def norm(testo):
    testo = testo.lower().replace("'", "").replace("’", "")
    testo = testo.replace("à", "a").replace("è", "e").replace("é", "e").replace("ì", "i").replace("ò", "o").replace("ù", "u")
    testo = re.sub(r"[^a-z0-9 ]", " ", testo)
    return " ".join(testo.split())


# gli esami che ci sono adesso in corsi.js (per tenere i nomi scritti bene e per la migrazione)
vecchi = []
corso = None
for riga in vecchio.split("\n"):
    trovato = re.search(r'^    id: "([^"]+)"', riga)
    if trovato:
        corso = trovato.group(1)
    trovato = re.search(r'\{ id: "([^"]+)", nome: "([^"]+)", cfu: (\d+)', riga)
    if trovato and corso != "lmr40-arabi":
        vecchi.append({"id": trovato.group(1), "nome": trovato.group(2), "cfu": int(trovato.group(3)), "corso": corso})

# i moduli senza codice nella pagina: si mettono insieme nell'esame «padre»
MODULI = {
    "fundamentals of statistical learning i": ("10631198", "Fundamentals of Statistical Learning", 12, "annuale"),
    "fundamentals of statistical learning ii": ("10631198", "Fundamentals of Statistical Learning", 12, "annuale"),
    "eni unit 1": ("10631208", "Economics of Network Industries", 6, None),
    "eni unit 2": ("10631208", "Economics of Network Industries", 6, None),
    "statistica": ("10630296", "Probabilità e statistica", 12, None),
    "probabilita": ("10630296", "Probabilità e statistica", 12, None),
    "big data analytics": ("10630207", "Big data analytics", 6, None),
    "development economics": ("10630863", "Development economics and finance", 9, None),
    "development finance": ("10630863", "Development economics and finance", 9, None),
}

CORSI_APP = [
    {"id": "ds", "nome": "Data Science", "laurea": "Data Science", "codice": "33519", "pagina": ("33519", "Curriculum unico")},
    {"id": "ss-bio", "nome": "Biostatistica", "laurea": "Scienze statistiche", "codice": "33518", "pagina": ("33518", "Biostatistica")},
    {"id": "ss-da", "nome": "Data analytics", "laurea": "Scienze statistiche", "codice": "33518", "pagina": ("33518", "Data analytics")},
    {"id": "ss-ds", "nome": "Demografico sociale", "laurea": "Scienze statistiche", "codice": "33518", "pagina": ("33518", "Demografico sociale")},
    {"id": "sma-da", "nome": "Data analyst", "laurea": "Statistical Methods and Applications", "codice": "33517", "pagina": ("33517", "Data analyst")},
    {"id": "sma-qe", "nome": "Quantitative economics", "laurea": "Statistical Methods and Applications", "codice": "33517", "pagina": ("33517", "Quantitative economics")},
    {"id": "sma-os", "nome": "Official Statistics", "laurea": "Statistical Methods and Applications", "codice": "33517", "pagina": ("33517", "Official Statistics")},
]


def trova_pagina(codice, inizio):
    for nome in piani[codice]:
        if nome.startswith(inizio):
            return piani[codice][nome]
    raise SystemExit("manca " + codice + " " + inizio)


def nome_bello(nome_ufficiale, cfu):
    # se l'esame c'era già, si tiene il nome scritto nell'app
    for v in vecchi:
        if norm(v["nome"]) == norm(nome_ufficiale):
            return v["nome"]
    testo = nome_ufficiale.strip()
    if testo.isupper():
        testo = testo.lower()
        testo = testo[:1].upper() + testo[1:]
    elif testo[:1].islower():
        testo = testo[:1].upper() + testo[1:]
    return testo


def sistema_moduli(righe):
    """Mette insieme i moduli senza codice; restituisce la lista di esami con codice."""
    esami = []
    visti = {}
    for r in righe:
        codice = r["codice"]
        nome = r["nome"]
        sem = r["sem"]
        cfu = r["cfu"]
        chiave = norm(nome)
        if not codice:
            if chiave.startswith("a scelta dello studente") or chiave.startswith("elective course"):
                esami.append({"libera": cfu})
                continue
            if chiave in MODULI:
                codice, nome, cfu, sem_fisso = MODULI[chiave]
                if sem_fisso:
                    sem = sem_fisso
            else:
                raise SystemExit("modulo sconosciuto: " + nome)
        if codice in visti:
            # stesso esame su due semestri (corso annuale)
            if visti[codice]["sem"] != sem and MODULI.get(chiave, (0, 0, 0, None))[3] == "annuale":
                visti[codice]["sem"] = "annuale"
            continue
        esame = {"id": codice, "nome": nome, "cfu": cfu, "anno": r["anno"], "sem": sem, "lingua": r["lingua"]}
        visti[codice] = esame
        esami.append(esame)
    return esami


def lettera(titolo):
    trovato = re.search(r"(?:Gruppo opzionale|Optional group)\s+([A-Z]\d?)", titolo)
    if trovato:
        return trovato.group(1)
    raise SystemExit("gruppo senza lettera: " + titolo)


def testo_gruppo(cfu, esami, lettera_gruppo):
    if lettera_gruppo == "F":
        return str(cfu) + " CFU a scelta tra laboratori e altre attività"
    tutti = []
    for e in esami:
        tutti.append(e["cfu"])
    if len(set(tutti)) == 1 and cfu % tutti[0] == 0:
        quanti = cfu // tutti[0]
        if quanti == 1:
            return "Scegline 1 (" + str(cfu) + " CFU)"
        return "Scegline " + str(quanti) + " (" + str(cfu) + " CFU)"
    return str(cfu) + " CFU a scelta"


def riga_esame(e, tipo, lingua_corso):
    pezzi = ['id: "' + e["id"] + '"', 'nome: "' + nome_bello(e["nome"], e["cfu"]).replace('"', '\\"') + '"', "cfu: " + str(e["cfu"]),
             "anno: " + str(e["anno"])]
    if e["sem"] == "annuale":
        pezzi.append('sem: "annuale"')
    else:
        pezzi.append("sem: " + str(e["sem"]))
    pezzi.append('tipo: "' + tipo + '"')
    if e["lingua"] == "ENG" and lingua_corso == "ITA":
        pezzi.append('lingua: "in inglese"')
    if e["lingua"] == "ITA" and lingua_corso == "ENG":
        pezzi.append('lingua: "in italiano"')
    if e["id"].startswith("AAF"):
        pezzi.append("senzaVoto: true")
    return "      { " + ", ".join(pezzi) + " }"


blocchi = []
tutti_nuovi = []
for c in CORSI_APP:
    pagina = trova_pagina(c["pagina"][0], c["pagina"][1])
    principali = sistema_moduli(pagina["esami"])
    lingua_corso = "ITA" if c["codice"] == "33518" else "ENG"
    cfu_liberi = 0
    righe = []
    totale = 0
    for e in principali:
        if "libera" in e:
            cfu_liberi = cfu_liberi + e["libera"]
            continue
        righe.append(riga_esame(e, "obbligatorio", lingua_corso))
        tutti_nuovi.append((c["id"], e))
        totale = totale + e["cfu"]
    gruppi = []
    for g in sorted(pagina["gruppi"], key=lambda x: lettera(x["titolo"])):
        l = lettera(g["titolo"])
        esami_gruppo = sistema_moduli(g["esami"])
        gruppi.append('      { tipo: "' + l + '", cfu: ' + str(g["cfu"]) + ', testo: "' + testo_gruppo(g["cfu"], esami_gruppo, l) + '" }')
        righe.append("")
        righe.append("      // gruppo " + l + ": " + str(g["cfu"]) + " CFU a scelta")
        for e in esami_gruppo:
            righe.append(riga_esame(e, l, lingua_corso))
            tutti_nuovi.append((c["id"], e))
        totale = totale + g["cfu"]
    totale = totale + cfu_liberi
    print(c["id"], "CFU totali:", totale, "| liberi:", cfu_liberi, "| gruppi:", [lettera(g["titolo"]) for g in pagina["gruppi"]])
    # le righe di esami separate da virgole (le righe vuote e i commenti no)
    righe_finali = []
    for i in range(len(righe)):
        riga = righe[i]
        if riga.startswith("      {"):
            # c'è un altro esame dopo?
            dopo = False
            for j in range(i + 1, len(righe)):
                if righe[j].startswith("      {"):
                    dopo = True
                    break
            if dopo:
                riga = riga + ","
        righe_finali.append(riga)
    blocco = ("  {\n" + '    id: "' + c["id"] + '",\n' + '    nome: "' + c["nome"] + '",\n' + '    laurea: "' + c["laurea"] + '",\n' +
              '    codice: "' + c["codice"] + '",\n' + "    cfuLiberi: " + str(cfu_liberi) + ",\n" + "    gruppi: [\n" + ",\n".join(gruppi) + "\n    ],\n" +
              "    esami: [\n" + "\n".join(righe_finali) + "\n    ]\n  }")
    blocchi.append(blocco)

# migrazione: codice vecchio -> codice nuovo (stesso nome; se ci sono più versioni, stessi CFU)
migrazione = {}
nuovi_per_nome = {}
for corso_id, e in tutti_nuovi:
    chiave = norm(nome_bello(e["nome"], e["cfu"]))
    if chiave not in nuovi_per_nome:
        nuovi_per_nome[chiave] = []
    if e["id"] not in [x["id"] for x in nuovi_per_nome[chiave]]:
        nuovi_per_nome[chiave].append(e)
ids_nuovi = set([e["id"] for _, e in tutti_nuovi])
senza = []
for v in vecchi:
    if v["id"] in ids_nuovi:
        continue
    candidati = nuovi_per_nome.get(norm(v["nome"]), [])
    scelto = None
    for cand in candidati:
        if cand["cfu"] == v["cfu"]:
            scelto = cand
    if scelto is None and len(candidati) == 1:
        scelto = candidati[0]
    if scelto:
        migrazione[v["id"]] = scelto["id"]
    elif v["id"] not in [s[0] for s in senza]:
        senza.append((v["id"], v["nome"], v["cfu"], v["corso"]))

print("codici da spostare:", len(migrazione))
print("esami vecchi che non ci sono più:", senza)

# il blocco di Ca' Foscari resta com'è
inizio_cf = vecchio.index("  // Università Ca' Foscari Venezia")
fine_cf = vecchio.rindex("];")
blocco_cf = vecchio[inizio_cf:fine_cf].rstrip()
testa = ("// Corsi di laurea magistrale della Sapienza (e uno di Ca' Foscari, in fondo), immatricolati 2026/2027.\n"
         "// Sapienza: esami, CFU, anno, semestre e gruppi dal «Percorso formativo» ufficiale del 2026/27\n"
         "// (corsidilaurea.uniroma1.it/it/course/CODICE/study-plan), letto il 10 dicembre 2026.\n"
         "// tipo: \"obbligatorio\" oppure la lettera del gruppo; sem: 1, 2 oppure \"annuale\";\n"
         "// i gruppi dicono quanti CFU bisogna scegliere tra i loro esami.\n\n"
         "var CORSI = [\n")
testo = testa + ",\n".join(blocchi) + ",\n" + blocco_cf + "\n];\n\n"
testo = testo + ("// I codici degli esami cambiati con il piano 2026/27: i dati salvati con i codici vecchi\n"
                 "// (scelte, voti, note, consigli, date, orari) vengono spostati su quelli nuovi.\n"
                 "var MIGRAZIONE_ESAMI = " + json.dumps(migrazione, indent=1) + ";\n")
open(percorso_corsi, "w", encoding="utf-8", newline="\n").write(testo)
json.dump({"migrazione": migrazione, "nuovi": [{"corso": c, **e} for c, e in tutti_nuovi]}, open("nuovi.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scritto", percorso_corsi)
