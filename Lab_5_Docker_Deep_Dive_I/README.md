# Lab 5: Docker Deep Dive I

## Lab Overview
End-to-end implementation of Docker Engine internals, layered image architecture, cgroup v2 resource isolation, hardened multi-stage builds, private registry workflows, custom bridge networking, persistent storage with container hardening, and production incident troubleshooting.

---

## Directory Structure
- `app/` — Northwind Flask/Gunicorn API source, multi-stage `Dockerfile`, and `.dockerignore`
- `backup/` — Persistent Redis volume backup archive (`redis-data.tgz`)
- `bin/` — Helper CLI utilities (`nw-hit`)
- `evidence/` — Complete command outputs and verification logs for Steps 0–2 and Tasks 1–8
- `layers/` — Image layer inspection artifacts and exported tarball (`layer-demo.tar`)
- `proxy/` — Read-only Nginx reverse proxy configuration (`X-Served-By: northwind-proxy`, `/proxy-info`)
- `troubleshoot/` — Incident drill script (`break-things.sh`) and root-cause analysis (`findings.md`)
- `validate.sh` — Automated lab verification suite (`37 passed, 0 failed`)

---

## Task-by-Task Engineering Notes

### Task 1: Docker Engine Architecture & Configuration
- **Pinned Engine:** Docker Server `27.5.1` installed with user added to the `docker` group.
- **Process Chain:** `docker` CLI -> `dockerd` -> `containerd` -> `containerd-shim-runc-v2` -> container PID 1 (`runc` exits after spawn).
- **Daemon Hardening (`/etc/docker/daemon.json`):**
  - `"live-restore": true` keeps running containers alive during `dockerd` restarts because the shim owns the container process.
  - `"log-driver": "json-file"` with `"max-size": "10m"` and `"max-file": "3"` prevents disk exhaustion.

### Task 2: Images, Layers & Copy-on-Write (CoW)
- Images consist of immutable, content-addressed `sha256` layers plus a JSON config.
- `layer-demo:1` shares the exact base layer digest with `alpine:3.20` (stored once on disk).
- Container writes happen in a thin per-container writable upper layer; file deletions create whiteout files without altering lower layers.
- Exported portable image archive to `layers/layer-demo.tar`.

### Task 3: Process Isolation & Cgroup v2 Limits
- Verified Linux namespaces (`pid`, `net`, `mnt`, `uts`, `ipc`) isolating container processes from the host.
- Enforced cgroup v2 limits on `limited`: `--memory 256m` (`268435456` bytes) and `--pids-limit 50`.
- Verified Out-Of-Memory killer behavior on `oom-test`: exceeding memory limit triggers `SIGKILL` (`ExitCode=137`, `OOMKilled=true`).

### Task 4: Hardened Multi-Stage Image Build
- Built `northwind/api:1.0.0` (`< 250 MB`) using a multi-stage `Dockerfile` and `.dockerignore` (excluding `.env` and local secrets).
- Ordered dependency installation (`requirements.txt`) before copying application code to maximize layer cache reuse.
- Configured non-root execution (`USER 10001` / `app`), exec-form `CMD` for clean `SIGTERM` handling, and native `HEALTHCHECK`.

### Task 5: Local Private Registry
- Deployed local registry on `localhost:5000` (`registry-data` volume).
- Tagged and pushed `northwind/api:1.0.0` and `1.1.0`; verified only modified layers were uploaded via `/v2/_catalog` and `/v2/northwind/api/tags/list`.

### Task 6: Docker Networking & Service Discovery
- Created custom bridge `northwind-net` (`172.30.0.0/24`) with embedded DNS (`127.0.0.11`).
- Configured network alias `api` across `api1` (`172.30.0.3`) and `api2` (`172.30.0.4`) for DNS round-robin discovery.
- Attached `toolbox` as a multi-homed container across `northwind-net` and `mgmt-net` (2 networks).

### Task 7: Persistent Storage & Runtime Hardening
- **Redis Persistence:** Mounted named volume `redis-data` at `/data` and archived backup to `backup/redis-data.tgz`.
- **Container Hardening (`api1` & `api2`):**
  - `--read-only` root filesystem (`ReadonlyRootfs=true`) with writable `tmpfs` at `/tmp`
  - `--cap-drop ALL` (`CapDrop=[ALL]`) and `no-new-privileges`
- **Reverse Proxy (`proxy`):** Mounted Nginx config read-only (`/etc/nginx/conf.d:ro`), exposed on `127.0.0.1:8080`, returning `X-Served-By: northwind-proxy` and `/proxy-info`.

### Task 8: Operations, Healthchecks & Incident Drill
- **Log Rotation:** Verified container `LogConfig` (`max-size: 10m`, `max-file: 3`).
- **Restart Policy (`crashy`):** Verified `--restart on-failure:3` performs 1 initial run + 3 restarts (`RestartCount=3`, `ExitCode=3`) with exponential backoff.
- **Liveness vs. Readiness:** Simulated Redis outage (`HTTP 503` at proxy) while `/health` remained `healthy`, demonstrating why liveness probes must be distinguished from dependency readiness.
- **Incident Drill Summary (`troubleshoot/findings.md`):**

| Container | Symptom | Root Cause | Resolution |
|-----------|---------|------------|------------|
| `nw-report` | `healthy`, but returns `HTTP 503` | `REDIS_HOST=redis-db` (`NXDOMAIN` on `northwind-net`) | Recreated with `-e REDIS_HOST=redis` |
| `nw-batch` | `Exited (137)` immediately | `OOMKilled=true` under `32m` limit for ~100MB workload | Raised limit to `--memory 256m --memory-swap 256m` |
| `nw-admin` | Stuck in `Created` state | Host port `127.0.0.1:8080` already bound by `proxy` | Published on free port `127.0.0.1:8082:8000` |
| `nw-worker` | Stuck in `Created` state | Command typo `gunicron` (`ExitCode=127`, not in `$PATH`) | Removed broken override to use default image `CMD` |

---

## Evidence Index
- `evidence/step-0-*.txt`, `step-1-*.txt`, `step-2-*.txt` — Host preparation, engine installation, and process hierarchy
- `evidence/task-1-*.txt` — Daemon config, socket/API, live-restore, and process chain verification
- `evidence/task-2-*.txt` — Layer sharing, digests/manifests, Copy-on-Write, and `save`/`load` tests
- `evidence/task-3-*.txt` — Namespaces, cgroup limits, and OOM enforcement logs
- `evidence/task-4-hardened-image.txt` — Non-root user, image size, `.env` exclusion, and healthcheck checks
- `evidence/task-5-private-registry.txt` — Registry catalog and multi-tag verification
- `evidence/task-6-docker-networking.txt` — Subnet, DNS alias resolution, and multi-homed network checks
- `evidence/task-7-storage-and-hardening.txt` — Redis volume, API hardening flags, proxy headers, and backup verification
- `evidence/task-8-operations.txt` — Restart count, OOM fix, and incident recovery checks
- `evidence/final-36-validation.txt` — Full automated validation (`37 passed, 0 failed`)
