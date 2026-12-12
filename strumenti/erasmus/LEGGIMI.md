# Come si rifanno le destinazioni Erasmus (erasmus.js)

Il PDF ufficiale (Facoltà I3S, anno 2027/2028, 281 destinazioni in 44 pagine) è una tabella con le righe: lo script trova le linee
nelle immagini delle pagine e mette ogni parola nella sua cella.

1. Preparare una cartella di lavoro con le parole e le immagini del PDF (serve il pdftotext di Poppler, quello di MiKTeX va bene):
   `pdftotext -bbox -enc UTF-8 destinazioni.pdf lavoro/parole.html` e `pdftoppm -r 144 -gray destinazioni.pdf lavoro/g`
2. `python leggi_destinazioni.py lavoro ../../erasmus.js` (servono numpy e Pillow).
3. Alzare il numero in `erasmus.js?v=` dentro index.html.

Cosa controlla e corregge lo script:
- i corsi consigliati sono scritti in tanti modi (per esempio «Informatica (LM)» e «Computer Science – Informatica (LM)»): ogni scrittura porta
  a un solo corso (`SCRITTURE_L` e `SCRITTURE_LM`). Se ne trova una nuova si ferma con un errore: va aggiunta lì.
- nomi di corsi vecchi: «Ingegneria delle comunicazioni» = telecomunicazioni, «Ingegneria informatica – Computer Science and Engineering» = Engineering in Computer Science and AI.
- gli indirizzi web spezzati su più righe vengono riuniti.
- Istanbul 06 (Mimar Sinan) nel PDF non ha i requisiti linguistici (c'è scritto «1, 2, 3» per errore).

Gli id delle destinazioni (codice + numero d'ordine, es. `E-MADRID05-2`) finiscono nelle scelte salvate dagli utenti (`dati.erasmus`):
con il PDF di un altro anno possono indicare un accordo diverso, quindi servirà svuotare le scelte vecchie.

La città non è nel PDF: sta in `citta.json`, aggiunta a mano (università, codice, campus citato nel PDF, siti ufficiali per i casi dubbi).
Se l'accordo non dice la sede e l'università ne ha più di una, la voce ha `true` e la scheda invita a chiedere.
