Files here run in alphabetical order on the FIRST start of an empty Postgres volume.

- `00_create_postgres_role.sql`: creates the `postgres` role that owns the objects in the Pagila dump
- `00_pagila_schema.sql`, `01_pagila_data.sql`: download them in **S0-T03** (not committed if large)
- `90_readonly_role.sql`: write it in **S2-T02**

To re-run them: `docker compose down -v` (this deletes the volume and its data).
