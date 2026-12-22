# Vagrant I: Reproducible Multi-Machine Development Environments with Docker Provider

## Overview

This lab demonstrates how to build reproducible development environments using Vagrant and Docker. It covers base image creation, local box versioning, provisioning, parameterised configuration, multi-machine networking, lifecycle triggers, and troubleshooting.

## Environment

- OS: Ubuntu 24.04.5 LTS
- Vagrant: 2.4.9
- Provider: Docker
- Docker Engine: 29.9.0
- Architecture: x86_64
- Base box: `acme/ubuntu-ssh` version `1.0.0`
- Repository: `DevSysops-Labs`

## Lab Tasks

### Task 1 — Install and Configure Vagrant and Docker

- Installed Docker Engine and Vagrant.
- Configured Docker access for the Ubuntu user.
- Configured Vagrant to use the Docker provider.
- Verified the installed versions and Docker connectivity.

Evidence: `evidence/task-1-install-configure.txt`

### Task 2 — Build a Custom SSH Base Image

- Created a custom Ubuntu 24.04 Docker image.
- Configured the Vagrant user, SSH access, and required packages.
- Built the `acme/ubuntu-ssh:1.0.0` image.
- Tested Vagrant machine creation, SSH access, halt, restart, and destroy.

Evidence: `evidence/task-2-base-image-lifecycle.txt`

### Task 3 — Create and Install a Versioned Local Box

- Packaged the custom Docker image as a local Vagrant box.
- Created box metadata and a catalog.
- Added the local `acme/ubuntu-ssh` version `1.0.0` box.
- Tested the box in a separate Vagrant project.

Evidence: `evidence/task-3-versioned-local-box.txt`

### Task 4 — Provision a Single Web Server

- Created an Nginx web environment.
- Configured the web content and Nginx settings.
- Added shell provisioners for installation and configuration.
- Tested the web service, health endpoint, and custom response header.
- Verified provisioning after restart.

Evidence: `evidence/task-4-single-web-provisioning.txt`

### Task 5 — Parameterise the Vagrantfile

- Added external YAML configuration.
- Configured environment name, web port, and site directory.
- Added validation for environment names and port ranges.
- Tested valid and invalid configurations.
- Verified the staging site through host port `8081`.

Evidence: `evidence/task-5-parameterised-vagrantfile.txt`

### Task 6 — Build a Multi-Machine Environment

Created three connected Docker-backed Vagrant machines:

| Machine | Private IP | Service |
|---|---|---|
| cache | 172.28.10.12 | Redis |
| api | 172.28.10.11 | Python HTTP API |
| web | 172.28.10.10 | Nginx |

- Configured private networking and hostname resolution.
- Deployed a Python API connected to Redis.
- Configured Nginx as a reverse proxy.
- Exposed the web service on host port `8090`.
- Verified the home page, API health endpoint, and Redis-backed hit counter.

Evidence: `multi-machine/evidence/task-6-multi-machine.txt`

### Task 7 — Triggers and Targeted Multi-Machine Operations

- Created a host-side smoke test script.
- Configured a post-up trigger for the web machine.
- Configured a Redis snapshot trigger before cache halt or destroy.
- Tested targeted operations on the API and cache machines.
- Verified Redis data persistence after restart.
- Updated the API to version `1.1`.
- Confirmed the Redis snapshot file and successful API health response.

Evidence: `multi-machine/evidence/task-7-triggers-operations.txt`

### Task 8 — Troubleshooting Drills

Practised diagnosing and recovering from common failures:

1. Invalid Vagrantfile syntax and semantic provisioner errors.
2. Redis failure causing API HTTP 503, followed by cache recovery.
3. Container deletion outside Vagrant and machine reconstruction.
4. Host port `8090` collision and recovery.
5. Vagrant debug logging to inspect provider activity.

Verified the recovered API, machine status, port availability, and smoke-test results.

Evidence: `multi-machine/evidence/task-8-troubleshooting.txt`

## Project Structure

```text
Lab_15_Vagrant_I_Reproducible_Multi_Machine_Development_Environments_with_Docker_Provider/
├── base-image/
│   └── Dockerfile
├── boxes/
│   ├── catalog.json
│   └── acme-ubuntu-ssh-1.0.0.box
├── hello/
├── web-single/
│   ├── Vagrantfile
│   ├── settings.yaml
│   ├── bad-settings.yaml
│   ├── site/
│   ├── files/
│   ├── scripts/
│   └── evidence/
├── multi-machine/
│   ├── Vagrantfile
│   ├── app/
│   ├── web/
│   ├── scripts/
│   ├── logs/
│   └── evidence/
└── evidence/
    ├── environment-setup.txt
    ├── task-1-install-configure.txt
    ├── task-2-base-image-lifecycle.txt
    ├── task-3-versioned-local-box.txt
    ├── task-4-single-web-provisioning.txt
    └── task-5-parameterised-vagrantfile.txt
```

## Key Commands

Validate a Vagrantfile:

```bash
vagrant validate
```

Check machine status:

```bash
vagrant status
```

Start the multi-machine environment:

```bash
vagrant up
```

Run a specific provisioner:

```bash
vagrant provision api --provision-with start
```

Check the API:

```bash
curl http://127.0.0.1:8090/api/health
curl http://127.0.0.1:8090/api/hits
```

View smoke-test history:

```bash
cat logs/smoke.log
```

## Key Learnings

- Vagrant provides a consistent workflow for managing development environments.
- Docker can be used as a Vagrant provider without a traditional hypervisor.
- Versioned boxes and checksums support reproducible builds.
- Provisioners should be idempotent and separated by responsibility.
- YAML configuration makes Vagrantfiles easier to maintain.
- Multi-machine networking enables communication between independent services.
- Lifecycle triggers automate health checks and data protection.
- Troubleshooting should proceed layer by layer: Vagrant, Docker, networking, and application services.
- Machine state should be reconciled when containers are changed outside Vagrant.

## Completion

Tasks 1–8 completed with supporting terminal evidence files.

The multi-machine stack includes a Redis cache, Python API version `1.1`, and Nginx web tier. The single-web staging environment and multi-machine environment were verified during the lab.

**Note:** The optional box version `1.1.0` challenge extension is not included in the completed task claims.
