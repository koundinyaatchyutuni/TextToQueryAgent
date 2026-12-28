-- The Pagila dump runs "ALTER ... OWNER TO postgres", but that role only exists
-- when POSTGRES_USER=postgres. Create it (without login) before the dump loads.
-- Runs first because init files execute in alphabetical order.
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'postgres') THEN
        CREATE ROLE postgres NOLOGIN;
    END IF;
END
$$;
