// Service worker di «La mia università»: serve solo per le notifiche degli impegni.
// Non salva niente in cache e non tocca le pagine: l'app si carica sempre dalla rete come prima.

self.addEventListener("install", function () {
  self.skipWaiting();
});

self.addEventListener("activate", function (evento) {
  evento.waitUntil(self.clients.claim());
});

// arriva una notifica dal server (funzione «notifiche» di Supabase): si mostra sempre
self.addEventListener("push", function (evento) {
  var messaggio = { titolo: "La mia università", testo: "" };
  if (evento.data) {
    try {
      messaggio = evento.data.json();
    } catch (errore) {
      messaggio.testo = evento.data.text();
    }
  }
  var opzioni = {
    body: messaggio.testo || "",
    icon: "icona-192.png?v=2",
    data: { url: messaggio.url || "./?vista=calendario" }
  };
  if (messaggio.chiave) {
    opzioni.tag = messaggio.chiave;
  }
  evento.waitUntil(self.registration.showNotification(messaggio.titolo || "La mia università", opzioni));
});

// un tocco sulla notifica: si apre l'app sul calendario (o si torna a quella già aperta)
self.addEventListener("notificationclick", function (evento) {
  evento.notification.close();
  var url = "./?vista=calendario";
  if (evento.notification.data && evento.notification.data.url) {
    url = evento.notification.data.url;
  }
  var indirizzo = new URL(url, self.registration.scope).href;
  evento.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(function (finestre) {
    for (var i = 0; i < finestre.length; i++) {
      if (finestre[i].url.indexOf(self.registration.scope) === 0 && "focus" in finestre[i]) {
        finestre[i].postMessage({ vista: "calendario" });
        return finestre[i].focus();
      }
    }
    return self.clients.openWindow(indirizzo);
  }));
});
