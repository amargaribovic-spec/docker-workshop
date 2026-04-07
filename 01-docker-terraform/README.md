# Module 1: Docker and Terraform

This folder keeps the work from Module 1 together.

- `pipeline/`: Docker, Postgres/pgAdmin compose file, Python ingestion scripts, and notebooks from the containerization part.
- `terraform/`: Terraform files and local Terraform state from the root workspace.
- `terraform-course-files/`: Extra Terraform examples I downloaded while following the course.

I use the compose file in `pipeline/` when I want to run only the Module 1 Postgres/pgAdmin setup:

```bash
cd 01-docker-terraform/pipeline
docker compose up -d
```

For Module 2, I use the separate compose file in `../02-workflow-orchestration/` instead.
