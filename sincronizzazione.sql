-- Sincronizzazione del piano di studi tra PC e telefono.
-- Va eseguito una volta nell'SQL Editor di Supabase.
--
-- Ogni piano è salvato sotto un codice segreto di 16 lettere che crea l'app.
-- La tabella è chiusa: si legge e si scrive solo con le due funzioni qui sotto,
-- e solo conoscendo il codice. Chi ha il codice può leggere e cambiare quel piano.

create table if not exists piani (
  codice text primary key check (char_length(codice) between 16 and 64),
  dati jsonb not null,
  aggiornato bigint not null,
  creato timestamptz not null default now()
);

alter table piani enable row level security;
revoke all on table piani from anon, authenticated;

-- Legge il piano di un codice (null se il codice non esiste)
create or replace function leggi_piano(p_codice text)
returns jsonb
language sql
security definer
set search_path = public
as $$
  select jsonb_build_object('dati', dati, 'aggiornato', aggiornato)
  from piani
  where codice = p_codice;
$$;

-- Salva il piano solo se è più nuovo di quello che c'è già.
-- Se quello sul server è più nuovo, lo restituisce, così l'app lo prende.
create or replace function salva_piano(p_codice text, p_dati jsonb, p_aggiornato bigint)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  attuale piani;
begin
  if char_length(p_codice) < 16 or char_length(p_codice) > 64 then
    raise exception 'codice non valido';
  end if;
  if pg_column_size(p_dati) > 200000 then
    raise exception 'piano troppo grande';
  end if;

  select * into attuale from piani where codice = p_codice for update;

  if not found then
    insert into piani (codice, dati, aggiornato) values (p_codice, p_dati, p_aggiornato);
    return jsonb_build_object('salvato', true, 'aggiornato', p_aggiornato);
  end if;

  if p_aggiornato <= attuale.aggiornato then
    return jsonb_build_object('salvato', false, 'dati', attuale.dati, 'aggiornato', attuale.aggiornato);
  end if;

  update piani set dati = p_dati, aggiornato = p_aggiornato where codice = p_codice;
  return jsonb_build_object('salvato', true, 'aggiornato', p_aggiornato);
end;
$$;

revoke all on function leggi_piano(text) from public;
revoke all on function salva_piano(text, jsonb, bigint) from public;
grant execute on function leggi_piano(text) to anon;
grant execute on function salva_piano(text, jsonb, bigint) to anon;
