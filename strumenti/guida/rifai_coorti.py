"""Aggiunge in corsi.js i piani di studio degli anni di immatricolazione precedenti (da coorti.json, vedi leggi_coorti.py)
e la tabella EQUIVALENTI: codici diversi dello stesso esame in anni diversi (stesso nome e stessi CFU), che servono
per non perdere voti, note e scelte quando si cambia anno.

Uso: python rifai_coorti.py ../../corsi.js coorti.json
Lo si può rifare quando si vuole: il blocco generato viene sostituito.
I corsi 2026/27 delle magistrali e Scienze farmaceutiche applicate 2023/24 restano come sono.
"""
import json
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
percorso_corsi = sys.argv[1]
coorti = json.load(open(sys.argv[2], encoding="utf-8"))
INIZIO = "  // ---------- anni di immatricolazione precedenti (generato da strumenti/guida/rifai_coorti.py) ----------"
FINE = "  // ---------- fine del blocco generato ----------"

testo = open(percorso_corsi, encoding="utf-8").read()
if INIZIO in testo:
    a = testo.index(INIZIO)
    b = testo.index(FINE) + len(FINE)
    testo = testo[:a].rstrip().rstrip(",") + testo[b:]
if "var EQUIVALENTI" in testo:
    testo = testo[:testo.index("// Esami uguali con codici diversi")].rstrip() + "\n"
open(percorso_corsi, "w", encoding="utf-8", newline="\n").write(testo)
esistenti = json.loads(subprocess.run(["node", "-e", "eval(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify({c:CORSI,m:MIGRAZIONE_ESAMI}))", percorso_corsi],
                                      capture_output=True, text=True, encoding="utf-8").stdout)
MIGRAZIONE = esistenti["m"]
esistenti = esistenti["c"]

SAPIENZA = "https://corsidilaurea.uniroma1.it/it/archive/"
MAGISTRALI = {
    "ds": ("Data Science", "Data Science", "ENG", "Curriculum unico"),
    "ss-bio": ("Biostatistica", "Scienze statistiche", "ITA", "Biostatistica"),
    "ss-da": ("Data analytics", "Scienze statistiche", "ITA", "Data analytics"),
    "ss-ds": ("Demografico sociale", "Scienze statistiche", "ITA", "Demografico sociale"),
    "sma-da": ("Data analyst", "Statistical Methods and Applications", "ENG", "Data analyst"),
    "sma-qe": ("Quantitative economics", "Statistical Methods and Applications", "ENG", "Quantitative economics"),
    "sma-os": ("Official Statistics", "Statistical Methods and Applications", "ENG", "Official Statistics"),
}
PAGINE_MAGISTRALI = {
    "2024": {"ds": "2024_32344", "ss": "2024_29940", "sma": "2024_29939"},
    "2025": {"ds": "2025_33519", "ss": "2025_33518", "sma": "2025_33517"},
}
TRIENNALE = {
    "sfa-erb": ("Scienze erboristiche", "SCIENZE ERBORISTICHE"),
    "sfa-isf": ("Informazione scientifica sul farmaco", "INFORMAZIONE SCIENTIFICA SUL FARMACO"),
    "sfa-cq": ("Controllo della qualità dei prodotti della salute", "CONTROLLO DELLA QUALITA"),
}
PAGINE_TRIENNALE = {"2024": "2024_28678", "2025": "2025_33458", "2026": "2026_33458"}
# errore della pagina del catalogo: il regolamento di Data Science 2024/25 dice 6 CFU nell'area giuridico-economica (gruppo C)
CORREZIONI_GRUPPI = {("ds", "2024", "C"): 6}

