-- Contatore anonimo delle visite (progetto Supabase «universita»).
-- Ogni dispositivo conta una volta al giorno: si salvano solo il giorno,
-- un codice casuale del dispositivo e se usa un account (sì/no).
-- Nessuno può leggere la tabella dall'app: la vede solo il proprietario
-- dal pannello di Supabase (SQL Editor → query privata «Visite»).

create table if not exists public.visite (
  giorno date not null,
  dispositivo text not null check (char_length(dispositivo) between 8 and 40),
  con_account boolean not null default false,
  prima_volta timestamptz not null default now(),
  primary key (giorno, dispositivo)
);
alter table public.visite enable row level security;
revoke all on table public.visite from anon, authenticated;

-- l'unica cosa che l'app può fare: segnare la visita di oggi
create or replace function public.conta_visita(p_dispositivo text, p_con_account boolean)
returns void language plpgsql security definer set search_path = public as $$
begin
  if p_dispositivo is null or char_length(p_dispositivo) < 8 or char_length(p_dispositivo) > 40 then
    return;
  end if;
  insert into public.visite (giorno, dispositivo, con_account)
  values ((now() at time zone 'Europe/Rome')::date, p_dispositivo, coalesce(p_con_account, false))
  on conflict (giorno, dispositivo) do update set con_account = public.visite.con_account or excluded.con_account;
end;
$$;
revoke all on function public.conta_visita(text, boolean) from public;
grant execute on function public.conta_visita(text, boolean) to anon, authenticated;

-- per leggerle (query «Visite» salvata nel SQL Editor):
-- select giorno::text as giorno, count(*) as visitatori, count(*) filter (where con_account) as con_account, count(*) filter (where not con_account) as senza_account
-- from public.visite group by giorno
-- union all
-- select 'in tutto', count(distinct dispositivo), count(distinct dispositivo) filter (where con_account), count(distinct dispositivo) filter (where not con_account)
-- from public.visite
-- order by giorno desc;
