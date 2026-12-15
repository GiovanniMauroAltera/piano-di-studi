// Corsi di laurea magistrale della Sapienza (e uno di Ca' Foscari), immatricolati 2026/2027, e in fondo la triennale
// Scienze farmaceutiche applicate della coorte 2023/2024 (archivio del catalogo: https://corsidilaurea.uniroma1.it/it/archive/2023/28678/study-plan).
// Sapienza: esami, CFU, anno, semestre e gruppi dal «Percorso formativo» ufficiale del 2026/27
// (corsidilaurea.uniroma1.it/it/course/CODICE/study-plan), letto il 10 dicembre 2026.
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
      { id: "10628014", nome: "Algorithmic Methods of Data Mining and Laboratory", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631198", nome: "Fundamentals of Statistical Learning", cfu: 12, anno: 1, sem: "annuale", tipo: "obbligatorio" },
      { id: "10629400", nome: "Fundamentals of Data Science", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10629278", nome: "Fundamentals of Networking and Signal Processing", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "AAF2606", nome: "Final exam data science", cfu: 24, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "AAF2607", nome: "Additional skills for career development", cfu: 3, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },

      // gruppo A: 6 CFU a scelta
      { id: "10628766", nome: "Optimization Methods for Data Science", cfu: 6, anno: 1, sem: 1, tipo: "A" },
      { id: "10627257", nome: "Stochastic Processes for Data Science", cfu: 6, anno: 1, sem: 2, tipo: "A" },
      { id: "10629145", nome: "Statistical Machine Learning", cfu: 6, anno: 1, sem: 2, tipo: "A" },

      // gruppo B: 18 CFU a scelta
      { id: "10626985", nome: "Cloud Computing", cfu: 6, anno: 1, sem: 2, tipo: "B" },
      { id: "10627797", nome: "Data Privacy and Security", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10626845", nome: "Signal Processing for Machine Learning", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10628568", nome: "Big Data Computing", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10629491", nome: "Graph Mining and Applications", cfu: 6, anno: 2, sem: 2, tipo: "B" },
      { id: "10629620", nome: "Natural Language Processing and Text Mining", cfu: 6, anno: 1, sem: 2, tipo: "B" },
      { id: "10627301", nome: "Advanced Machine Learning and Computer Vision", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10630022", nome: "Network Science and Complex Systems", cfu: 6, anno: 2, sem: 1, tipo: "B" },
      { id: "10629285", nome: "Smart Environments and Cyber Physical Spaces", cfu: 6, anno: 2, sem: 2, tipo: "B" },
      { id: "10632153", nome: "Data Management for Data Science", cfu: 6, anno: 1, sem: 2, tipo: "B" },

      // gruppo C: 6 CFU a scelta
      { id: "10626986", nome: "Quantitative Models for Economic Analysis and Management", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10629042", nome: "Data Driven Economics", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10627300", nome: "European Data Law in a Global Digital Economy", cfu: 6, anno: 2, sem: 2, tipo: "C" },
      { id: "10631208", nome: "Economics of Network Industries", cfu: 6, anno: 2, sem: 2, tipo: "C" },

      // gruppo D: 12 CFU a scelta
      { id: "10626711", nome: "Big Data for Official Statistics", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10627209", nome: "Geomatics and Geoinformation", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "10628710", nome: "Bioinformatics and Network Medicine", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10627219", nome: "Digital Epidemiology and Precision Medicine", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10629399", nome: "Earth Observation Data Analysis", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "10627491", nome: "Neural Networks for Data Science", cfu: 6, anno: 2, sem: 1, tipo: "D" },
      { id: "10627261", nome: "Economics and Computation", cfu: 6, anno: 2, sem: 2, tipo: "D", lingua: "in italiano" },
      { id: "10628123", nome: "Generative Models for Audio", cfu: 6, anno: 2, sem: 2, tipo: "D" },
      { id: "10627241", nome: "Panel data modelling", cfu: 6, anno: 2, sem: 2, tipo: "D" }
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
      { tipo: "F", cfu: 9, testo: "9 CFU a scelta tra laboratori e altre attività" }
    ],
    esami: [
      { id: "10626667", nome: "Teoria statistica delle decisioni", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631982", nome: "Supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10626614", nome: "Processi stocastici per le scienze applicate", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10625826", nome: "Teoria dei campioni", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10632061", nome: "Analisi dei dati longitudinali", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628343", nome: "Metodi statistici per la genetica", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10628570", nome: "Disegno e analisi delle prove cliniche", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10626189", nome: "Statistica medica", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1019", nome: "Prova finale", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },

      // gruppo C: 15 CFU a scelta
      { id: "10627833", nome: "Modelli demografici", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10629512", nome: "Methods for nutritional epidemiology and genetics", cfu: 6, anno: 1, sem: 2, tipo: "C", lingua: "in inglese" },
      { id: "10629542", nome: "Statistica sanitaria", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "10628281", nome: "Spatial statistics and statistical tools for environmental data", cfu: 9, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10627898", nome: "Data driven decision making", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10631978", nome: "Causal machine learning", cfu: 9, anno: 2, sem: 1, tipo: "C" },
      { id: "10628681", nome: "Bioinformatica e medicina computazionale", cfu: 9, anno: 2, sem: 1, tipo: "C" },

      // gruppo F: 9 CFU a scelta
      { id: "AAF1966", nome: "Laboratorio di decisioni statistiche", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF1149", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1152", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2687", nome: "Laboratorio di analisi dei dati longitudinali", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1884", nome: "Laboratory of data driven decision making", cfu: 3, anno: 2, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF2349", nome: "Laboratorio di biostatistica", cfu: 3, anno: 2, sem: 2, tipo: "F", senzaVoto: true }
    ]
  },
  {
    id: "ss-da",
    nome: "Data analytics",
    laurea: "Scienze statistiche",
    codice: "33518",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "C", cfu: 6, testo: "Scegline 1 (6 CFU)" },
      { tipo: "F", cfu: 9, testo: "9 CFU a scelta tra laboratori e altre attività" }
    ],
    esami: [
      { id: "10626667", nome: "Teoria statistica delle decisioni", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631980", nome: "Unsupervised learning", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10631979", nome: "Big data management and computing", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10626614", nome: "Processi stocastici per le scienze applicate", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10625826", nome: "Teoria dei campioni", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10629459", nome: "Metodi matematici di ottimizzazione", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10631978", nome: "Causal machine learning", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10627441", nome: "Metodi di previsione", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10631981", nome: "Model-based clustering", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1019", nome: "Prova finale", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },

      // gruppo C: 6 CFU a scelta
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 1, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10629555", nome: "Statistica applicata", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10628695", nome: "Spatial statistics and statistical tools for environmental data", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10629641", nome: "Analisi statistica delle strutture relazionali", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "10629027", nome: "Social network analysis", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10627898", nome: "Data driven decision making", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10629145", nome: "Statistical Machine Learning", cfu: 6, anno: 2, sem: 2, tipo: "C", lingua: "in inglese" },
      { id: "10627348", nome: "Econometria finanziaria", cfu: 6, anno: 2, sem: 2, tipo: "C" },

      // gruppo F: 9 CFU a scelta
      { id: "AAF1966", nome: "Laboratorio di decisioni statistiche", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF1149", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1152", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2350", nome: "High performance computing", cfu: 3, anno: 1, sem: 2, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF2061", nome: "Laboratorio di statistica applicata", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1884", nome: "Laboratory of data driven decision making", cfu: 3, anno: 2, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true }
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
      { tipo: "F", cfu: 6, testo: "6 CFU a scelta tra laboratori e altre attività" }
    ],
    esami: [
      { id: "10628674", nome: "Gestione e analisi dei dati di popolazione", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10626667", nome: "Teoria statistica delle decisioni", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10627833", nome: "Modelli demografici", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10626614", nome: "Processi stocastici per le scienze applicate", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10625826", nome: "Teoria dei campioni", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10626311", nome: "Stime e previsioni di popolazione", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "10631981", nome: "Model-based clustering", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1019", nome: "Prova finale", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },

      // gruppo C: 21 CFU a scelta
      { id: "10630296", nome: "Probabilità e statistica", cfu: 12, anno: 1, sem: 1, tipo: "C" },
      { id: "10631982", nome: "Supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "C" },
      { id: "10629542", nome: "Statistica sanitaria", cfu: 6, anno: 1, sem: 1, tipo: "C" },
      { id: "10628698", nome: "Demografia socio-ambientale", cfu: 6, anno: 1, sem: 1, tipo: "C" },
      { id: "10631980", nome: "Unsupervised learning", cfu: 6, anno: 1, sem: 1, tipo: "C" },
      { id: "10632061", nome: "Analisi dei dati longitudinali", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10631978", nome: "Causal machine learning", cfu: 9, anno: 2, sem: 1, tipo: "C" },
      { id: "10629027", nome: "Social network analysis", cfu: 6, anno: 2, sem: 1, tipo: "C", lingua: "in inglese" },
      { id: "10625992", nome: "Strumenti e metodi della valutazione", cfu: 6, anno: 2, sem: 1, tipo: "C" },

      // gruppo F: 6 CFU a scelta
      { id: "AAF1966", nome: "Laboratorio di decisioni statistiche", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", lingua: "in inglese", senzaVoto: true },
      { id: "AAF1149", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1152", nome: "Altre conoscenze utili per l'inserimento nel mondo del lavoro", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2687", nome: "Laboratorio di analisi dei dati longitudinali", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true }
    ]
  },
  {
    id: "sma-da",
    nome: "Data analyst",
    laurea: "Statistical Methods and Applications",
    codice: "33517",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "B1", cfu: 9, testo: "Scegline 1 (9 CFU)" },
      { tipo: "B2", cfu: 9, testo: "Scegline 1 (9 CFU)" },
      { tipo: "C", cfu: 24, testo: "Scegline 4 (24 CFU)" },
      { tipo: "F", cfu: 12, testo: "12 CFU a scelta tra laboratori e altre attività" }
    ],
    esami: [
      { id: "10628662", nome: "Stochastic processes", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10627632", nome: "Sample surveys", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628088", nome: "Applied econometrics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628281", nome: "Spatial statistics and statistical tools for environmental data", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1019", nome: "Prova finale", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },

      // gruppo B1: 9 CFU a scelta
      { id: "10632211", nome: "Statistical and algorithmic methods for supervised learning", cfu: 9, anno: 2, sem: 1, tipo: "B1" },
      { id: "10628131", nome: "Statistical reasoning", cfu: 9, anno: 1, sem: 1, tipo: "B1" },

      // gruppo B2: 9 CFU a scelta
      { id: "10626312", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 2, sem: 1, tipo: "B2" },
      { id: "10628618", nome: "Bayesian modelling", cfu: 9, anno: 2, sem: 1, tipo: "B2", lingua: "in italiano" },

      // gruppo C: 24 CFU a scelta
      { id: "10629145", nome: "Statistical Machine Learning", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10626303", nome: "Algorithms and data structures", cfu: 6, anno: 1, sem: 2, tipo: "C" },
      { id: "10630207", nome: "Big data analytics", cfu: 6, anno: 2, sem: 2, tipo: "C" },
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "10627898", nome: "Data driven decision making", cfu: 6, anno: 2, sem: 1, tipo: "C" },
      { id: "10627241", nome: "Panel data modelling", cfu: 6, anno: 2, sem: 2, tipo: "C" },
      { id: "10628033", nome: "Multiple time series modelling", cfu: 6, anno: 2, sem: 2, tipo: "C" },

      // gruppo F: 12 CFU a scelta
      { id: "AAF1965", nome: "Other training activities", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1809", nome: "Other training activities", cfu: 6, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2348", nome: "Introduction to computer programming", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1544", nome: "Laboratory of stochastic processes", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2350", nome: "High performance computing", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1877", nome: "Laboratory of financial and monetary statistics", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1885", nome: "Case studies and statistical consulting", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1884", nome: "Laboratory of data driven decision making", cfu: 3, anno: 2, sem: 1, tipo: "F", senzaVoto: true }
    ]
  },
  {
    id: "sma-qe",
    nome: "Quantitative economics",
    laurea: "Statistical Methods and Applications",
    codice: "33517",
    cfuLiberi: 9,
    gruppi: [
      { tipo: "B", cfu: 9, testo: "Scegline 1 (9 CFU)" },
      { tipo: "C1", cfu: 18, testo: "18 CFU a scelta" },
      { tipo: "C2", cfu: 18, testo: "Scegline 2 (18 CFU)" },
      { tipo: "F", cfu: 6, testo: "6 CFU a scelta tra laboratori e altre attività" }
    ],
    esami: [
      { id: "10628662", nome: "Stochastic processes", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10627632", nome: "Sample surveys", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10629124", nome: "Panel data modelling", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628088", nome: "Applied econometrics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628033", nome: "Multiple time series modelling", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1019", nome: "Prova finale", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", senzaVoto: true },

      // gruppo B: 9 CFU a scelta
      { id: "10632211", nome: "Statistical and algorithmic methods for supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "B" },
      { id: "10628131", nome: "Statistical reasoning", cfu: 9, anno: 1, sem: 1, tipo: "B" },

      // gruppo C1: 18 CFU a scelta
      { id: "10628618", nome: "Bayesian modelling", cfu: 9, anno: 2, sem: 1, tipo: "C1" },
      { id: "10626312", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 2, sem: 1, tipo: "C1" },
      { id: "10626303", nome: "Algorithms and data structures", cfu: 6, anno: 1, sem: 2, tipo: "C1" },
      { id: "10629145", nome: "Statistical Machine Learning", cfu: 6, anno: 1, sem: 2, tipo: "C1" },
      { id: "10630207", nome: "Big data analytics", cfu: 6, anno: 2, sem: 1, tipo: "C1" },
      { id: "10632358", nome: "Bayesian modelling", cfu: 6, anno: 2, sem: 1, tipo: "C1" },

      // gruppo C2: 18 CFU a scelta
      { id: "10627831", nome: "International monetary economics", cfu: 9, anno: 1, sem: 2, tipo: "C2" },
      { id: "10630863", nome: "Development economics and finance", cfu: 9, anno: 1, sem: 2, tipo: "C2" },
      { id: "10626857", nome: "Empirical economics", cfu: 9, anno: 1, sem: 2, tipo: "C2" },

      // gruppo F: 6 CFU a scelta
      { id: "AAF1544", nome: "Laboratory of stochastic processes", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF2432", nome: "Economics reading seminars", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1965", nome: "Other training activities", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1877", nome: "Laboratory of financial and monetary statistics", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1885", nome: "Case studies and statistical consulting", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true },
      { id: "AAF1809", nome: "Other training activities", cfu: 6, anno: 2, sem: 1, tipo: "F", senzaVoto: true }
    ]
  },
  {
    id: "sma-os",
    nome: "Official Statistics",
    laurea: "Statistical Methods and Applications",
    codice: "33517",
    cfuLiberi: 12,
    gruppi: [
      { tipo: "C1", cfu: 9, testo: "Scegline 1 (9 CFU)" },
      { tipo: "C2", cfu: 12, testo: "Scegline 2 (12 CFU)" },
      { tipo: "F", cfu: 3, testo: "3 CFU a scelta tra laboratori e altre attività" }
    ],
    esami: [
      { id: "10628662", nome: "Stochastic processes", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10632212", nome: "Data production process in official statistics", cfu: 6, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "10627146", nome: "The role of international organizations in producing official statistics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10627632", nome: "Sample surveys", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628088", nome: "Applied econometrics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "10628835", nome: "Data cleaning and integration in official statistics", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1877", nome: "Laboratory of financial and monetary statistics", cfu: 3, anno: 1, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "AAF1900", nome: "Internship", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "10628281", nome: "Spatial statistics and statistical tools for environmental data", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1019", nome: "Prova finale", cfu: 21, anno: 2, sem: 2, tipo: "obbligatorio", lingua: "in italiano", senzaVoto: true },

      // gruppo C1: 9 CFU a scelta
      { id: "10632211", nome: "Statistical and algorithmic methods for supervised learning", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10628131", nome: "Statistical reasoning", cfu: 9, anno: 1, sem: 1, tipo: "C1" },
      { id: "10626312", nome: "Advances in data analysis and statistical modelling", cfu: 9, anno: 2, sem: 1, tipo: "C1" },
      { id: "10629124", nome: "Panel data modelling", cfu: 9, anno: 2, sem: 2, tipo: "C1" },
      { id: "10628618", nome: "Bayesian modelling", cfu: 9, anno: 2, sem: 1, tipo: "C1", lingua: "in italiano" },

      // gruppo C2: 12 CFU a scelta
      { id: "10627899", nome: "Computational statistics", cfu: 6, anno: 2, sem: 1, tipo: "C2" },
      { id: "10628694", nome: "Survey methodology", cfu: 6, anno: 1, sem: 2, tipo: "C2" },
      { id: "10626303", nome: "Algorithms and data structures", cfu: 6, anno: 1, sem: 2, tipo: "C2" },
      { id: "10630207", nome: "Big data analytics", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10626711", nome: "Big Data for Official Statistics", cfu: 6, anno: 2, sem: 1, tipo: "C2" },
      { id: "10629640", nome: "International demography", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10628033", nome: "Multiple time series modelling", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10627241", nome: "Panel data modelling", cfu: 6, anno: 2, sem: 2, tipo: "C2" },
      { id: "10632358", nome: "Bayesian modelling", cfu: 6, anno: 1, sem: 1, tipo: "C2" },

      // gruppo F: 3 CFU a scelta
      { id: "AAF1965", nome: "Other training activities", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1544", nome: "Laboratory of stochastic processes", cfu: 3, anno: 1, sem: 1, tipo: "F", senzaVoto: true },
      { id: "AAF1885", nome: "Case studies and statistical consulting", cfu: 3, anno: 1, sem: 2, tipo: "F", senzaVoto: true }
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
  },
  {
    id: "sfa-erb",
    nome: "Scienze erboristiche",
    laurea: "Scienze farmaceutiche applicate",
    codice: "28678",
    tipoLaurea: "triennale",
    anni: 3,
    cfuTotali: 180,
    coorte: "2023/2024",
    mediaAritmetica: true,
    senzaErasmus: true,
    senzaGuida: true,
    fonte: "https://corsidilaurea.uniroma1.it/it/archive/2023/28678/study-plan",
    avviso: "Piano di studi di chi si è iscritto nel 2023/2024 (coorte 2023/24): se ti sei iscritto in un altro anno il piano può essere diverso.",
    cfuLiberi: 12,
    gruppi: [{ tipo: "A", cfu: 6, testo: "6 CFU tra gli insegnamenti opzionali" }],
    esami: [
      { id: "1052250", nome: "Fondamenti di matematica e statistica - Informatica", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "1016546", nome: "Chimica generale e inorganica", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "1052163", nome: "Biologia", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "1036054", nome: "Chimica organica e chimica delle sostanze organiche naturali", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "1035933", nome: "Anatomia umana", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "1052178", nome: "Marketing e tecniche di accesso al mercato farmaceutico", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1101", nome: "Lingua inglese", cfu: 3, anno: 1, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "1055870", nome: "Biochimica", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1035947", nome: "Microbiologia", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1026848", nome: "Fisiologia", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1052165", nome: "Nutraceutici e prodotti dietetici", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1052164", nome: "Farmacologia generale e farmacoterapia", cfu: 12, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1023019", nome: "Chimica fitoterapeutica", cfu: 9, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1019206", nome: "Patologia generale", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1023017", nome: "Botanica farmaceutica", cfu: 9, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1052166", nome: "Farmacognosia fitoterapia e fitovigilanza", cfu: 9, anno: 3, sem: 1, tipo: "obbligatorio" },
      { id: "1052186", nome: "Laboratorio di estrazione di composti naturali - Analisi dei principi attivi delle piante medicinali e aromatiche", cfu: 12, anno: 3, sem: "annuale", tipo: "obbligatorio" },
      { id: "1052171", nome: "Fitochimica", cfu: 6, anno: 3, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1044", nome: "Tirocinio", cfu: 6, anno: 3, sem: 1, tipo: "obbligatorio", senzaVoto: true },
      { id: "1052169", nome: "Tecnologia e normativa dei medicinali e dei prodotti cosmetici e salutistici", cfu: 6, anno: 3, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1007", nome: "Prova finale", cfu: 9, anno: 3, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "1023363", nome: "Biotecnologie molecolari", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035962", nome: "Botanica farmaceutica applicata", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1052176", nome: "Produzione trasformazione e tipologia dei prodotti erboristici", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1055871", nome: "Farmacognosia applicata", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1052177", nome: "Farmacologia sperimentale", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035961", nome: "Integratori alimentari di origine vegetale", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035965", nome: "Patologia clinica", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1019205", nome: "Patologia vegetale", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035964", nome: "Microbiologia medica", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1015068", nome: "Economia aziendale", cfu: 6, anno: 3, sem: 2, tipo: "A" }
    ]
  },
  {
    id: "sfa-isf",
    nome: "Informazione scientifica sul farmaco",
    laurea: "Scienze farmaceutiche applicate",
    codice: "28678",
    tipoLaurea: "triennale",
    anni: 3,
    cfuTotali: 180,
    coorte: "2023/2024",
    mediaAritmetica: true,
    senzaErasmus: true,
    senzaGuida: true,
    fonte: "https://corsidilaurea.uniroma1.it/it/archive/2023/28678/study-plan",
    avviso: "Piano di studi di chi si è iscritto nel 2023/2024 (coorte 2023/24): se ti sei iscritto in un altro anno il piano può essere diverso.",
    cfuLiberi: 12,
    gruppi: [{ tipo: "A", cfu: 6, testo: "6 CFU tra gli insegnamenti opzionali" }],
    esami: [
      { id: "1052250", nome: "Fondamenti di matematica e statistica - Informatica", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "1016546", nome: "Chimica generale e inorganica", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "1052163", nome: "Biologia", cfu: 9, anno: 1, sem: 1, tipo: "obbligatorio" },
      { id: "1036054", nome: "Chimica organica e chimica delle sostanze organiche naturali", cfu: 9, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "1035933", nome: "Anatomia umana", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "1052178", nome: "Marketing e tecniche di accesso al mercato farmaceutico", cfu: 6, anno: 1, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1101", nome: "Lingua inglese", cfu: 3, anno: 1, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "1055870", nome: "Biochimica", cfu: 9, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1035947", nome: "Microbiologia", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1026848", nome: "Fisiologia", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1052165", nome: "Nutraceutici e prodotti dietetici", cfu: 6, anno: 2, sem: 1, tipo: "obbligatorio" },
      { id: "1052164", nome: "Farmacologia generale e farmacoterapia", cfu: 12, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1022641", nome: "Chimica farmaceutica e tossicologica I", cfu: 9, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1019206", nome: "Patologia generale", cfu: 6, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1052202", nome: "Ricerca e sviluppo del farmaco e aspetti regolatori", cfu: 9, anno: 2, sem: 2, tipo: "obbligatorio" },
      { id: "1052166", nome: "Farmacognosia fitoterapia e fitovigilanza", cfu: 9, anno: 3, sem: 1, tipo: "obbligatorio" },
      { id: "1022642", nome: "Chimica farmaceutica e tossicologica II", cfu: 9, anno: 3, sem: 1, tipo: "obbligatorio" },
      { id: "AAF1044", nome: "Tirocinio", cfu: 6, anno: 3, sem: 1, tipo: "obbligatorio", senzaVoto: true },
      { id: "1052170", nome: "Farmacovigilanza e tossicologia", cfu: 9, anno: 3, sem: 2, tipo: "obbligatorio" },
      { id: "1052169", nome: "Tecnologia e normativa dei medicinali e dei prodotti cosmetici e salutistici", cfu: 6, anno: 3, sem: 2, tipo: "obbligatorio" },
      { id: "AAF1007", nome: "Prova finale", cfu: 9, anno: 3, sem: 2, tipo: "obbligatorio", senzaVoto: true },
      { id: "1023363", nome: "Biotecnologie molecolari", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035962", nome: "Botanica farmaceutica applicata", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1052176", nome: "Produzione trasformazione e tipologia dei prodotti erboristici", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1055871", nome: "Farmacognosia applicata", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1052177", nome: "Farmacologia sperimentale", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035961", nome: "Integratori alimentari di origine vegetale", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035965", nome: "Patologia clinica", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1019205", nome: "Patologia vegetale", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1035964", nome: "Microbiologia medica", cfu: 6, anno: 3, sem: 2, tipo: "A" },
      { id: "1015068", nome: "Economia aziendale", cfu: 6, anno: 3, sem: 2, tipo: "A" }
    ]
  }
];

// I codici degli esami cambiati con il piano 2026/27: i dati salvati con i codici vecchi
// (scelte, voti, note, consigli, date, orari) vengono spostati su quelli nuovi.
var MIGRAZIONE_ESAMI = {
 "1047214": "10627797",
 "10621189": "10627301",
 "10621190": "10630022",
 "1044406": "10628568",
 "10610252": "10626845",
 "10621435": "10629285",
 "10616533": "10629491",
 "10616532": "10627261",
 "10593052": "10628710",
 "1056085": "10626711",
 "10593053": "10627219",
 "10621175": "10627491",
 "10621659": "10631208",
 "1047218": "10629399",
 "10589730": "10627209",
 "10621177": "10627300",
 "10621176": "10628123",
 "10589782": "10628343",
 "1044607": "10628570",
 "10589539": "10629542",
 "1047802": "10628281",
 "10589563": "10627898",
 "10592835": "10628681",
 "10606356": "10626189",
 "10612043": "10627441",
 "10589567": "10628695",
 "10589824": "10629641",
 "10596189": "10629027",
 "10612127": "10627348",
 "10589830": "10626311",
 "10589573": "10625992",
 "1055949": "10628618",
 "10589834": "10626312",
 "10589835": "10627899",
 "10600155": "10628033",
 "10616485": "10627241",
 "1038218": "10627899",
 "10616804": "10630863",
 "10589580": "10629640",
 "10616635": "10629124"
};