# Management delle imprese (LM-77, Facoltà di Economia): 4 curricula, anche il 2026/27 (codice 33447; nel 2024/25 era 31834).
# I gruppi non hanno lettere: si danno in ordine (A, B, C...) e il testo dice di che gruppo si tratta.
MANAGEMENT = {
    "mi-mbs": ("Management", "ENG"),
    "mi-mkt": ("Marketing", "ITA"),
    "mi-ms": ("Management e sostenibilit", "ITA"),
    "mi-dgi": ("Direzione e gestione", "ITA"),
}
# i nomi dei gruppi che dicono di che materie si tratta (gli altri sono sigle come «M3 - MS3 - DGI3» e si lasciano fuori)
NOMI_GRUPPI_MANAGEMENT = {"DIRITTO": "Diritto", "ECONOMIA": "Economia", "ECONOMICS": "Economics", "STATISTICS": "Statistics", "MANAGEMENT": "Management",
                          "MANAGEMENT I": "Management", "BUSINESS STRATEGY": "Business strategy", "INFO": "Informatica", "MARKETING 1": "Marketing",
                          "MARKETING II": "Marketing", "SOSTENIBILITA'": "Sostenibilità", "SOSTENIBILTA'": "Sostenibilità",
                          "MANAGEMENT E SOSTENIBILITA'": "Management e sostenibilità", "GESTIONE D'IMPRESA": "Gestione d'impresa"}
PAGINE_MANAGEMENT = {"2024": "2024_31834", "2025": "2025_33447", "2026": "2026_33447"}
# pagine 2024/25 con i CFU dei gruppi sbagliati: il regolamento dice 3 CFU di ulteriori attività formative (i laboratori da 3),
# 45 CFU aziendali nel curriculum in inglese (36 + 9 di «BM 4») e 24 CFU caratterizzanti al 2° anno (Marketing: 18 obbligatori + 6 di «M3»)
CORREZIONI_MANAGEMENT = {("2024", "MANAGEMENT 3"): 3, ("2024", "BM 4"): 9, ("2024", "M3"): 6, ("2024", "Altre conoscenze utili per l'inserimento nel mondo del lavoro - Mark"): 3,
                         ("2024", "Sostenibilità 2"): 3, ("2024", "Gestione 1"): 3}


def norm(testo):
    testo = testo.lower().replace("'", "").replace("’", "")
    for a, b in [("à", "a"), ("è", "e"), ("é", "e"), ("ì", "i"), ("ò", "o"), ("ù", "u")]:
        testo = testo.replace(a, b)
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", testo).split())


# i nomi già scritti bene nell'app: per codice, e per nome
nomi_per_codice = {}
nomi_per_nome = {}
for c in esistenti:
    for e in c["esami"]:
        nomi_per_codice[e["id"]] = e["nome"]
        nomi_per_nome.setdefault(norm(e["nome"]), e["nome"])


def nome_bello(e):
    if e["id"] in nomi_per_codice:
        return nomi_per_codice[e["id"]]
    if norm(e["nome"]) in nomi_per_nome:
        return nomi_per_nome[norm(e["nome"])]
    testo = e["nome"].strip()
    if testo.isupper():
        parole = testo.lower().split(" ")
        for i in range(len(parole)):
            if parole[i] in ["i", "ii", "iii"]:
                parole[i] = parole[i].upper()
        testo = " ".join(parole)
        testo = testo[:1].upper() + testo[1:]
    elif testo[:1].islower():
        testo = testo[:1].upper() + testo[1:]
    # il catalogo scrive «qualita'»: si mette l'accento
    for vocale, accentata in [("a", "à"), ("e", "è"), ("i", "ì"), ("o", "ò"), ("u", "ù")]:
        testo = re.sub(vocale + r"'(?=\s|$|\))", accentata, testo)
    return testo


def testo_gruppo(cfu, esami, lettera):
    if lettera == "F":
        return str(cfu) + " CFU a scelta tra laboratori e altre attività"
    tagli = set(e["cfu"] for e in esami)
    if len(tagli) == 1 and cfu % list(tagli)[0] == 0:
        quanti = cfu // list(tagli)[0]
        if quanti == 1:
            return "Scegline 1 (" + str(cfu) + " CFU)"
        return "Scegline " + str(quanti) + " (" + str(cfu) + " CFU)"
    return str(cfu) + " CFU a scelta"


