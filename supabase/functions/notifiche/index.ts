// Notifiche degli impegni («La mia università»).
// La chiama pg_cron (vedi notifiche.sql) solo quando c'è un promemoria arrivato all'ora giusta:
// prende quei promemoria (che il database segna subito come mandati) e li manda a tutti i dispositivi dell'account.
// La prima volta crea le chiavi VAPID e le salva nel database: la privata non esce da lì e da qui.
// Nella funzione la verifica «JWT legacy» è spenta: chiamarla non dà niente a nessuno, manda solo quello che è già in coda.
import { createClient } from "npm:@supabase/supabase-js@2";
import { creaChiaviVapid, mandaNotifica } from "./webpush.ts";

const INDIRIZZO_APP = "https://giovannimauroaltera.github.io/piano-di-studi/";
// chi manda le notifiche, per i servizi di Apple, Google e Mozilla (VAPID «sub»)
const CONTATTO = INDIRIZZO_APP;
// una notifica che non si riesce a consegnare entro 4 ore non serve più
const SECONDI_DI_VITA = 4 * 3600;

const database = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false },
});

async function chiaviVapid(): Promise<{ pubblica: string; privata: JsonWebKey }> {
  let lettura = await database.rpc("chiavi_notifiche_server");
  if (lettura.error) {
    throw new Error("chiavi: " + lettura.error.message);
  }
  if (!lettura.data || lettura.data.length === 0) {
    const nuove = await creaChiaviVapid();
    const salvataggio = await database.rpc("salva_chiavi_notifiche", { p_pubblica: nuove.pubblica, p_privata: nuove.privata });
    if (salvataggio.error) {
      throw new Error("chiavi nuove: " + salvataggio.error.message);
    }
    lettura = await database.rpc("chiavi_notifiche_server");
    if (lettura.error || !lettura.data || lettura.data.length === 0) {
      throw new Error("chiavi non salvate");
    }
  }
  return { pubblica: lettura.data[0].pubblica, privata: lettura.data[0].privata };
}

Deno.serve(async (_richiesta) => {
  try {
    const chiavi = await chiaviVapid();
    const presi = await database.rpc("prendi_promemoria_da_mandare");
    if (presi.error) {
      throw new Error("promemoria: " + presi.error.message);
    }
    const righe = presi.data || [];
    let mandate = 0;
    let tolti = 0;
    const errori: string[] = [];
    const invii = [];
    for (const riga of righe) {
      const messaggio = JSON.stringify({ titolo: riga.titolo, testo: riga.testo, chiave: riga.chiave, url: INDIRIZZO_APP + "?vista=calendario" });
      invii.push(
        mandaNotifica({ endpoint: riga.endpoint, p256dh: riga.p256dh, auth: riga.auth }, messaggio, chiavi, CONTATTO, SECONDI_DI_VITA)
          .then(async (stato) => {
            if (stato >= 200 && stato < 300) {
              mandate = mandate + 1;
            } else if (stato === 404 || stato === 410) {
              // il dispositivo ha tolto il permesso o l'iscrizione è scaduta
              await database.rpc("togli_dispositivo_scaduto", { p_endpoint: riga.endpoint });
              tolti = tolti + 1;
            } else {
              errori.push(new URL(riga.endpoint).host + " " + stato);
            }
          })
          .catch((errore) => {
            errori.push(String(errore));
          }),
      );
    }
    await Promise.all(invii);
    return new Response(JSON.stringify({ mandate: mandate, dispositiviTolti: tolti, errori: errori }), {
      headers: { "Content-Type": "application/json" },
    });
  } catch (errore) {
    return new Response(JSON.stringify({ errore: String(errore) }), { status: 500, headers: { "Content-Type": "application/json" } });
  }
});
