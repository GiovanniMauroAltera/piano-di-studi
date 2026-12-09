// Corsi di laurea magistrale della Sapienza (e uno di Ca' Foscari, in fondo), coorte 2026/2027.
// Esami, CFU, anno e semestre dal catalogo ufficiale: corsidilaurea.uniroma1.it
// tipo: "obbligatorio" oppure la lettera del gruppo; sem: 1, 2 oppure "annuale";
// i gruppi dicono quanti CFU bisogna scegliere tra i loro esami.

var CORSI = [
  {
    id: "ds",
    nome: "Data Science",
    laurea: "Data Science",
    codice: "33519",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "A", cfu: 6, testo: "Scegline 1 (6 CFU)" },
      { tipo: "B", cfu: 18, testo: "Scegline 3 (18 CFU)" },
      { tipo: "C", cfu: 6, testo: "Scegline 1 (6 CFU)" },
      { tipo: "D", cfu: 12, testo: "Scegline 2 (12 CFU)" }
    ],
    esami: [
      // obbligatori (39 CFU)
      { id: "10628014", nome: "Algorithmic Methods of Data Mining and Laboratory", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10629400", nome: "Fundamentals of Data Science", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631198", nome: "Fundamentals of Statistical Learning", cfu: 12, anno: 1, sem: "annuale", tipo: "obbligatorio" },
      { id: "10629278", nome: "Fundamentals of Networking and Signal Processing", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },

      // gruppo A: uno a scelta (6 CFU)
      { id: "10628766", nome: "Optimization Methods for Data Science", cfu: 6, anno: 1, sem: 1, tipo: "A" },
      { id: "10627257", nome: "Stochastic Processes for Data Science", cfu: 6, anno: 1, sem: 2, tipo: "A" },
      { id: "10629145", nome: "Statistical Machine Learning", cfu: 6, anno: 1, sem: 2, tipo: "A" },

      // gruppo B: tre a scelta (18 CFU)
      { id: "10632153", nome: "Data Management for Data Science", cfu: 6, anno: 1, sem: 2, tipo: "B" },
      { id: "10626985", nome: "Cloud Computing", cfu: 6, anno: 1, sem: 2, tipo: "B" },
      { id: "10629620", nome: "Natural Language Processing and Text Mining", cfu: 6, anno: 1, sem: 2, tipo: "B" },
      { id: "1047214", nome: "Data Privacy and Security", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10621189", nome: "Advanced Machine Learning and Computer Vision", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10621190", nome: "Network Science and Complex Systems", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "1044406", nome: "Big Data Computing", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10610252", nome: "Signal Processing for Machine Learning", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10621435", nome: "Smart Environments and Cyber Physical Spaces", cfu: 6, anno: 2, sem: 2, tipo: "B" },
      { id: "10616533", nome: "Graph Mining and Applications", cfu: 6, anno: 2, sem: 2, tipo: "B" },
      { id: "10616532", nome: "Economics and Computation", cfu: 6, anno: 2, sem: 2, tipo: "B", lingua: "in italiano" },

      // gruppo C: uno a scelta (6 CFU)
      { id: "10626986", nome: "Quantitative Models for Economic Analysis and Management", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10629042", nome: "Data Driven Economics", cfu: 6, anno: 1, sem: 2, tipo: "C" },

      // gruppo D: due a scelta (12 CFU)
      { id: "10593052", nome: "Bioinformatics and Network Medicine", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "1056085", nome: "Big Data for Official Statistics", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10593053", nome: "Digital Epidemiology and Precision Medicine", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10621175", nome: "Neural Networks for Data Science", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10621659", nome: "Economics of Network Industries", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "1047218", nome: "Earth Observation Data Analysis", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "10589730", nome: "Geomatics and Geoinformation", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "1047222", nome: "Efficiency and Productivity Analysis", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "10621177", nome: "European Data Law in a Global Digital Economy", cfu: 6, anno: 2, sem: 2, tipo: "D",
        dubbio: "Nel documento delle regole il gruppo D ha un esame di diritto (Intellectual property, competition and data protection law): nel catalogo 2026 al suo posto c'è questo. Il gruppo è da confermare." },
      { id: "10621176", nome: "Generative Models for Audio", cfu: 6, anno: 2, sem: 2, tipo: "D",
        dubbio: "È nel catalogo 2026 ma non nel documento delle regole: l'ho messo nel gruppo D come Neural Networks for Data Science (stesso settore). Il gruppo è da confermare." },

      // attività finali (obbligatorie)
      { id: "AAF2607", nome: "Additional Skills for Career Development (AAF)", cfu: 3, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "AAF2606", nome: "Final Exam - Tesi", cfu: 24, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  {
    id: "ss-bio",
    nome: "Biostatistica",
    laurea: "Scienze statistiche",
    codice: "33518",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "C", cfu: 15, testo: "15 CFU a scelta" },
      { tipo: "F", cfu: 9, testo: "9 CFU a scelta" }
    ],
    esami: [
      { id: "10626667", nome: "Teoria statistica delle decisioni", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631982", nome: "Supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1966", nome: "Laboratorio di decisioni statistiche", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF1149", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1152", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10626614", nome: "Processi stocastici per le scienze applicate", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10625826", nome: "Teoria dei campioni", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10632061", nome: "Analisi dei dati longitudinali", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10627833", nome: "Modelli demografici", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10629512", nome: "Methods for nutritional epidemiology and genetics", cfu: 6, anno: 1, sem: 2, tipo: "C", lingua: "in inglese" },
      { id: "AAF2687", nome: "Laboratorio di analisi dei dati longitudinali", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "10589782", nome: "Metodi statistici per la genetica", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1044607", nome: "Disegno e analisi delle prove cliniche", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10589539", nome: "Statistica sanitaria", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "1047802", nome: "Spatial statistics and statistical tools for environmental data", cfu: 9, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10589563", nome: "Data driven decision making", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10592835", nome: "Bioinformatica e medicina computazionale", cfu: 9, anno: 2, sem: 1, tipo: "C" },
      { id: "10612088", nome: "Metodi per l'inferenza causale", cfu: 9, anno: 2, sem: 1, tipo: "C" },
      { id: "AAF1884", nome: "Laboratory of data driven decision making", cfu: 3, anno: 2, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "10606356", nome: "Statistica medica", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "AAF2349", nome: "Laboratorio di biostatistica", cfu: 3, anno: 2, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1019", nome: "Prova finale (tesi)", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  {
    id: "ss-da",
    nome: "Data analytics",
    laurea: "Scienze statistiche",
    codice: "33518",
    cfuLiberi: 12,
    avviso: "Nel catalogo 2026/27 la somma di esami obbligatori, gruppi, scelta libera e prova finale fa 126 CFU invece di 120: probabilmente uno degli esami segnati come obbligatori fa parte di un gruppo. Controlla con la segreteria didattica.",
    gruppi: [
      { tipo: "C", cfu: 6, testo: "6 CFU a scelta" },
      { tipo: "F", cfu: 9, testo: "9 CFU a scelta" }
    ],
    esami: [
      { id: "10626667", nome: "Teoria statistica delle decisioni", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631980", nome: "Unsupervised learning", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631979", nome: "Big data management and computing", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 1, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "AAF1966", nome: "Laboratorio di decisioni statistiche", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF1149", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1152", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10626614", nome: "Processi stocastici per le scienze applicate", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10625826", nome: "Teoria dei campioni", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10629459", nome: "Metodi matematici di ottimizzazione", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10629555", nome: "Statistica applicata", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "AAF2350", nome: "High performance computing", cfu: 3, anno: 1, sem: 2, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF2061", nome: "Laboratorio di statistica applicata", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "10612088", nome: "Metodi per l'inferenza causale", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10612043", nome: "Metodi di previsione", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10589781", nome: "Modelli statistici corso avanzato", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10589567", nome: "Spatial statistics and statistical tools for environmental data", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10589824", nome: "Analisi statistica delle strutture relazionali", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "10596189", nome: "Social network analysis", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10589563", nome: "Data driven decision making", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "AAF1884", nome: "Laboratory of data driven decision making", cfu: 3, anno: 2, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "1047208", nome: "Statistical learning", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio", lingua: "in inglese" },
      { id: "10612127", nome: "Econometria finanziaria", cfu: 6, anno: 2, sem: 2, tipo: "C" },
      { id: "AAF1019", nome: "Prova finale (tesi)", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  {
    id: "ss-ds",
    nome: "Demografico sociale",
    laurea: "Scienze statistiche",
    codice: "33518",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "C", cfu: 21, testo: "21 CFU a scelta" },
      { tipo: "F", cfu: 6, testo: "6 CFU a scelta" }
    ],
    esami: [
      { id: "10628674", nome: "Gestione e analisi dei dati di popolazione", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10626667", nome: "Teoria statistica delle decisioni", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10630296", nome: "Probabilità e statistica", cfu: 12, anno: 1, sem: 1, tipo: "C" },
      { id: "10631982", nome: "Supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "C" },
      { id: "10629542", nome: "Statistica sanitaria", cfu: 6, anno: 1, sem: 1, tipo: "C" },
      { id: "10628698", nome: "Demografia socio-ambientale", cfu: 6, anno: 1, sem: 1, tipo: "C" },
      { id: "10631980", nome: "Unsupervised learning", cfu: 6, anno: 1, sem: 1, tipo: "C" },
      { id: "AAF1966", nome: "Laboratorio di decisioni statistiche", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF1149", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1152", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10627833", nome: "Modelli demografici", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10626614", nome: "Processi stocastici per le scienze applicate", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10625826", nome: "Teoria dei campioni", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10632061", nome: "Analisi dei dati longitudinali", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "AAF2687", nome: "Laboratorio di analisi dei dati longitudinali", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "10589830", nome: "Stime e previsioni di popolazione", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10589781", nome: "Modelli statistici corso avanzato", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10596189", nome: "Social network analysis", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10589573", nome: "Strumenti e metodi della valutazione", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "1038458", nome: "Analisi dei dati di sopravvivenza e longitudinali", cfu: 9, anno: 2, sem: 2, tipo: "C" },
      { id: "AAF1019", nome: "Prova finale (tesi)", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  {
    id: "sma-da",
    nome: "Data analyst",
    laurea: "Statistical Methods and Applications",
    codice: "33517",
    cfuLiberi: 12,
    avviso: "Nel catalogo il secondo anno ha anche un «gruppo B da 18 CFU» con Bayesian modelling e Advances in data analysis: qui li ho messi nel gruppo B2, perché sono gli stessi esami del primo anno. Così il totale fa 120 CFU. Da confermare con la segreteria.",
    gruppi: [
      { tipo: "B1", cfu: 9, testo: "9 CFU a scelta" },
      { tipo: "B2", cfu: 9, testo: "9 CFU a scelta" },
      { tipo: "C", cfu: 24, testo: "24 CFU a scelta" },
      { tipo: "F", cfu: 12, testo: "12 CFU a scelta" }
    ],
    esami: [
      { id: "10628662", nome: "Stochastic processes", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10632211", nome: "Statistical and algorithmic methods for supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "B1" },
      { id: "10628131", nome: "Statistical reasoning", cfu: 9, anno: 1, sem: 1, tipo: "B1" },
      { id: "10626312", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 1, sem: 1, tipo: "B2" },
      { id: "10628618", nome: "Bayesian modelling", cfu: 9, anno: 1, sem: 1, tipo: "B2" },
      { id: "AAF1965", nome: "Other training activities", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1809", nome: "Other training activities", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1544", nome: "Laboratory of stochastic processes", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10627632", nome: "Sample surveys", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628088", nome: "Applied econometrics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10629145", nome: "Statistical machine learning", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10626303", nome: "Algorithms and data structures", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10630207", nome: "Big data analytics", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "AAF2350", nome: "High performance computing", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1877", nome: "Laboratory of financial and monetary statistics", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1885", nome: "Case studies and statistical consulting", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "1047802", nome: "Spatial statistics and statistical tools for environmental data", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1055949", nome: "Bayesian modelling", cfu: 9, anno: 2, sem: 1, tipo: "B2" },
      { id: "10589834", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 2, sem: 1, tipo: "B2" },
      { id: "10589563", nome: "Data driven decision making", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "10589835", nome: "Computational statistics", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "AAF1884", nome: "Laboratory of data driven decision making", cfu: 3, anno: 2, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10600155", nome: "Multiple time series modelling", cfu: 6, anno: 2, sem: 2, tipo: "C" },
      { id: "10616485", nome: "Panel data modelling", cfu: 6, anno: 2, sem: 2, tipo: "C" },
      { id: "AAF1019", nome: "Prova finale (tesi)", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  {
    id: "sma-qe",
    nome: "Quantitative economics",
    laurea: "Statistical Methods and Applications",
    codice: "33517",
    cfuLiberi: 9,
    gruppi: [
      { tipo: "B", cfu: 9, testo: "9 CFU a scelta" },
      { tipo: "C1", cfu: 18, testo: "18 CFU a scelta" },
      { tipo: "C2", cfu: 18, testo: "18 CFU a scelta" },
      { tipo: "F", cfu: 6, testo: "6 CFU a scelta" }
    ],
    esami: [
      { id: "10628662", nome: "Stochastic processes", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10632211", nome: "Statistical and algorithmic methods for supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "B" },
      { id: "10628131", nome: "Statistical reasoning", cfu: 9, anno: 1, sem: 1, tipo: "B" },
      { id: "10628618", nome: "Bayesian modelling", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10626312", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 1, sem: 1, tipo: "C1" },
      { id: "AAF1544", nome: "Laboratory of stochastic processes", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2432", nome: "Economics reading seminars", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1965", nome: "Other training activities", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10627632", nome: "Sample surveys", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10629124", nome: "Panel data modelling", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628088", nome: "Applied econometrics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10627831", nome: "International monetary economics", cfu: 9, anno: 1, sem: 2, tipo: "C2" },
      { id: "10630863", nome: "Development economics and finance", cfu: 9, anno: 1, sem: 2, tipo: "C2" },
      { id: "10626857", nome: "Empirical economics", cfu: 9, anno: 1, sem: 2, tipo: "C2" },
      { id: "10626303", nome: "Algorithms and data structures", cfu: 6, anno: 1, sem: 2, tipo: "C1" },
      { id: "10629145", nome: "Statistical machine learning", cfu: 6, anno: 1, sem: 2, tipo: "C1" },
      { id: "10630207", nome: "Big data analytics", cfu: 6, anno: 1, sem: 2, tipo: "C1" },
      { id: "AAF1877", nome: "Laboratory of financial and monetary statistics", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1885", nome: "Case studies and statistical consulting", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "1038218", nome: "Computational Statistics", cfu: 9, anno: 2, sem: 1, tipo: "C1" },
      { id: "1055949", nome: "Bayesian modelling", cfu: 9, anno: 2, sem: 1, tipo: "C1" },
      { id: "AAF1809", nome: "Other training activities", cfu: 6, anno: 2, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10600155", nome: "Multiple time series modelling", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "10616804", nome: "Development economics and finance", cfu: 9, anno: 2, sem: 2, tipo: "C2" },
      { id: "AAF1019", nome: "Prova finale (tesi)", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  {
    id: "sma-os",
    nome: "Official Statistics",
    laurea: "Statistical Methods and Applications",
    codice: "33517",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "C1", cfu: 9, testo: "9 CFU a scelta" },
      { tipo: "C2", cfu: 12, testo: "12 CFU a scelta" },
      { tipo: "F", cfu: 3, testo: "3 CFU a scelta" }
    ],
    esami: [
      { id: "10628662", nome: "Stochastic processes", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10632212", nome: "Data production process in official statistics", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10632211", nome: "Statistical and algorithmic methods for supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10628131", nome: "Statistical reasoning", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 1, sem: 1, tipo: "C2" },
      { id: "10632358", nome: "Bayesian modelling", cfu: 6, anno: 1, sem: 1, tipo: "C2" },
      { id: "AAF1965", nome: "Other training activities", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1544", nome: "Laboratory of stochastic processes", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "10627146", nome: "The role of international organizations in producing official statistics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10627632", nome: "Sample surveys", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628088", nome: "Applied econometrics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628835", nome: "Data cleaning and integration in official statistics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1877", nome: "Laboratory of financial and monetary statistics", cfu: 3, anno: 1, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "AAF1900", nome: "Internship", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "10628694", nome: "Survey methodology", cfu: 6, anno: 1, sem: 2, tipo: "C2" },
      { id: "10626303", nome: "Algorithms and data structures", cfu: 6, anno: 1, sem: 2, tipo: "C2" },
      { id: "10630207", nome: "Big data analytics", cfu: 6, anno: 1, sem: 2, tipo: "C2" },
      { id: "AAF1885", nome: "Case studies and statistical consulting", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "1047802", nome: "Spatial statistics and statistical tools for environmental data", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1056085", nome: "Big data for official statistics", cfu: 6, anno: 2, sem: 1, tipo: "C2" },
      { id: "10589835", nome: "Computational statistics", cfu: 6, anno: 2, sem: 1, tipo: "C2" },
      { id: "10589834", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 2, sem: 1, tipo: "C1" },
      { id: "1038218", nome: "Computational Statistics", cfu: 9, anno: 2, sem: 1, tipo: "C1" },
      { id: "10589580", nome: "International demography", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10600155", nome: "Multiple time series modelling", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10616485", nome: "Panel data modelling", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10616635", nome: "Panel data modelling", cfu: 9, anno: 2, sem: 2, tipo: "C1" },
      { id: "AAF1019", nome: "Prova finale (tesi)", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  },
  // Università Ca' Foscari Venezia, corso LMR40, curriculum Paesi arabi, immatricolati 2026/2027.
  // Esami, CFU e anno dal piano di studio ufficiale; semestre e lingua dalla scheda di ogni insegnamento.
  {
    id: "lmr40-arabi",
    nome: "Paesi arabi",
    laurea: "Lingue dell'Asia e dell'Africa mediterranea per l'impresa e la cooperazione internazionale",
    ateneo: "Ca' Foscari",
    codice: "LMR40",
    fonte: "https://www.unive.it/web/it/15925/paesi-arabi-lmr40-2626",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "C", cfu: 12, testo: "Affini: scegline 2 (12 CFU)" }
    ],
    esami: [
      // obbligatori: lingua, informatica e materie economico-giuridiche (66 CFU)
      { id: "LM055C", nome: "Lingua araba avanzata per le scienze sociali 1 – modulo 1", cfu: 12, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "LM3250", nome: "Diritto dei paesi islamici", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "LM4000", nome: "Politica economica dei paesi islamici", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "LM056C", nome: "Lingua araba avanzata per le scienze sociali 1 – modulo 2", cfu: 12, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "LM3085", nome: "Informatica (Paesi arabi)", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "LM6125", nome: "Storia del pensiero politico dei paesi islamici", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "LM057C", nome: "Lingua araba avanzata per le scienze sociali 2", cfu: 12, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "LM6190", nome: "Geografia economica e politica dei paesi arabi", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },

      // affini: due a scelta (12 CFU)
      { id: "LM8120", nome: "Project Management and the Mediterranean", cfu: 6, anno: 1, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "LM2200", nome: "Scritture sacre e costruzione di ideali sociali", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "LM0215", nome: "Legal Cultures", cfu: 6, anno: 2, sem: 2, tipo: "C", lingua: "in inglese" },
      { id: "LM5020", nome: "Relazioni internazionali del Vicino e Medio Oriente", cfu: 6, anno: 2, sem: 2, tipo: "C" },

      // tirocinio e prova finale
      { id: "LM1550", nome: "Tirocinio / stage", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "LMTF24", nome: "Prova finale", cfu: 24, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true }
    ]
  }
];
