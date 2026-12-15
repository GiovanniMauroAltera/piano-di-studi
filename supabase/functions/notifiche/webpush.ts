// Notifiche push del web (Web Push) senza librerie: solo le funzioni crittografiche standard (WebCrypto).
// - il contenuto si cifra come dice la RFC 8291 (codifica «aes128gcm» della RFC 8188), così il servizio
//   di Apple, Google o Mozilla che consegna la notifica non può leggerla;
// - chi manda si presenta con una firma VAPID (RFC 8292): un JWT firmato con la chiave privata del progetto.
// Funziona in Deno (funzione Edge di Supabase) e in Node (per le prove).

const testo = new TextEncoder();

export function base64url(byte: Uint8Array): string {
  let binario = "";
  for (let i = 0; i < byte.length; i++) {
    binario = binario + String.fromCharCode(byte[i]);
  }
  return btoa(binario).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

export function daBase64url(stringa: string): Uint8Array {
  let normale = stringa.replace(/-/g, "+").replace(/_/g, "/");
  while (normale.length % 4 !== 0) {
    normale = normale + "=";
  }
  const binario = atob(normale);
  const byte = new Uint8Array(binario.length);
  for (let i = 0; i < binario.length; i++) {
    byte[i] = binario.charCodeAt(i);
  }
  return byte;
}

function unisci(pezzi: Uint8Array[]): Uint8Array {
  let lunghezza = 0;
  for (const pezzo of pezzi) {
    lunghezza = lunghezza + pezzo.length;
  }
  const tutto = new Uint8Array(lunghezza);
  let posto = 0;
  for (const pezzo of pezzi) {
    tutto.set(pezzo, posto);
    posto = posto + pezzo.length;
  }
  return tutto;
}

async function hmac(chiave: Uint8Array, dati: Uint8Array): Promise<Uint8Array> {
  const k = await crypto.subtle.importKey("raw", chiave, { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return new Uint8Array(await crypto.subtle.sign("HMAC", k, dati));
}

// HKDF con un solo blocco (al massimo 32 byte), come serve qui
async function hkdf(sale: Uint8Array, materiale: Uint8Array, info: Uint8Array, lunghezza: number): Promise<Uint8Array> {
  const prk = await hmac(sale, materiale);
  const blocco = await hmac(prk, unisci([info, new Uint8Array([1])]));
  return blocco.slice(0, lunghezza);
}

// una coppia di chiavi VAPID nuova: la pubblica (65 byte, base64url) va all'app, la privata (JWK) resta sul server
export async function creaChiaviVapid(): Promise<{ pubblica: string; privata: JsonWebKey }> {
  const coppia = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]) as CryptoKeyPair;
  const pubblica = new Uint8Array(await crypto.subtle.exportKey("raw", coppia.publicKey));
  const privata = await crypto.subtle.exportKey("jwk", coppia.privateKey);
  return { pubblica: base64url(pubblica), privata: privata };
}

// cifra il messaggio per un dispositivo (p256dh e auth vengono dalla sua iscrizione)
export async function cifra(messaggio: string, p256dh: string, auth: string, sale?: Uint8Array, mieChiavi?: CryptoKeyPair): Promise<Uint8Array> {
  const pubblicaDispositivo = daBase64url(p256dh);
  const segreto = daBase64url(auth);
  const chiaveDispositivo = await crypto.subtle.importKey("raw", pubblicaDispositivo, { name: "ECDH", namedCurve: "P-256" }, false, []);
  // una coppia di chiavi usa e getta per ogni messaggio
  let mie = mieChiavi;
  if (!mie) {
    mie = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]) as CryptoKeyPair;
  }
  const miaPubblica = new Uint8Array(await crypto.subtle.exportKey("raw", mie.publicKey));
  const condiviso = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: chiaveDispositivo }, mie.privateKey, 256));

  const infoChiave = unisci([testo.encode("WebPush: info"), new Uint8Array([0]), pubblicaDispositivo, miaPubblica]);
  const ikm = await hkdf(segreto, condiviso, infoChiave, 32);
  let s = sale;
  if (!s) {
    s = crypto.getRandomValues(new Uint8Array(16));
  }
  const cek = await hkdf(s, ikm, unisci([testo.encode("Content-Encoding: aes128gcm"), new Uint8Array([0])]), 16);
  const nonce = await hkdf(s, ikm, unisci([testo.encode("Content-Encoding: nonce"), new Uint8Array([0])]), 12);

  // un solo blocco: il messaggio e il byte 2 che dice «ultimo blocco»
  const chiaro = unisci([testo.encode(messaggio), new Uint8Array([2])]);
  const chiaveAes = await crypto.subtle.importKey("raw", cek, { name: "AES-GCM" }, false, ["encrypt"]);
  const cifrato = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, chiaveAes, chiaro));

  // intestazione: sale (16), dimensione del blocco (4), lunghezza della chiave (1), chiave pubblica usa e getta (65)
  const intestazione = new Uint8Array(16 + 4 + 1);
  intestazione.set(s, 0);
  new DataView(intestazione.buffer).setUint32(16, 4096);
  intestazione[20] = miaPubblica.length;
  return unisci([intestazione, miaPubblica, cifrato]);
}

// la firma VAPID per il servizio che consegna (aud = la sua origine, es. https://web.push.apple.com)
export async function firmaVapid(endpoint: string, pubblica: string, privata: JsonWebKey, contatto: string): Promise<string> {
  const aud = new URL(endpoint).origin;
  const testa = base64url(testo.encode(JSON.stringify({ typ: "JWT", alg: "ES256" })));
  const scadenza = Math.floor(Date.now() / 1000) + 12 * 3600;
  const corpo = base64url(testo.encode(JSON.stringify({ aud: aud, exp: scadenza, sub: contatto })));
  const chiave = await crypto.subtle.importKey("jwk", privata, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  const firma = new Uint8Array(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, chiave, testo.encode(testa + "." + corpo)));
  return "vapid t=" + testa + "." + corpo + "." + base64url(firma) + ", k=" + pubblica;
}

// manda una notifica: restituisce il codice HTTP del servizio (201 = consegnata al servizio; 404/410 = iscrizione scaduta)
export async function mandaNotifica(
  iscrizione: { endpoint: string; p256dh: string; auth: string },
  messaggio: string,
  chiavi: { pubblica: string; privata: JsonWebKey },
  contatto: string,
  secondiDiVita: number,
): Promise<number> {
  const corpo = await cifra(messaggio, iscrizione.p256dh, iscrizione.auth);
  const risposta = await fetch(iscrizione.endpoint, {
    method: "POST",
    headers: {
      "Authorization": await firmaVapid(iscrizione.endpoint, chiavi.pubblica, chiavi.privata, contatto),
      "Content-Encoding": "aes128gcm",
      "Content-Type": "application/octet-stream",
      "TTL": String(secondiDiVita),
      "Urgency": "high",
    },
    body: corpo,
  });
  await risposta.body?.cancel();
  return risposta.status;
}
