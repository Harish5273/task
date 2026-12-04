# Task Manager — Local Docker + CI Starter

This starter has exactly two frontend templates:
- `templates/index.html`: list/read tasks, with edit and delete actions.
- `templates/task_form.html`: add and edit tasks.

## Requirements
- Ubuntu
- Docker Engine
- Docker Compose plugin

## Run locally
```bash
docker compose up -d --build
docker compose ps
```
Open http://localhost:5000

## Logs and stop
```bash
docker compose logs -f web
docker compose down
```

Task data is stored in the named `postgres_data` volume. To intentionally delete the database and all task data:
```bash
docker compose down -v
```

## Routes
- `GET /` or `/tasks` — dashboard
- `GET, POST /tasks/new` — add task
- `GET, POST /tasks/edit/<id>` — edit task
- `POST /tasks/delete/<id>` — delete task
- `GET /health` — health check

## Important
This is a clean local starter implementation. Back up your existing repository before replacing files.
The database credentials in Compose are for local development only; change them before exposing this application outside your machine.
