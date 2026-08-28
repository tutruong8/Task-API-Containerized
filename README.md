# Task API

A REST API for Flyrank AI Internship, with the purpose of managing a task to-do list, built with [FastAPI](https://fastapi.tiangolo.com/). It is a followup to https://github.com/tutruong8/Task-API where now each task is in a local database using SQlite.

## Database
[SQLite](https://sqlite.org/) was chosen because it didn't require a seperate install or a server, the database is in a file called tasks.db which doesn't require much setup along with making sure the data survives upon restart. 

![Database in DB Browser](docs/DBBrowser.png)

**Example query** (ran by hand in the Execute SQL tab in DB Browser):
UPDATE tasks SET done WHERE id = 1;

## Install
Uses [`uv`](https://docs.astral.sh/uv/) for dependency management.

```bash
cd "project"
uv sync
```

## Run

```bash
uv run fastapi dev main.py
```
The API is accessible at `http://localhost:8000`, with interactive Swagger document at `http://localhost:8000/docs`.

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