def riga_esame(e, tipo, lingua_corso):
    pezzi = ['id: "' + e["id"] + '"', "nome: " + json.dumps(nome_bello(e), ensure_ascii=False), "cfu: " + str(e["cfu"]), "anno: " + str(e["anno"])]
    pezzi.append('sem: "annuale"' if e["sem"] == "annuale" else "sem: " + str(e["sem"]))
    pezzi.append('tipo: "' + tipo + '"')
    if e.get("lingua") == "ENG" and lingua_corso == "ITA":
        pezzi.append('lingua: "in inglese"')
    if e.get("lingua") == "ITA" and lingua_corso == "ENG":
        pezzi.append('lingua: "in italiano"')
    if e["id"].startswith("AAF"):
        pezzi.append("senzaVoto: true")
    return "      { " + ", ".join(pezzi) + " }"


def curriculum(pagina, inizio):
    for nome in coorti[pagina]["curricula"]:
        if norm(nome).startswith(norm(inizio)):
            return coorti[pagina]["curricula"][nome]
    raise SystemExit("manca il curriculum " + inizio + " in " + pagina)


tutti_esami = []          # (codice, nome normalizzato, cfu) di ogni corso, per le equivalenze


def blocco(id_corso, famiglia, nome, laurea, codice, coorte, fonte, cur, lingua_corso, extra, correzioni):
    righe = []
    totale = 0
    for e in cur["esami"]:
        righe.append(riga_esame(e, "obbligatorio", lingua_corso))
        totale = totale + e["cfu"]
    gruppi = []
    lettere = 0
    for g in sorted(cur["gruppi"], key=lambda x: x["lettera"]):
        lettera = g["lettera"] or "ABCDEFGHIJ"[lettere]
        lettere = lettere + 1
        nome_gruppo = g["titolo"].split(":")[0].strip()
        cfu = correzioni.get(lettera, correzioni.get(nome_gruppo, g["cfu"]))
        testo = testo_gruppo(cfu, g["esami"], lettera)
        if famiglia.startswith("sfa"):
            testo = str(cfu) + " CFU tra gli insegnamenti opzionali"
        if famiglia.startswith("mi-"):
            testo = testo_gruppo(cfu, g["esami"], "")
            tutti_aaf = True
            for e in g["esami"]:
                if not e["id"].startswith("AAF"):
                    tutti_aaf = False
            if tutti_aaf:
                testo = str(cfu) + " CFU a scelta tra laboratori e altre attività"
            elif nome_gruppo.upper() in NOMI_GRUPPI_MANAGEMENT:
                parola = NOMI_GRUPPI_MANAGEMENT[nome_gruppo.upper()]
                testo = parola + ": " + testo[:1].lower() + testo[1:]
        gruppi.append('      { tipo: "' + lettera + '", cfu: ' + str(cfu) + ", testo: " + json.dumps(testo, ensure_ascii=False) + " }")
        for e in g["esami"]:
            righe.append(riga_esame(e, lettera, lingua_corso))
        totale = totale + cfu
    totale = totale + cur["liberi"]
    for e in cur["esami"]:
        tutti_esami.append(e)
    for g in cur["gruppi"]:
        for e in g["esami"]:
            tutti_esami.append(e)
    testo = ["  {", '    id: "' + id_corso + '",', '    famiglia: "' + famiglia + '",', "    nome: " + json.dumps(nome, ensure_ascii=False) + ",",
             "    laurea: " + json.dumps(laurea, ensure_ascii=False) + ",", '    codice: "' + codice + '",', '    coorte: "' + coorte + '",']
    testo = testo + extra
    testo = testo + ['    fonte: "' + fonte + '",', "    cfuLiberi: " + str(cur["liberi"]) + ",", "    gruppi: [\n" + ",\n".join(gruppi) + "\n    ],",
                     "    esami: [\n" + ",\n".join(righe) + "\n    ]", "  }"]
    print(id_corso, "CFU totali", totale)
    return "\n".join(testo), totale


