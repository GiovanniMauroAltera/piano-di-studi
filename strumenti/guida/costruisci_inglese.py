"""Costruisce guida-en.js: testo italiano della guida (e dei motivi di difficoltà) -> traduzione inglese.
Le traduzioni sono in traduzioni_en.json con chiave "id|campo" (i=inBreve, p=pratica, e=esameTesto, n=nota,
c=motivo del contenuto, g=motivo della grandezza). Uso: python costruisci_inglese.py (da questa cartella)."""
import json

testo_guida = open("../../guida.js", encoding="utf-8").read()
guida = json.loads(testo_guida[testo_guida.index("{"):testo_guida.rindex("}") + 1])
motivi = json.load(open("motivi.json", encoding="utf-8"))
traduzioni = json.load(open("traduzioni_en.json", encoding="utf-8"))
CAMPI = {"i": "inBreve", "p": "pratica", "e": "esameTesto", "n": "nota"}

# per ogni testo italiano, la chiave della sua traduzione (i testi uguali usano la stessa)
testi = {}
mancano = []
for id_esame in guida:
    voce = guida[id_esame]
    for lettera in CAMPI:
        italiano = voce.get(CAMPI[lettera])
        if italiano and italiano not in testi:
            chiave = id_esame + "|" + lettera
            if chiave in traduzioni:
                testi[italiano] = traduzioni[chiave]
            else:
                mancano.append(chiave)
for id_esame in motivi:
    if id_esame.startswith("_"):
        continue
    for lettera in ["c", "g"]:
        italiano = motivi[id_esame].get(lettera)
        if italiano and italiano not in testi:
            chiave = id_esame + "|" + lettera
            if chiave in traduzioni:
                testi[italiano] = traduzioni[chiave]
            else:
                mancano.append(chiave)

giro = {
    "Ciao, sono la civetta! Ti mostro l'app in 10 passi. Qui c'è il tuo **piano di studi**: gli esami divisi per anno e semestre e le regole dei gruppi da rispettare.":
        "Hi, I'm the owl! I'll show you the app in 10 steps. Here is your **study plan**: the exams divided by year and semester and the group rules you have to follow.",
    "Da qui scegli gli **esami a scelta**: quelli dei gruppi e i CFU liberi. In «Regole del piano» vedi quanti CFU ti mancano.":
        "From here you choose your **elective exams**: the group ones and the free credits. In «Plan rules» you see how many credits you are missing.",
    "Non sai cosa scegliere? Nella **Guida agli esami** trovi di cosa parla ogni esame, com'è l'esame e quanto è difficile, con i filtri per semestre, lingua e modalità.":
        "Not sure what to choose? In the **Exam guide** you find what each exam is about, what the exam is like and how hard it is, with filters for semester, language and format.",
    "Se hai dubbi chiedi all'**assistente**: risponde usando solo le informazioni della guida. Serve l'account (gratis), fino a 25 domande al giorno.":
        "If you have doubts ask the **assistant**: it answers using only the information in the guide. You need an account (free), up to 25 questions a day.",
    "Tocca un esame per aprirlo: puoi scrivere **note**, segnare il **voto** quando lo passi e mettere la **★** se te l'ha consigliato un amico.":
        "Tap an exam to open it: you can write **notes**, record the **grade** when you pass it and add the **★** if a friend recommended it.",
    "Nel **Calendario** segni esami, esoneri, progetti e anche le cose della vita (treno, cena, visita…). Con la **⭐** un impegno lontano compare in Home.":
        "In the **Calendar** you note exams, partial exams, projects and everyday things too (train, dinner, doctor…). With the **⭐** a far-away event shows up on Home.",
    "Nell'**Orario** metti le lezioni della settimana: tocca una casella vuota per aggiungerne una. Ogni semestre ha il suo orario.":
        "In the **Timetable** you put your weekly classes: tap an empty cell to add one. Each semester has its own timetable.",
    "La **Home** è il tuo riassunto: CFU fatti, media, prossimo esame, impegni in arrivo e lezioni di oggi.":
        "**Home** is your summary: credits earned, average, next exam, upcoming events and today's classes.",
    "Nelle **Statistiche** ci sono la media e i grafici dei voti, il **voto di laurea** con i bonus del tuo corso e le simulazioni: «che media mi serve?» e «accetto o rifiuto un voto?».":
        "In **Statistics** you find your average and grade charts, the **graduation grade** with your degree's bonuses and the simulations: «what average do I need?» and «should I accept or reject a grade?».",
    "Ultima cosa: dal **☰ Menu** crei l'account per avere il piano su telefono e PC, scarichi il **piano di studi in PDF** e salvi una copia. Questo tutorial lo ritrovi lì. Buono studio! 🎓":
        "One last thing: from the **☰ Menu** you create your account to have the plan on phone and computer, download the **study plan as PDF** and save a backup. You'll find this tutorial there too. Happy studying! 🎓",
    "Ciao, sono la civetta! È la prima volta che usi l'app: vuoi che ti faccia fare un **giro veloce**? Ci vogliono 2 minuti.":
        "Hi, I'm the owl! It's your first time using the app: would you like a **quick tour**? It takes 2 minutes."
}

uscita = ("// Traduzione inglese dei contenuti della guida (riassunti e motivi della difficoltà) e del tutorial.\n"
          "// Generato da strumenti/guida/costruisci_inglese.py: non modificare a mano.\n"
          "var TESTI_GUIDA_EN = " + json.dumps(testi, ensure_ascii=False, indent=0) + ";\n"
          "var GIRO_EN = " + json.dumps(giro, ensure_ascii=False, indent=0) + ";\n")
open("../../guida-en.js", "w", encoding="utf-8", newline="\n").write(uscita)
print("testi tradotti:", len(testi), "· mancano:", mancano)
