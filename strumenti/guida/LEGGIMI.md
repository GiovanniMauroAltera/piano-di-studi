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
