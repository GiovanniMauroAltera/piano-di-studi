-- Notifiche push degli impegni (progetto Supabase «universita»).
--
-- Come funziona:
-- 1. L'app, con l'account, salva i dispositivi che hanno detto sì alle notifiche (dispositivi_notifiche)
--    e i promemoria degli impegni con la loro ora (promemoria): li ricalcola lei a ogni modifica.
-- 2. Ogni minuto pg_cron controlla se c'è un promemoria arrivato all'ora giusta: solo allora chiama
--    la funzione Edge «notifiche» (supabase/functions/notifiche), che lo manda a tutti i dispositivi dell'account.
-- 3. Le chiavi VAPID (servono per mandare le notifiche) le crea la funzione Edge la prima volta e le tiene
--    in chiavi_notifiche: la privata non esce mai dal database e dalla funzione.
-- Tutte le tabelle sono chiuse: dall'app si passa solo dalle funzioni qui sotto.

create table if not exists public.dispositivi_notifiche (
  endpoint text primary key,
  utente uuid not null references auth.users(id) on delete cascade,
  p256dh text not null,
  auth text not null,
  aggiornato timestamptz not null default now()
);
create index if not exists dispositivi_notifiche_utente on public.dispositivi_notifiche (utente);

create table if not exists public.promemoria (
  utente uuid not null references auth.users(id) on delete cascade,
  chiave text not null,
  quando timestamptz not null,
  titolo text not null,
  testo text not null default '',
  inviato timestamptz,
  primary key (utente, chiave)
);
create index if not exists promemoria_da_mandare on public.promemoria (quando) where inviato is null;

create table if not exists public.chiavi_notifiche (
  id integer primary key default 1 check (id = 1),
  pubblica text not null,
  privata jsonb not null,
  creata timestamptz not null default now()
);

alter table public.dispositivi_notifiche enable row level security;
alter table public.promemoria enable row level security;
alter table public.chiavi_notifiche enable row level security;
revoke all on table public.dispositivi_notifiche from anon, authenticated;
revoke all on table public.promemoria from anon, authenticated;
revoke all on table public.chiavi_notifiche from anon, authenticated;

-- ---------- dall'app ----------

