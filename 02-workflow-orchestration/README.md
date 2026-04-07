# Module 2: Workflow Orchestration

I am at step 2.2: Getting Started with Kestra.

## What belongs here now

- `docker-compose.yml`: Kestra setup for Module 2. It includes Postgres/pgAdmin for the taxi database, Kestra's own Postgres database, and the Kestra server.
- `flows/`: Empty for now. This is where Kestra flow YAML files will go when I reach the coding/import parts of Module 2.

I start Kestra from this folder:

```bash
cd 02-workflow-orchestration
docker compose up -d
```

Open Kestra at:

```text
http://localhost:8080
```

Default login from the course compose file:

```text
username: admin@kestra.io
password: Admin1234!
```

Stop it with:

```bash
docker compose down
```

## What will come later in Module 2

- `flows/01_hello_world.yaml`: first Kestra concepts flow.
- `flows/02_python.yaml`: Python execution from Kestra.
- Later flows for loading taxi data into local Postgres.
- Later GCP flows for GCS and BigQuery, using credentials from the top-level `keys/` folder or values pasted into Kestra's KV store.

I will not copy Module 1 notebooks, `ingest_data.py`, or Terraform files here unless a later lesson specifically asks for them.
