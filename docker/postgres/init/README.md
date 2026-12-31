Files here run in alphabetical order on the FIRST start of an empty Postgres volume.

- `00_create_postgres_role.sql`: creates the `postgres` role that owns the objects in the Pagila dump
- `00_pagila_schema.sql`, `01_pagila_data.sql`: download them in **S0-T03** (not committed if large)
- `90_readonly_role.sql`: creates `t2q_reader`, the read-only user the app connects as (password: `T2Q_READER_PASSWORD`)

To run `90_readonly_role.sql` on a database that already exists (PowerShell):

```powershell
docker compose exec db sh -c 'psql -U $POSTGRES_USER -d $POSTGRES_DB -f /docker-entrypoint-initdb.d/90_readonly_role.sql'
```

To re-run them all: `docker compose down -v` (this deletes the volume and its data).
