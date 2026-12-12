
# Ansible I — Automating a Two-Tier Web Platform

## Project Overview

This project demonstrates infrastructure automation using Ansible. It provisions and manages a two-tier web platform with two Nginx web servers and one Redis cache server.

The lab covers inventory management, configuration management, Ansible variables, Jinja2 templates, reusable roles, Ansible Vault, orchestration, rolling deployments, drift detection, and failure handling.

## Architecture

| Node | Role | Services |
|---|---|---|
| web1 | Web server | Nginx |
| web2 | Web server | Nginx |
| db1 | Cache server | Redis |

### Network Configuration

| Node | SSH Port | HTTP Port |
|---|---:|---:|
| web1 | 2221 | 8081 |
| web2 | 2222 | 8082 |
| db1 | 2223 | — |

- Web servers communicate with Redis on port 6379.
- Ansible manages the nodes through SSH.
- Docker containers provide the lab environment.

## Technologies Used

- Ubuntu Linux
- Ansible Core 2.15.13
- Python 3
- Docker
- Nginx
- Redis
- YAML
- Jinja2
- Ansible Vault
- Git and GitHub

## Project Structure

```text
Lab_1_Ansible_I_/
├── ansible.cfg
├── site.yml
├── inventory/
│   ├── hosts.yml
│   └── group_vars/
│       ├── all/
│       │   ├── main.yml
│       │   └── vault.yml
│       └── web.yml
├── playbooks/
│   ├── bootstrap.yml
│   ├── baseline.yml
│   ├── vars_demo.yml
│   ├── web.yml
│   └── templates/
│       ├── motd.j2
│       ├── site.conf.j2
│       └── index.html.j2
├── roles/
│   ├── common/
│   ├── redis/
│   └── webserver/
└── evidence/
    ├── task1_project_inventory.txt
    ├── task2_bootstrap_adhoc.txt
    ├── task3_baseline.txt
    ├── task4_variables.txt
    ├── task5_web_tier.txt
    ├── task6_roles.txt
    ├── task7_vault_redis.txt
    └── task8_orchestration.txt
```

## Tasks Completed

### Task 1 — Project Setup and Inventory

- Created the Ansible project structure.
- Configured `ansible.cfg`.
- Created YAML inventory for web and database groups.
- Configured SSH connection settings.
- Verified inventory structure.

### Task 2 — Bootstrap and Connectivity

- Created a bootstrap playbook.
- Installed Python and Python APT support where required.
- Verified connectivity using Ansible ping.
- Checked Python availability on all nodes.

### Task 3 — Baseline Configuration

- Installed common Linux packages.
- Created the devops group.
- Created Alice and Bob user accounts.
- Configured sudoers safely.
- Deployed a custom MOTD using a Jinja2 template.
- Repeated deployment to check idempotence.

### Task 4 — Variables and Facts

- Configured inventory group variables.
- Configured host-specific variables.
- Demonstrated variable precedence.
- Used Ansible facts.
- Verified variable values with assertions.
- Tested extra-variable overrides.

### Task 5 — Web Tier Deployment

- Installed Nginx on web1 and web2.
- Created the application web root.
- Deployed Nginx configuration using Jinja2.
- Deployed dynamic HTML pages.
- Configured handlers for Nginx validation and reload.
- Verified both websites and health endpoints.

### Task 6 — Reusable Ansible Roles

Created reusable roles:

- `common`
- `webserver`

Configured role defaults, tasks, handlers, and templates.

- Refactored the main deployment playbook.
- Validated playbook syntax.
- Deployed the application through reusable roles.
- Verified both web servers.

### Task 7 — Ansible Vault and Redis

- Created a protected Vault password file.
- Encrypted the Redis password using Ansible Vault.
- Configured Redis on db1.
- Created a reusable Redis role.
- Configured Redis authentication.
- Deployed protected application environment files to both web servers.
- Set environment file permissions to `0640`.
- Verified authenticated Redis connectivity from web1 and web2.
- Verified unauthenticated access was rejected.
- Confirmed the Redis password was not stored in plaintext in the Vault file.

### Task 8 — Orchestration and Rolling Deployment

- Configured bootstrap with the `always` tag.
- Added tags for common, Redis, and web roles.
- Configured rolling deployment with `serial: 1`.
- Simulated configuration drift on web2.
- Detected drift using Ansible check mode and diff.
- Restored the correct web configuration.
- Deployed release version `1.1.0` sequentially.
- Tested invalid Nginx configuration.
- Verified configuration validation prevented an invalid reload.
- Confirmed web2 remained untouched during the web1 failure.
- Restored valid configuration and verified both web servers.

## Application Verification

### Web Servers

Both web servers serve the application successfully.

| Check | web1 | web2 |
|---|---|---|
| Nginx | Passed | Passed |
| HTTP health endpoint | Passed | Passed |
| Application release | 1.1.0 | 1.1.0 |
| Redis backend | db1:6379 | db1:6379 |

### Redis

- Redis service deployed on db1.
- Redis authentication enabled.
- Authenticated connection from web1: PONG.
- Authenticated connection from web2: PONG.
- Unauthenticated access rejected with `NOAUTH`.

## Security Practices

- Redis credentials encrypted using Ansible Vault.
- Vault password stored outside the Git repository.
- Vault password file protected with restricted permissions.
- Application environment files deployed with root ownership and `0640` permissions.
- Secret-bearing Ansible tasks use `no_log`.
- Private SSH keys and credentials must not be committed to GitHub.

## Validation and Testing

The following checks were performed:

- Ansible playbook syntax validation.
- Inventory and connectivity checks.
- Bootstrap verification.
- Configuration deployment checks.
- Nginx configuration validation.
- HTTP health endpoint checks.
- Redis authentication tests.
- Ansible check mode and diff.
- Rolling deployment verification.
- Failure recovery verification.
- Repeated deployment checks.

The web tier completed its final repeated deployment with zero changes on both web servers. The Redis service task reported a change during the final full deployment and requires separate idempotence investigation.

## Evidence

Task evidence is stored in the `evidence/` directory.

Each evidence file records the relevant commands, results, and verification for its task.

## Deployment Commands

Validate the main playbook:

```bash
ansible-playbook site.yml --syntax-check
```

List inventory:

```bash
ansible-inventory --list
```

Check connectivity:

```bash
ansible all -m ping
```

Deploy the complete platform:

```bash
ansible-playbook site.yml
```

Check available tags:

```bash
ansible-playbook site.yml --list-tags
```

Check web configuration without applying changes:

```bash
ansible-playbook site.yml --tags web --check --diff
```

## Conclusion

This lab demonstrates the automation of a two-tier web platform using Ansible.

It covers inventory management, reusable roles, configuration templates, secure secret management, Redis integration, rolling deployments, drift detection, and failure recovery.

The final application was verified on both web servers, with Redis authentication working from both web nodes.
