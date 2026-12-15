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

## Costo della vita, borsa, clima e link (erasmus-luoghi.js)
Da questa cartella: `python prezzi_paesi.py`, `python geo_citta.py`, `python clima_citta.py`, poi `python luoghi.py ../../erasmus.js ../../erasmus-economia.js ../../erasmus-luoghi.js`
(geo_citta.py e clima_citta.py cercano solo le città nuove; `clima_citta.py --rifai` le rifà tutte)
e alzare il numero in `erasmus-luoghi.js?v=` dentro index.html.

- **Prezzi**: Eurostat, livelli dei prezzi 2025 (media del Paese, Italia = 0%). Esce un anno nuovo ogni estate.
- **Borsa e contributo viaggio**: copiati a mano in `luoghi.py` dalla pagina della Sapienza (2026/2027). Da aggiornare quando esce il bando 2027/2028.
- **Clima**: Open-Meteo con dati Copernicus ERA5 (CC BY 4.0: la fonte va citata, lo fa la scheda).
- **Link a erappmus.com**: `erappmus.json`, solo gli indirizzi. Le loro stime di spesa NON sono copiate: il sito permette di citarlo con il link,
  ma nel robots.txt si riserva la raccolta automatica dei contenuti e blocca gli accessi automatici alle schede città.

## Facoltà di Economia (erasmus-economia.js, aggiunto il 15/12/2026)
Le destinazioni per Management delle imprese vengono dal PDF delle sedi della Facoltà di Economia (2027/2028, 184 accordi in 31 pagine).
È un PDF diverso da quello di I3S: niente «CdS consigliati» e niente dipartimento (nell'app quei filtri si nascondono), e due tabelle
con colonne larghe in modo diverso, anche nella stessa pagina. Le righe lunghe continuano nella pagina dopo: una riga senza «Cod.Sca» va unita a quella prima.
1. `pdftotext -bbox -enc UTF-8 economia.pdf lavoro/parole.html` e `pdftoppm -r 144 -gray economia.pdf lavoro/g`
2. `python leggi_economia.py lavoro ../../erasmus-economia.js`
3. Le città delle università che non sono in citta.json stanno in `citta_economia.json` (vale prima di citta.json: per esempio
   la TU München per Economia è a Monaco e non a Garching).
4. Rifare erasmus-luoghi.js come sopra e alzare i numeri `?v=` in index.html.
Gli id sono «ECO-» + il codice Cod.Sca del PDF. Il PDF non è nel repository.
