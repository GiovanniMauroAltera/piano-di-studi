# Come si rifà la guida agli esami (guida.js)

1. `python scarica_sapienza.py` e `python scarica_cafoscari.py` scaricano le schede ufficiali in `grezzo/` (cartella non salvata nel repo).
2. `python prepara.py ../../corsi.js` abbina le schede agli esami dell'app e prepara gli estratti da leggere.
3. I riassunti (`riassunti_*.json`: in breve, in pratica, com'è l'esame, modalità) sono scritti a mano leggendo gli estratti.
4. `python costruisci.py ../../corsi.js ../../guida.js` mette tutto insieme. Se cambia guida.js, alzare il numero in `guida.js?v=` dentro index.html.

## Difficoltà (difficolta.js)
`python difficolta.py` (da questa cartella) calcola i punteggi da guida.js, `valutazioni.json` (voti di contenuto e grandezza) e `motivi.json` (il perché dei voti), scrive `../../difficolta.js` e la pagina `classifica_difficolta.html`.
Pesi: tipologia 25%, contenuto 35%, CFU/difficoltà 15%, CFU/grandezza 15%, CFU 10%. Soglie scelte dall'utente: facile < 5,03 ≤ media < 6,15 ≤ difficile.
Se cambia difficolta.js, alzare il numero in `difficolta.js?v=` dentro index.html.
