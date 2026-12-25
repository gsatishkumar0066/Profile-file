# TaskFlow API

A lightweight, RESTful task and project management API built with Python and SQLite. It requires zero third-party packages to run locally, includes unit tests with GitHub Actions CI, and ships with a Dockerfile for containerized deployment.

## Features

- Full CRUD endpoints for tasks (`/tasks`, `/tasks/{id}`)
- Query filtering by `status`, `priority`, and full-text search (`q`)
- Real-time aggregation endpoint (`/stats`) and health check (`/health`)
- Input validation with clear `400` / `404` JSON error responses
- Automated unit test suite and GitHub Actions workflow

## Quick Start

```bash
python3 -m app.server
```

By default the server listens on `http://127.0.0.1:8000`. Configure via environment variables:

- `TASKFLOW_HOST` (default: `127.0.0.1`)
- `TASKFLOW_PORT` (default: `8000`)
- `TASKFLOW_DB` (default: `taskflow.db`)

## Example Requests

```bash
# Create a task
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Add rate limiting","priority":"high","status":"todo"}'

# List high-priority tasks
curl "http://127.0.0.1:8000/tasks?priority=high"

# Check summary statistics
curl http://127.0.0.1:8000/stats
```

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

## Docker

```bash
docker build -t taskflow-api .
docker run -p 8000:8000 -e TASKFLOW_HOST=0.0.0.0 taskflow-api
```