blocchi = []
for anno in ["2024", "2025"]:
    coorte = anno + "/" + str(int(anno) + 1)
    for famiglia in MAGISTRALI:
        nome, laurea, lingua, inizio = MAGISTRALI[famiglia]
        pagina = PAGINE_MAGISTRALI[anno][famiglia.split("-")[0]]
        codice = pagina.split("_")[1]
        correzioni = {}
        for (f, a, l) in CORREZIONI_GRUPPI:
            if f == famiglia and a == anno:
                correzioni[l] = CORREZIONI_GRUPPI[(f, a, l)]
        testo, totale = blocco(famiglia + "-" + anno, famiglia, nome, laurea, codice, coorte, SAPIENZA + anno + "/" + codice + "/study-plan",
                               curriculum(pagina, inizio), lingua, [], correzioni)
        if totale != 120:
            raise SystemExit("i CFU non tornano")
        blocchi.append(testo)
for anno in ["2024", "2025", "2026"]:
    coorte = anno + "/" + str(int(anno) + 1)
    pagina = PAGINE_MANAGEMENT[anno]
    codice = pagina.split("_")[1]
    for famiglia in MANAGEMENT:
        inizio, lingua = MANAGEMENT[famiglia]
        cur = curriculum(pagina, inizio)
        nome = ""
        for n in coorti[pagina]["curricula"]:
            if nome == "" and norm(n).startswith(norm(inizio)):
                nome = n.split("(")[0].strip()
        correzioni = {}
        for (a, g) in CORREZIONI_MANAGEMENT:
            if a == anno:
                correzioni[g] = CORREZIONI_MANAGEMENT[(a, g)]
        testo, totale = blocco(famiglia + "-" + anno, famiglia, nome, "Management delle imprese", codice, coorte, SAPIENZA + anno + "/" + codice + "/study-plan",
                               cur, lingua, ["    senzaErasmus: true,", "    senzaGuida: true,"], correzioni)
        if totale != 120:
            raise SystemExit("i CFU non tornano")
        blocchi.append(testo)
EXTRA_TRIENNALE = ['    tipoLaurea: "triennale",', "    anni: 3,", "    cfuTotali: 180,", "    mediaAritmetica: true,", "    senzaErasmus: true,", "    senzaGuida: true,"]
for anno in ["2024", "2025", "2026"]:
    coorte = anno + "/" + str(int(anno) + 1)
    pagina = PAGINE_TRIENNALE[anno]
    codice = pagina.split("_")[1]
    for famiglia in TRIENNALE:
        nome, inizio = TRIENNALE[famiglia]
        try:
            cur = curriculum(pagina, inizio)
        except SystemExit:
            continue
        testo, totale = blocco(famiglia + "-" + anno, famiglia, nome, "Scienze farmaceutiche applicate", codice, coorte, SAPIENZA + anno + "/" + codice + "/study-plan",
                               cur, "ITA", EXTRA_TRIENNALE, {})
        if totale != 180:
            raise SystemExit("i CFU non tornano")
        blocchi.append(testo)

# Ca' Foscari: il corso esiste dal 2025/26; nel 2025/26 cambiano solo gli esami di lingua araba
cf = None
for c in esistenti:
    if c["id"] == "lmr40-arabi":
        cf = c
LINGUA_2025 = {"LM055C": ("LM005C", "Lingua araba 1 – modulo 1"), "LM056C": ("LM006C", "Lingua araba 1 – modulo 2"), "LM057C": ("LM007C", "Lingua araba 2")}
righe = []
for e in cf["esami"]:
    nuovo = dict(e)
    if e["id"] in LINGUA_2025:
        nuovo["id"], nuovo["nome"] = LINGUA_2025[e["id"]]
    pezzi = ['id: "' + nuovo["id"] + '"', "nome: " + json.dumps(nuovo["nome"], ensure_ascii=False), "cfu: " + str(nuovo["cfu"]), "anno: " + str(nuovo["anno"]),
             "sem: " + str(nuovo["sem"]), 'tipo: "' + nuovo["tipo"] + '"']
    if nuovo.get("lingua"):
        pezzi.append('lingua: "' + nuovo["lingua"] + '"')
    if nuovo.get("senzaVoto"):
        pezzi.append("senzaVoto: true")
    righe.append("      { " + ", ".join(pezzi) + " }")
