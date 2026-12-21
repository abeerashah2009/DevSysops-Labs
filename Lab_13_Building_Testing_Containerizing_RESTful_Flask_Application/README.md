# Inventory REST API — Build, Test and Containerize

## Project Overview

A production-oriented inventory REST API built with Python 3.12, Flask and SQLite. The project demonstrates application factory design, database models, REST API development, input validation, HTML reporting, automated testing, Gunicorn deployment, Docker containerization and deployment troubleshooting.

The application supports creating, reading, updating and deleting inventory records, filtering by category, and generating an HTML stock report.

## Technology Stack

- Python 3.12
- Flask 3.0.3
- Flask-SQLAlchemy 3.1.1
- SQLAlchemy 2.0.31
- SQLite
- Jinja2
- pytest 8.2.2
- pytest-cov 5.0.0
- Gunicorn 22.0.0
- Docker
- Docker Compose

## Project Structure

```text
Lab_13_Building_Testing_Containerizing_RESTful_Flask_Application/
├── app/
│   ├── __init__.py
│   ├── commands.py
│   ├── extensions.py
│   ├── models.py
│   ├── routes.py
│   ├── views.py
│   └── templates/
│       ├── base.html
│       └── report.html
├── evidence/
│   ├── environment-setup.txt
│   ├── task-1-health-check.txt
│   ├── task-1-scaffold-factory.txt
│   ├── task-2-database-cli.txt
│   ├── task-3-rest-api.txt
│   ├── task-4-html-report.txt
│   ├── task-5-pytest-coverage.txt
│   ├── task-6-gunicorn.txt
│   ├── task-7-docker.txt
│   └── task-8-troubleshooting-release.txt
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── .dockerignore
├── .gitignore
├── config.py
├── Dockerfile
├── docker-entrypoint.sh
├── gunicorn.conf.py
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── wsgi.py
```

## Implementation Tasks

### Task 1 — Project Scaffold and Application Factory

- Created a Python virtual environment.
- Defined pinned runtime and development dependencies.
- Implemented the Flask application factory.
- Added application configuration and WSGI entry point.
- Implemented the API health endpoint.

### Task 2 — Database Model and CLI Commands

- Configured Flask-SQLAlchemy.
- Created the inventory `Item` model.
- Added database initialization and sample-data seeding commands.
- Made database seeding idempotent.
- Verified database creation and ORM queries.

CLI commands:

```bash
flask --app wsgi init-db
flask --app wsgi seed-db
```

### Task 3 — REST API

Implemented the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Application and database health |
| GET | `/api/items` | List inventory items |
| GET | `/api/items/<id>` | Retrieve one item |
| POST | `/api/items` | Create an item |
| PUT | `/api/items/<id>` | Update an item |
| DELETE | `/api/items/<id>` | Delete an item |

Additional API features:

- JSON request validation.
- Category filtering.
- Appropriate HTTP response codes.
- Duplicate-name conflict handling.
- JSON error responses.
- Application logging.

### Task 4 — HTML Inventory Report

- Implemented `/report`.
- Used Jinja2 template inheritance.
- Displayed inventory totals and low-stock items.
- Applied the configured low-stock threshold.
- Verified that Jinja2 autoescaping protects against HTML and script injection.

### Task 5 — Automated Testing

- Configured pytest and pytest-cov.
- Created isolated in-memory database fixtures.
- Tested health, CRUD operations, validation, conflicts and report rendering.
- Deliberately introduced a regression to verify that the tests detect failures.

Final test result:

```text
11 passed
```

Measured application coverage during the test run: 87%.

### Task 6 — Gunicorn Configuration

- Added an environment-driven Gunicorn configuration.
- Configured bind address, workers, access logs and error logs.
- Verified the production WSGI application.
- Tested environment-based version and stock-threshold settings.
- Verified graceful Gunicorn reload and shutdown.

### Task 7 — Docker Containerization

Created a Docker image with:

- Python 3.12 slim base image.
- Pinned runtime dependencies.
- Non-root application user (`UID 1000`).
- Docker entrypoint that initializes the database.
- Gunicorn as the application server.
- Container health check.
- Named volume for persistent SQLite storage.

Build and run:

```bash
docker build -t inventory-api:1.0.0 .

docker volume create inventory-data

docker run -d \
  --name inventory \
  -p 8080:8000 \
  -e APP_VERSION=1.0.0 \
  -v inventory-data:/app/instance \
  --restart unless-stopped \
  inventory-api:1.0.0
```

Check health:

```bash
curl http://127.0.0.1:8080/api/health
docker ps
docker logs inventory
```

Persistence was verified by removing and recreating the container while retaining the named volume. All six inventory records remained available.

The final container ran as the non-root `appuser` and reached `healthy`.

### Task 8 — Troubleshooting and Release Preparation

Completed three deployment troubleshooting drills:

1. **Port conflict:** identified Gunicorn listening on port 8000 and removed the conflicting process/container.
2. **Bind-mount permissions:** reproduced SQLite database access failure and fixed directory ownership for UID/GID 1000.
3. **Incorrect health check:** built a deliberately broken image, inspected Docker health logs, identified HTTP 404, and removed the broken artifacts.

Final test result:

```text
11 passed
```

Created the Docker image alias:

```bash
docker tag inventory-api:1.0.0 inventory-api:latest
```

## Configuration

The application supports environment-based configuration:

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Flask secret key |
| `DATABASE_URL` | SQLAlchemy database URI |
| `LOW_STOCK_THRESHOLD` | Low-stock report threshold |
| `LOG_LEVEL` | Application logging level |
| `APP_VERSION` | API version |
| `GUNICORN_BIND` | Gunicorn bind address |
| `GUNICORN_WORKERS` | Number of Gunicorn workers |
| `GUNICORN_ACCESS_LOG` | Access log destination |
| `GUNICORN_ERROR_LOG` | Error log destination |
| `GUNICORN_LOG_LEVEL` | Gunicorn log level |

## Running Tests Locally

Activate the virtual environment and install development requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

Run tests:

```bash
pytest -q
```

Run tests with coverage:

```bash
pytest --cov=app --cov-report=term-missing -q
```

## Evidence

The `evidence/` directory contains terminal verification records for the environment setup and Tasks 1–8, including:

- Application setup and health checks.
- Database and CLI verification.
- REST API tests.
- HTML report and escaping tests.
- pytest and coverage results.
- Gunicorn deployment.
- Docker build, health and persistence checks.
- Deployment troubleshooting results.

## Security and Repository Hygiene

- Runtime dependencies are pinned.
- The application runs as a non-root user in Docker.
- The database is stored separately from the container lifecycle.
- `.dockerignore` excludes development and generated files from the image build context.
- `.gitignore` excludes virtual environments, local databases, logs, coverage output, caches and secret files.
- Private keys, credentials and local environment files should never be committed.

## Project Outcome

Completed a Flask inventory service with database-backed REST endpoints, automated tests, HTML reporting, Gunicorn deployment, Docker health monitoring, persistent storage and practical deployment troubleshooting.

The project demonstrates an end-to-end Python application workflow, from development and testing to containerized deployment and operational verification.