-- la chiave pubblica che il browser vuole per iscriversi alle notifiche (null finché la funzione Edge non l'ha creata)
create or replace function public.chiave_notifiche() returns text language sql security definer set search_path = public as $$
  select pubblica from public.chiavi_notifiche where id = 1;
$$;

-- questo dispositivo vuole le notifiche dell'account (al massimo 20 dispositivi: via i più vecchi)
create or replace function public.iscrivi_dispositivo_notifiche(p_endpoint text, p_p256dh text, p_auth text) returns void
language plpgsql security definer set search_path = public as $$
declare chi uuid := auth.uid();
begin
  if chi is null then raise exception 'serve un account'; end if;
  if p_endpoint is null or p_endpoint not like 'https://%' or length(p_endpoint) > 1000
     or length(coalesce(p_p256dh, '')) not between 20 and 200 or length(coalesce(p_auth, '')) not between 10 and 100 then
    raise exception 'iscrizione non valida';
  end if;
  insert into public.dispositivi_notifiche (endpoint, utente, p256dh, auth, aggiornato)
  values (p_endpoint, chi, p_p256dh, p_auth, now())
  on conflict (endpoint) do update set utente = chi, p256dh = excluded.p256dh, auth = excluded.auth, aggiornato = now();
  delete from public.dispositivi_notifiche where utente = chi and endpoint in (
    select endpoint from public.dispositivi_notifiche where utente = chi order by aggiornato desc offset 20);
end; $$;

create or replace function public.togli_dispositivo_notifiche(p_endpoint text) returns void
language sql security definer set search_path = public as $$
  delete from public.dispositivi_notifiche where endpoint = p_endpoint and utente = auth.uid();
$$;

-- quanti dispositivi dell'account ricevono le notifiche
create or replace function public.dispositivi_notifiche_miei() returns integer language sql security definer set search_path = public as $$
  select count(*)::integer from public.dispositivi_notifiche where utente = auth.uid();
$$;

-- l'elenco completo dei promemoria futuri dell'account, ricalcolato dall'app:
-- [{chiave, quando (ISO), titolo, testo}]. Quelli che non ci sono più si tolgono;
-- uno già mandato resta mandato, a meno che non sia cambiata l'ora.
create or replace function public.salva_miei_promemoria(p_lista jsonb) returns integer
language plpgsql security definer set search_path = public as $$
declare chi uuid := auth.uid(); voce jsonb; quante integer := 0;
begin
  if chi is null then raise exception 'serve un account'; end if;
  if p_lista is null or jsonb_typeof(p_lista) <> 'array' or jsonb_array_length(p_lista) > 500 then
    raise exception 'elenco non valido';
  end if;
  for voce in select value from jsonb_array_elements(p_lista) loop
    if coalesce(voce->>'chiave', '') = '' or coalesce(voce->>'quando', '') = '' or coalesce(voce->>'titolo', '') = '' then
      raise exception 'promemoria non valido';
    end if;
  end loop;
  delete from public.promemoria
  where utente = chi and chiave not like 'prova-%'
    and chiave not in (select value->>'chiave' from jsonb_array_elements(p_lista));
  for voce in select value from jsonb_array_elements(p_lista) loop
    insert into public.promemoria (utente, chiave, quando, titolo, testo)
    values (chi, left(voce->>'chiave', 120), (voce->>'quando')::timestamptz, left(voce->>'titolo', 200), left(coalesce(voce->>'testo', ''), 300))
    on conflict (utente, chiave) do update set
      titolo = excluded.titolo,
      testo = excluded.testo,
      inviato = case when public.promemoria.quando = excluded.quando then public.promemoria.inviato else null end,
      quando = excluded.quando;
    quante := quante + 1;
  end loop;
  return quante;
end; $$;

-- una notifica di prova, subito (al massimo una al minuto)
create or replace function public.prova_notifica(p_titolo text, p_testo text) returns void
language plpgsql security definer set search_path = public as $$
declare chi uuid := auth.uid();
begin
  if chi is null then raise exception 'serve un account'; end if;
  if exists (select 1 from public.promemoria where utente = chi and chiave like 'prova-%' and quando > now() - interval '1 minute') then
    raise exception 'aspetta un minuto';
  end if;
  delete from public.promemoria where utente = chi and chiave like 'prova-%';
  insert into public.promemoria (utente, chiave, quando, titolo, testo)
  values (chi, 'prova-' || floor(extract(epoch from now()))::bigint, now(), left(p_titolo, 200), left(coalesce(p_testo, ''), 300));
end; $$;

revoke all on function public.chiave_notifiche() from public;
revoke all on function public.iscrivi_dispositivo_notifiche(text, text, text) from public, anon;
revoke all on function public.togli_dispositivo_notifiche(text) from public, anon;
revoke all on function public.dispositivi_notifiche_miei() from public, anon;
revoke all on function public.salva_miei_promemoria(jsonb) from public, anon;
revoke all on function public.prova_notifica(text, text) from public, anon;
grant execute on function public.chiave_notifiche() to anon, authenticated;
grant execute on function public.iscrivi_dispositivo_notifiche(text, text, text) to authenticated;
grant execute on function public.togli_dispositivo_notifiche(text) to authenticated;
grant execute on function public.dispositivi_notifiche_miei() to authenticated;
grant execute on function public.salva_miei_promemoria(jsonb) to authenticated;
grant execute on function public.prova_notifica(text, text) to authenticated;

-- ---------- solo per la funzione Edge (chiave service_role) ----------

create or replace function public.chiavi_notifiche_server() returns table (pubblica text, privata jsonb)
language sql security definer set search_path = public as $$
  select c.pubblica, c.privata from public.chiavi_notifiche c where c.id = 1;
$$;

-- la prima volta: se due chiamate arrivano insieme vince la prima, l'altra rilegge
create or replace function public.salva_chiavi_notifiche(p_pubblica text, p_privata jsonb) returns void
language sql security definer set search_path = public as $$
  insert into public.chiavi_notifiche (id, pubblica, privata) values (1, p_pubblica, p_privata) on conflict (id) do nothing;
$$;

-- prende i promemoria arrivati all'ora giusta (al massimo 2 ore fa) e li segna come mandati prima di mandarli,
-- così due chiamate insieme non mandano la stessa notifica due volte. Una riga per ogni dispositivo.
create or replace function public.prendi_promemoria_da_mandare()
returns table (utente uuid, chiave text, titolo text, testo text, endpoint text, p256dh text, auth text)
language plpgsql security definer set search_path = public as $$
#variable_conflict use_column
begin
  delete from public.promemoria where quando < now() - interval '30 days';
  return query
  with presi as (
    update public.promemoria p set inviato = now()
    where p.inviato is null and p.quando <= now() and p.quando > now() - interval '2 hours'
    returning p.utente, p.chiave, p.titolo, p.testo
  )
  select presi.utente, presi.chiave, presi.titolo, presi.testo, d.endpoint, d.p256dh, d.auth
  from presi join public.dispositivi_notifiche d on d.utente = presi.utente;
end; $$;

-- un dispositivo che il servizio di notifiche non riconosce più (404/410): via
create or replace function public.togli_dispositivo_scaduto(p_endpoint text) returns void
language sql security definer set search_path = public as $$
  delete from public.dispositivi_notifiche where endpoint = p_endpoint;
$$;

revoke all on function public.chiavi_notifiche_server() from public, anon, authenticated;
revoke all on function public.salva_chiavi_notifiche(text, jsonb) from public, anon, authenticated;
revoke all on function public.prendi_promemoria_da_mandare() from public, anon, authenticated;
revoke all on function public.togli_dispositivo_scaduto(text) from public, anon, authenticated;
grant execute on function public.chiavi_notifiche_server() to service_role;
grant execute on function public.salva_chiavi_notifiche(text, jsonb) to service_role;
grant execute on function public.prendi_promemoria_da_mandare() to service_role;
grant execute on function public.togli_dispositivo_scaduto(text) to service_role;

-- ---------- ogni minuto: se c'è qualcosa da mandare, chiama la funzione Edge ----------
create extension if not exists pg_cron with schema pg_catalog;
create extension if not exists pg_net with schema extensions;

select cron.unschedule('notifiche') where exists (select 1 from cron.job where jobname = 'notifiche');
select cron.schedule('notifiche', '* * * * *', $cron$
  select net.http_post(
    url := 'https://zobgcgvczpglbhtqtukf.supabase.co/functions/v1/notifiche',
    headers := '{"Content-Type": "application/json"}'::jsonb,
    body := '{}'::jsonb,
    timeout_milliseconds := 20000
  )
  where exists (select 1 from public.promemoria where inviato is null and quando <= now() and quando > now() - interval '2 hours');
$cron$);
