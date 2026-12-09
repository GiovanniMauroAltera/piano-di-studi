-- Assistente IA della Guida agli esami (progetto Supabase «universita»).
-- La funzione Edge «assistente» (supabase/functions/assistente/index.ts) chiama usa_domanda_ia()
-- con il token dell'utente: senza account non si può, e al massimo 25 domande al giorno.
-- La chiave di Gemini è il segreto GEMINI_API_KEY della funzione (Edge Functions → Secrets).
-- Nella funzione la verifica «JWT legacy» è spenta: il controllo dell'account lo fa usa_domanda_ia().

create table if not exists public.domande_ia (
  utente uuid not null references auth.users(id) on delete cascade,
  giorno date not null,
  quante integer not null default 0,
  primary key (utente, giorno)
);
alter table public.domande_ia enable row level security;
revoke all on table public.domande_ia from anon, authenticated;

create or replace function public.usa_domanda_ia() returns integer language plpgsql security definer set search_path = public as $$
declare chi uuid := auth.uid(); oggi date := (now() at time zone 'Europe/Rome')::date; fatte integer; limite constant integer := 25;
begin
  if chi is null then raise exception 'serve un account'; end if;
  select quante into fatte from public.domande_ia where utente = chi and giorno = oggi;
  if coalesce(fatte, 0) >= limite then raise exception 'limite giornaliero raggiunto'; end if;
  insert into public.domande_ia (utente, giorno, quante) values (chi, oggi, 1)
  on conflict (utente, giorno) do update set quante = public.domande_ia.quante + 1 returning quante into fatte;
  return limite - fatte;
end; $$;

create or replace function public.domande_ia_rimaste() returns integer language sql security definer set search_path = public as $$
  select 25 - coalesce((select quante from public.domande_ia where utente = auth.uid() and giorno = (now() at time zone 'Europe/Rome')::date), 0);
$$;

revoke all on function public.usa_domanda_ia() from public, anon;
revoke all on function public.domande_ia_rimaste() from public, anon;
grant execute on function public.usa_domanda_ia() to authenticated;
grant execute on function public.domande_ia_rimaste() to authenticated;
