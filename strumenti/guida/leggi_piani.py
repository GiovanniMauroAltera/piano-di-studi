"""Legge i piani di studio ufficiali (pagine study-plan del catalogo Sapienza) e li salva in piani.json."""
import html
import json
import re


def pulito(testo):
    testo = re.sub(r"<[^>]+>", " ", testo)
    return " ".join(html.unescape(testo).split())


def righe_attivita(pezzo):
    righe = []
    for tr in re.findall(r"<tr[^>]*class=\"activity[^\"]*\"[^>]*>(.*?)</tr>", pezzo, re.S):
        nome = re.search(r'class="activity-name">(.*?)</span>', tr, re.S)
        codice = re.search(r'class="activity-code">(.*?)</span>', tr, re.S)
        celle = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if not nome or len(celle) < 4:
            continue
        lingua = re.search(r"\[(ITA|ENG|FRA)\]", tr)
        riga = {
            "codice": pulito(codice.group(1)) if codice else "",
            "nome": pulito(nome.group(1)),
            "anno": int(re.sub(r"\D", "", pulito(celle[1])) or 0),
            "sem": int(re.sub(r"\D", "", pulito(celle[2])) or 0),
            "cfu": int(re.sub(r"\D", "", pulito(celle[3])) or 0),
            "lingua": lingua.group(1) if lingua else "",
        }
        attivita = re.search(r'data-activity-id="([^"]+)"', tr)
        righe.append(riga)
    return righe


def gruppi_di(pezzo):
    return sorted(set(re.findall(r'data-target="#(modal-[^"]+)"', pezzo)))


def leggi_modale(pagina, id_modale):
    inizio = pagina.find('<div class="modal fade" id="' + id_modale + '"')
    if inizio < 0:
        return None
    fine = len(pagina)
    for segno in ['class="modal fade', '</fieldset>', '</tbody>']:
        posto = pagina.find(segno, inizio + 10)
        if 0 <= posto < fine:
            fine = posto
    pezzo = pagina[inizio:fine]
    titolo = re.search(r"([^<>]*deve acquisire\s*(\d+)\s*CFU[^<]*)", pezzo)
    nome = re.search(r'class="modal-title"[^>]*>(.*?)</', pezzo, re.S)
    return {"titolo": pulito(titolo.group(1)) if titolo else (pulito(nome.group(1)) if nome else ""),
            "cfu": int(titolo.group(2)) if titolo else 0,
            "esami": righe_attivita(pezzo)}


risultato = {}
for corso in ["33519", "33518", "33517"]:
    pagina = open("piano_" + corso + ".html", encoding="utf-8").read()
    # tolgo i modali dalle sezioni dei curricula per non contare due volte le righe
    curricula = []
    pezzi = re.split(r'<fieldset\s+class="collapsible curriculum', pagina)
    for pezzo in pezzi[1:]:
        nome = re.search(r'class="panel-title[^"]*"[^>]*>(.*?)</a>', pezzo, re.S)
        curricula.append((nome.group(1) if nome else "?", pezzo.split("</fieldset>")[0] if "</fieldset>" in pezzo else pezzo))
    if not curricula:
        inizio = pagina.find('<main')
        curricula = [("Data Science", pagina[inizio:])]
    risultato[corso] = {}
    for nome, pezzo in curricula:
        senza_modali = pezzo.split('<div class="modal fade')[0]
        esami = righe_attivita(senza_modali)
        gruppi = []
        for id_modale in gruppi_di(pezzo):
            modale = leggi_modale(pagina, id_modale)
            if modale:
                gruppi.append(modale)
        risultato[corso][pulito(nome)] = {"esami": esami, "gruppi": gruppi}

json.dump(risultato, open("piani.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for corso in risultato:
    for nome in risultato[corso]:
        c = risultato[corso][nome]
        print(corso, nome[:30], "| esami:", len(c["esami"]), "| gruppi:", [(g["titolo"][:60], g["cfu"], len(g["esami"])) for g in c["gruppi"]])
