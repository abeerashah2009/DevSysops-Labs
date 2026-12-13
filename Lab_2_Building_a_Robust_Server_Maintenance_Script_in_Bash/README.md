# Building a Robust Server Maintenance Script in Bash

## 1. Project Overview

This project is about building a robust and reliable server maintenance tool using Bash scripting.

The script replaces fragile cleanup scripts with a modular maintenance solution that provides safe execution, configuration management, logging, error handling, automated backups, health checks, testing, and cron scheduling.

## 2. Project Objectives

- Use Bash strict mode (`set -Eeuo pipefail`).
- Implement reusable functions and libraries.
- Handle errors using traps.
- Parse configuration files safely without using `source`.
- Support command-line arguments using `getopts`.
- Implement dry-run functionality.
- Rotate and compress application logs.
- Create verified backups using SHA-256 checksums.
- Prevent multiple instances using `flock`.
- Perform system health checks.
- Test scripts using Bats.
- Check scripts using ShellCheck.
- Automate maintenance using cron.

## 3. Project Structure

```text
maint-lab/
├── bin/
│   ├── maint.sh
│   └── install-cron.sh
├── lib/
│   ├── common.sh
│   ├── config.sh
│   ├── rotate.sh
│   ├── backup.sh
│   ├── lock.sh
│   └── health.sh
├── etc/
│   └── maint.conf
├── tests/
│   └── maint.bats
├── setup/
│   └── gen-data.sh
├── srv/
├── var/
│   ├── backups/
│   ├── log/
│   └── run/
└── evidence/
```

## 4. Project Tasks

### Task 1: Strict Mode and Logging Library
- Enabled Bash strict mode.
- Created common.sh.
- Implemented logging functions.
- Implemented error handling using ERR trap.
- Added reusable helper functions.

### Task 2: Command-Line Interface
- Implemented getopts.
- Added rotate, backup, health, and all actions.
- Added help and version options.
- Implemented meaningful exit codes.

### Task 3: Configuration Management
- Created maint.conf.
- Implemented a safe configuration parser.
- Validated configuration values.
- Prevented configuration code execution.
- Added integer and path validation.

### Task 4: Log Rotation
- Used awk to summarize application logs.
- Used find to locate large log files.
- Compressed logs using gzip.
- Implemented archive retention.
- Added dry-run support.

### Task 5: Backup and Locking
- Created tar.gz backups.
- Verified archives using SHA-256 checksums.
- Implemented backup retention.
- Added temporary directory cleanup.
- Prevented concurrent execution using flock.

### Task 6: System Health Checks
- Checked systemd services.
- Checked HTTP endpoint availability.
- Checked disk usage.
- Counted journal error entries.
- Implemented health failure reporting.

### Task 7: Automated Testing
- Created Bats test suite.
- Tested command-line arguments.
- Tested configuration validation.
- Tested backup and rotation functionality.
- Tested locking and health failures.
- Checked scripts using ShellCheck.

### Task 8: Cron Automation
- Created an idempotent cron installer.
- Configured scheduled maintenance.
- Tested cron execution.
- Tested cron environment variables.
- Verified failure handling and journal logging.

## 5. Available Actions

| Action | Description |
|---|---|
| rotate | Summarize, compress, and prune application logs |
| backup | Create and verify backups |
| health | Check system health |
| all | Run all maintenance actions |

## 6. Usage

Display help:

```bash
./bin/maint.sh -h
```

Display version:

```bash
./bin/maint.sh -V
```

Run log rotation:

```bash
./bin/maint.sh rotate
```

Run backup:

```bash
./bin/maint.sh backup
```

Run health checks:

```bash
./bin/maint.sh health
```

Run all actions:

```bash
./bin/maint.sh all
```

Run in dry-run mode:

```bash
./bin/maint.sh -n all
```

Run with verbose output:

```bash
./bin/maint.sh -v all
```

## 7. Testing and Validation

Run Bats tests:

```bash
bats --tap tests
```

Run ShellCheck:

```bash
shellcheck bin/*.sh lib/*.sh setup/*.sh
```

## 8. Cron Scheduling

Install the maintenance job:

```bash
./bin/install-cron.sh '30 2 * * *'
```

View cron jobs:

```bash
crontab -l
```

Remove the maintenance cron job:

```bash
./bin/install-cron.sh --remove
```

## 9. Logging and Backup Locations

- Application logs: `srv/app/logs/`
- Backup files: `var/backups/`
- Maintenance logs: `var/log/`
- Lock files: `var/run/`
- Test evidence: `evidence/`

## 10. Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | Success |
| 1 | General error |
| 2 | Usage error |
| 3 | Configuration error |
| 4 | Lock error |
| 5 | Missing dependency |
| 10 | Health check failure |

## 11. Tools and Technologies

- Ubuntu Linux 24.04
- Bash 5.2
- ShellCheck
- Bats-core 1.10.0
- Cron
- systemd
- awk
- find
- gzip
- tar
- sha256sum
- flock
- curl
- Git and GitHub

## 12. Conclusion

This project demonstrates how to build a robust, modular, and automated server maintenance solution using Bash.

It combines safe scripting practices, configuration validation, logging, error handling, backup verification, system health monitoring, automated testing, and cron scheduling.
