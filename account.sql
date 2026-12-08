-- Account della «La mia università».
-- Va eseguito una volta nell'SQL Editor del progetto Supabase «universita».
--
-- Ogni utente (registrato con email e password o con Google) ha una riga sola:
-- il suo piano, con l'ora dell'ultima modifica. Le regole (RLS) fanno sì che
-- ognuno possa leggere e cambiare solo la propria riga.

create table if not exists piani_utenti (
  utente uuid primary key references auth.users (id) on delete cascade,
  dati jsonb not null,
  aggiornato bigint not null,
  modificato timestamptz not null default now()
);

alter table piani_utenti enable row level security;

drop policy if exists "leggo il mio piano" on piani_utenti;
drop policy if exists "creo il mio piano" on piani_utenti;
drop policy if exists "cambio il mio piano" on piani_utenti;
drop policy if exists "cancello il mio piano" on piani_utenti;
create policy "leggo il mio piano" on piani_utenti for select to authenticated using (auth.uid() = utente);
create policy "creo il mio piano" on piani_utenti for insert to authenticated with check (auth.uid() = utente);
create policy "cambio il mio piano" on piani_utenti for update to authenticated using (auth.uid() = utente) with check (auth.uid() = utente);
create policy "cancello il mio piano" on piani_utenti for delete to authenticated using (auth.uid() = utente);

revoke all on table piani_utenti from anon;
grant select, insert, update, delete on table piani_utenti to authenticated;

-- Il mio piano (null se non l'ho ancora salvato)
create or replace function leggi_mio_piano()
returns jsonb
language sql
security invoker
set search_path = public
as $$
  select jsonb_build_object('dati', dati, 'aggiornato', aggiornato)
  from piani_utenti
  where utente = auth.uid();
$$;

-- Salva il mio piano solo se è più nuovo di quello che c'è già;
-- se quello salvato è più nuovo lo restituisce, così l'app lo prende.
create or replace function salva_mio_piano(p_dati jsonb, p_aggiornato bigint)
returns jsonb
language plpgsql
security invoker
set search_path = public
as $$
declare
  io uuid := auth.uid();
  attuale piani_utenti;
begin
  if io is null then
    raise exception 'serve l''accesso';
  end if;
  if pg_column_size(p_dati) > 500000 then
    raise exception 'piano troppo grande';
  end if;

  select * into attuale from piani_utenti where utente = io for update;

  if not found then
    insert into piani_utenti (utente, dati, aggiornato) values (io, p_dati, p_aggiornato);
    return jsonb_build_object('salvato', true, 'aggiornato', p_aggiornato);
  end if;

  if p_aggiornato <= attuale.aggiornato then
    return jsonb_build_object('salvato', false, 'dati', attuale.dati, 'aggiornato', attuale.aggiornato);
  end if;

  update piani_utenti set dati = p_dati, aggiornato = p_aggiornato, modificato = now() where utente = io;
  return jsonb_build_object('salvato', true, 'aggiornato', p_aggiornato);
end;
$$;

-- Elimina il mio account e il mio piano (il piano se ne va con «on delete cascade»)
create or replace function elimina_mio_account()
returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  if auth.uid() is null then
    raise exception 'serve l''accesso';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;

-- Per la sveglia automatica: tiene acceso il progetto, non legge niente
create or replace function sveglia()
returns text
language sql
as $$
  select 'sveglio'::text;
$$;

revoke all on function leggi_mio_piano() from public, anon;
revoke all on function salva_mio_piano(jsonb, bigint) from public, anon;
revoke all on function elimina_mio_account() from public, anon;
grant execute on function leggi_mio_piano() to authenticated;
grant execute on function salva_mio_piano(jsonb, bigint) to authenticated;
grant execute on function elimina_mio_account() to authenticated;
grant execute on function sveglia() to anon, authenticated;
