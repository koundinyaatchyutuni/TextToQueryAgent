-- Creates t2q_reader, the only user the app connects as. It can read and nothing else.
-- Safe to run again: it updates the role if it already exists.
\set ON_ERROR_STOP on
\getenv reader_password T2Q_READER_PASSWORD

SELECT 'CREATE ROLE t2q_reader'
WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 't2q_reader') \gexec

ALTER ROLE t2q_reader WITH LOGIN PASSWORD :'reader_password'
    NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS;

-- Reading only: tables, views and materialized views, including ones added later.
SELECT format('GRANT CONNECT ON DATABASE %I TO t2q_reader', current_database()) \gexec
GRANT USAGE ON SCHEMA public TO t2q_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO t2q_reader;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO t2q_reader;
ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA public
    GRANT SELECT ON TABLES TO t2q_reader;

-- Postgres lets every user create temporary tables by default. Turn that off.
SELECT format('REVOKE TEMPORARY ON DATABASE %I FROM PUBLIC', current_database()) \gexec

-- The Pagila dump lets every user create tables in this schema. Turn that off too.
REVOKE CREATE ON SCHEMA public FROM PUBLIC;

-- SECURITY DEFINER functions run with their owner's rights, which would bypass this role.
SELECT format('REVOKE EXECUTE ON FUNCTION %s FROM PUBLIC', p.oid::regprocedure)
FROM pg_proc p
JOIN pg_namespace n ON n.oid = p.pronamespace
WHERE p.prosecdef AND n.nspname = 'public' \gexec

-- Extra safety. A session can change these settings, so the grants above are the real protection.
ALTER ROLE t2q_reader SET default_transaction_read_only = on;
ALTER ROLE t2q_reader SET statement_timeout = '5s';
ALTER ROLE t2q_reader SET lock_timeout = '2s';
ALTER ROLE t2q_reader SET idle_in_transaction_session_timeout = '30s';
