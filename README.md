# Task API

A REST API for Flyrank AI Internship, with the purpose of managing a task to-do list, built with [FastAPI](https://fastapi.tiangolo.com/). It is a followup to https://github.com/tutruong8/Task-API-with-Database where now each task is in a Postgres database in Docker, which can be started up with a single command.

## Database
Moved from SQLite to [PostgreSQL](https://www.postgresql.org/) running in [Docker](https://www.docker.com/), so the database runs as its own server instead of a single file. `docker compose up` (below) starts Postgres for you.

Look inside with `psql`, the SQL prompt built into the container:
```bash
docker compose exec db psql -U postgres -d tasks
```
![Postgres data](docs/Postgres%20data.png)

## Run everything with one command
The whole stack (API + Postgres) starts together with [Docker Compose](https://docs.docker.com/compose/).

```bash
cp .env.example .env
docker compose up
```
The API is accessible at `http://localhost:8000`, with the Swagger document at `http://localhost:8000/docs`.

### Config
Copy `.env.example` to `.env` and adjust if needed. Only variable: `DATABASE_URL`, a Postgres connection string. `.env` is git-ignored so that your real credidentials don't leak.

### Run locally without Docker (optional)
Uses [`uv`](https://docs.astral.sh/uv/) for dependency management.
```bash
uv sync
uv run fastapi dev main.py
```
Requires a Postgres instance reachable at the `DATABASE_URL` in your `.env` (e.g. `docker run --name taskdb -e POSTGRES_PASSWORD=dev -e POSTGRES_DB=tasks -p 5432:5432 -v taskdata:/var/lib/postgresql -d postgres`, with `DATABASE_URL` pointed at `localhost`, not `db`).

![Swagger UI](docs/SwaggerUI.png)

## Endpoints

| Method | Path | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/` | API metadata - Returns a JSON that describes the Task API  | 200 | — |
| GET | `/health` | Health check | 200 | — |
| GET | `/tasks` | List all tasks | 200 | — |
| GET | `/tasks/{id}` | Gets a task by id | 200 | 404 |
| POST | `/tasks` | Creates a task (`{"title": "..."}`) | 201 | 422 |
| PUT | `/tasks/{id}` | Updates a task's `title` (str) and/or `done` (bool) | 200 | 400, 404 |
| DELETE | `/tasks/{id}` | Deletes a task by id | 204 | 404 |

## Example

```
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'

HTTP/1.1 201 Created
date: Wed, 19 Aug 2026 22:20:46 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":3,"title":"Buy milk","done":false}
```