blocchi.append("\n".join(["  {", '    id: "lmr40-arabi-2025",', '    famiglia: "lmr40-arabi",', '    nome: "Paesi arabi",',
                          "    laurea: " + json.dumps(cf["laurea"], ensure_ascii=False) + ",", "    ateneo: \"Ca' Foscari\",", '    codice: "LMR40",', '    coorte: "2025/2026",',
                          '    fonte: "https://www.unive.it/web/it/10426/paesi-arabi-lmr40-2525",', "    cfuLiberi: " + str(cf["cfuLiberi"]) + ",",
                          "    gruppi: " + json.dumps(cf["gruppi"], ensure_ascii=False).replace('"tipo"', "tipo").replace('"cfu"', "cfu").replace('"testo"', "testo") + ",",
                          "    esami: [\n" + ",\n".join(righe) + "\n    ]", "  }"]))

# esami uguali con codici diversi: stesso nome (scritto bene) e stessi CFU, più le coppie della vecchia migrazione
for c in esistenti:
    for e in c["esami"]:
        tutti_esami.append(e)
gruppi_uguali = {}
for e in tutti_esami:
    chiave = norm(nome_bello(e)) + "|" + str(e["cfu"])
    gruppi_uguali.setdefault(chiave, set()).add(e["id"])
unione = {}


def radice(x):
    while unione.get(x, x) != x:
        x = unione[x]
    return x


def unisci(a, b):
    ra = radice(a)
    rb = radice(b)
    if ra != rb:
        unione[ra] = rb


for chiave in gruppi_uguali:
    codici = sorted(gruppi_uguali[chiave])
    for x in codici[1:]:
        unisci(codici[0], x)
cfu_di = {}
for e in tutti_esami:
    cfu_di[e["id"]] = e["cfu"]
for vecchio in MIGRAZIONE:
    # solo se i CFU sono gli stessi: con CFU diversi possono essere due esami diversi dello stesso piano
    if cfu_di.get(vecchio) is None or cfu_di.get(vecchio) == cfu_di.get(MIGRAZIONE[vecchio]):
        unisci(vecchio, MIGRAZIONE[vecchio])
insiemi = {}
tutti_i_codici = set(MIGRAZIONE) | set(MIGRAZIONE.values())
for chiave in gruppi_uguali:
    tutti_i_codici = tutti_i_codici | gruppi_uguali[chiave]
for x in tutti_i_codici:
    insiemi.setdefault(radice(x), set()).add(x)
equivalenti = []
for r in insiemi:
    if len(insiemi[r]) > 1:
        equivalenti.append(sorted(insiemi[r]))
equivalenti.sort()
print("gruppi di codici equivalenti:", len(equivalenti))

testo = open(percorso_corsi, encoding="utf-8").read()
fine = testo.index("];", testo.index("var CORSI = ["))
testo = testo[:fine].rstrip() + ",\n" + INIZIO + "\n" + ",\n".join(blocchi) + ",\n" + FINE + "\n" + testo[fine:]
testo = testo.rstrip() + "\n\n// Esami uguali con codici diversi negli anni (stesso nome e stessi CFU, più le coppie di MIGRAZIONE_ESAMI):\n" \
    "// quando si cambia anno di immatricolazione voti, note e scelte passano al codice del piano scelto.\nvar EQUIVALENTI = [\n"
righe = []
for gruppo in equivalenti:
    righe.append("  " + json.dumps(gruppo))
testo = testo + ",\n".join(righe) + "\n];\n"
open(percorso_corsi, "w", encoding="utf-8", newline="\n").write(testo)
print("scritto", percorso_corsi)
