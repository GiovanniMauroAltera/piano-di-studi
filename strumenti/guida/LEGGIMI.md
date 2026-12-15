# Come si rifà la guida agli esami (guida.js)

1. `python scarica_sapienza.py` e `python scarica_cafoscari.py` scaricano le schede ufficiali in `grezzo/` (cartella non salvata nel repo).
2. `python prepara.py ../../corsi.js` abbina le schede agli esami dell'app e prepara gli estratti da leggere.
3. I riassunti (`riassunti_*.json`: in breve, in pratica, com'è l'esame, modalità) sono scritti a mano leggendo gli estratti.
4. `python costruisci.py ../../corsi.js ../../guida.js` mette tutto insieme. Se cambia guida.js, alzare il numero in `guida.js?v=` dentro index.html.

## Difficoltà (difficolta.js)
`python difficolta.py` (da questa cartella) calcola i punteggi da guida.js, `valutazioni.json` (voti di contenuto e grandezza) e `motivi.json` (il perché dei voti), scrive `../../difficolta.js` e la pagina `classifica_difficolta.html`.
Pesi: tipologia 20%, contenuto 35%, CFU/difficoltà 20%, CFU/grandezza 15%, CFU 10%. Soglie scelte dall'utente: facile < 4,95 ≤ media < 5,97 ≤ difficile.
Se cambia difficolta.js, alzare il numero in `difficolta.js?v=` dentro index.html.

## Piani di studio (corsi.js) – aggiornati il 10/12/2026
I corsi della Sapienza vengono dal «Percorso formativo» ufficiale (corsidilaurea.uniroma1.it/it/course/CODICE/study-plan),
NON dalla pagina «Insegnamenti» (che mostra gli esami erogati nell'anno, cioè per il 2° anno il piano della coorte precedente).
1. Scaricare le pagine: `curl -s "https://corsidilaurea.uniroma1.it/it/course/33519/study-plan" -o piano_33519.html` (anche 33518 e 33517).
2. `python leggi_piani.py` → piani.json; `python rifai_corsi.py ../../corsi.js` riscrive i corsi Sapienza e `MIGRAZIONE_ESAMI` (codice vecchio → nuovo).
3. `python rimappa_guida.py` porta guida.js, valutazioni.json e motivi.json sui codici nuovi (con esami_extra.json), poi `python difficolta.py`.
4. Alzare i numeri `?v=` di corsi.js, guida.js e difficolta.js in index.html.

## Anni di immatricolazione (aggiunti il 15/12/2026)
Ogni corso c'è per più anni di immatricolazione: magistrali 2024/25, 2025/26, 2026/27; Scienze farmaceutiche applicate dal 2023/24;
Paesi arabi (Ca' Foscari) dal 2025/26, perché il corso è nato quell'anno. In corsi.js ogni corso ha `coorte` e `famiglia`
(lo stesso corso in anni diversi). I corsi 2026/27 delle magistrali restano quelli di rifai_corsi.py.
1. Scaricare le pagine dei piani in una cartella con nome ANNO_CODICE.html, per esempio
   `curl -sL "https://corsidilaurea.uniroma1.it/it/archive/2024/32344/study-plan" -o pagine/2024_32344.html`
   Codici: Data Science 32344 (2024), 33519 (2025 e 2026); Scienze statistiche 29940 / 33518; SMA 29939 / 33517;
   Scienze farmaceutiche applicate 28678 (2023 e 2024), 33458 (2025 e 2026). Il menu «Seleziona l'anno di riferimento» della pagina li elenca.
2. `python leggi_coorti.py pagine` → coorti.json. Controlla che ogni curriculum faccia 120 (o 180) CFU.
   Nelle pagine 2024/25 la frase «deve acquisire N CFU» dei gruppi a volte è sbagliata: vale il numero nel titolo
   («Gruppo opzionale F per 9 CFU», «Optional group B for 18 CFU/ECTS»). Data Science 2024/25, gruppo C: la pagina dice 18,
   il regolamento dice 6 (correzione in rifai_coorti.py).
3. `python rifai_coorti.py ../../corsi.js coorti.json` riscrive il blocco degli anni precedenti e la tabella EQUIVALENTI
   (codici diversi dello stesso esame: stesso nome e stessi CFU). Con EQUIVALENTI l'app sposta voti, note e scelte quando
   si cambia anno, e trova la scheda della guida e la difficoltà anche con i codici vecchi.
4. Alzare il numero in `corsi.js?v=` dentro index.html.

### Management delle imprese (LM-77, aggiunto il 15/12/2026)
Codici: 31834 (2024/25), 33447 (2025/26 e 2026/27); pagine `2024_31834.html`, `2025_33447.html`, `2026_33447.html`.
Quattro curricula (famiglie mi-mbs, mi-mkt, mi-ms, mi-dgi). I gruppi non hanno lettere: rifai_coorti.py li chiama A, B, C… nell'ordine
della pagina e scrive il nome solo quando dice la materia (Diritto, Economia…). Nelle pagine 2024/25 alcuni gruppi hanno i CFU
sbagliati: CORREZIONI_MANAGEMENT li rimette come dice il regolamento (3 CFU di laboratori, 45 CFU aziendali nel curriculum in inglese,
24 CFU caratterizzanti al 2° anno). Le regole del voto di laurea sono quelle della Facoltà di Economia
(https://economia.web.uniroma1.it/it/esami-di-laurea), uguali per tutti gli anni. Niente guida e niente Erasmus finché non c'è il PDF del corso.
