# Python CLI Automation Toolkit

A Python-based DevOps automation toolkit for log analysis, REST API monitoring, remote SSH operations, Docker management, automated testing, and scheduled health checks.

## Overview

This project provides a command-line toolkit for automating common system administration and DevOps tasks. It combines Python libraries and system tools to make routine operational checks repeatable, testable, and easier to maintain.

## Features

- YAML-based configuration with validation.
- Console and rotating-file logging.
- Apache-style access log parsing and statistics.
- Click command-line interface.
- Jinja2 HTML report generation.
- REST API checks with retry and timeout handling.
- Environment-based API token handling.
- Secure SSH automation using Paramiko and Fabric.
- Docker Engine management using Docker SDK and CLI.
- Container health checks and automatic recovery.
- Unit tests, CLI tests, and API integration tests.
- Cron-compatible healthcheck wrapper.
- Systemd service and recurring timer.

## Project Structure

```text
Lab_12_Python_CLI_Automation_Toolkit_Log_API_SSH_Docker/
├── bin/
│   └── opstool-healthcheck.sh
├── evidence/
│   ├── environment-setup.txt
│   ├── task-1-scaffold-config-logging.txt
│   ├── task-2-log-parser.txt
│   ├── task-3-click-jinja-report.txt
│   ├── task-4-rest-api.txt
│   ├── task-5-remote-ssh.txt
│   ├── task-6-docker-management.txt
│   ├── task-7-pytest.txt
│   └── task-8-cron-systemd.txt
├── scripts/
│   └── gen_logs.py
├── src/
│   └── opstool/
│       ├── api.py
│       ├── cli.py
│       ├── config.py
│       ├── dockerctl.py
│       ├── logparser.py
│       ├── logsetup.py
│       ├── remote.py
│       ├── report.py
│       └── templates/
│           └── report.html.j2
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_cli.py
│   └── test_logparser.py
├── config.yaml
├── pyproject.toml
└── requirements.lock
```

## Technology Stack

- Python 3.12
- Click
- PyYAML
- Requests and urllib3
- Jinja2
- Paramiko
- Fabric
- Docker SDK for Python
- pytest
- Bash
- Cron and systemd
- Docker Engine
- Ubuntu Linux

## Tasks Completed

### Task 1 — Project Setup, Configuration and Logging

- Created the Python project structure and virtual environment.
- Added pinned dependencies.
- Implemented YAML configuration loading and validation.
- Configured console and rotating-file logging.

### Task 2 — Log Parser

- Generated deterministic access log data.
- Implemented log parsing and malformed-line handling.
- Calculated status-code counts, error rates, top IP addresses, and paths.
- Added text and JSON summary output.

**Verification:** 1,000 valid records and 3 malformed records were processed.

### Task 3 — Click CLI and HTML Reports

- Implemented a Click-based command-line interface.
- Added configuration, log summary, and report commands.
- Created HTML reports using Jinja2.
- Added configurable error-rate threshold handling.

### Task 4 — REST API Automation

- Implemented HTTP endpoint checks.
- Added retry and timeout handling.
- Tested success, authentication, HTTP errors, and connection failures.
- Added summary reporting through an HTTP POST request.

### Task 5 — Remote SSH Automation

- Implemented SSH command execution with Paramiko.
- Added remote system facts collection with Fabric.
- Enforced SSH host-key verification.
- Tested successful commands, invalid paths, and incorrect credentials.
- Verified remote report upload.

### Task 6 — Docker Management

- Integrated Docker SDK and Docker CLI operations.
- Implemented container information and listing commands.
- Added managed web-container deployment.
- Implemented container log summaries.
- Added unhealthy-container detection and recovery.

### Task 7 — Automated Testing

- Added parser, CLI, and API integration tests.
- Tested empty input and malformed records.
- Added integration-test skip handling when HTTPBin is unavailable.

**Verification:** 15 tests passed in the final full test run.

### Task 8 — Scheduled Automation and Self-Healing

- Created an absolute-path Bash healthcheck wrapper.
- Tested execution in a restricted cron environment.
- Verified scheduled execution through cron.
- Created a systemd oneshot service and recurring timer.
- Verified service execution through the system journal.
- Stopped the managed Docker container and verified automatic recovery.

**Verification:** The scheduler successfully detected and restarted the stopped container.

## Installation

Use Python 3.12 or a compatible Python environment.

```bash
git clone https://github.com/abeerashah2009/DevSysops-Labs.git
cd DevSysops-Labs/Lab_12_Python_CLI_Automation_Toolkit_Log_API_SSH_Docker

python3 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip
pip install -e ".[dev]"
```

## Configuration

Review `config.yaml` and update the API endpoint, SSH target, Docker settings, and logging configuration for your environment.

Set API credentials through an environment variable rather than storing tokens in source code:

```bash
export OPSTOOL_API_TOKEN="your-token"
```

## CLI Examples

```bash
opstool --help
opstool --version

opstool config show
opstool logs summary
opstool logs summary --format json
opstool logs report --output reports/report.html

opstool api check --path /get
opstool api whoami

opstool docker info
opstool docker ps
opstool docker deploy-web
opstool docker logs-summary
opstool docker restart-unhealthy
```

Run the automated tests:

```bash
pytest -q
```

## Scheduled Healthcheck

Run the wrapper manually:

```bash
./bin/opstool-healthcheck.sh
```

The wrapper generates an HTML report, checks managed Docker containers, attempts recovery when required, and performs an API health check.

The systemd service and timer used during testing were:

- `opstool-health.service`
- `opstool-health.timer`

## Evidence

The `evidence/` directory contains terminal verification records for environment setup and Tasks 1–8, including test results, API checks, SSH verification, Docker recovery, cron execution, and systemd journal output.

## Security Practices

- Secrets are supplied through environment variables.
- SSH host keys are verified.
- Private keys and credentials are excluded from version control.
- Generated logs, reports, data, caches, and virtual environments are excluded from Git.
- Dependencies are pinned for reproducibility.

## Author

**Abeera Shah**

GitHub: [abeerashah2009](https://github.com/abeerashah2009)

## Project Status

Tasks 1–8 completed and verified in the Ubuntu lab environment. The repository contains the implementation, automated tests, configuration, and task evidence.
