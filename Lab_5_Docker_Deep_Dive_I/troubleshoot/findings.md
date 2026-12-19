
| Container | Symptom | Evidence (command + key output) | Root cause | Fix |
|-----------|---------|----------------------------------|------------|-----|
| nw-report | Up (healthy), but returns HTTP 503 on `/` | `nw-hit nw-report` -> `503`; `nslookup redis-db` -> `NXDOMAIN` | Wrong service name (`REDIS_HOST=redis-db` instead of `redis`); liveness check hides dependency failure | Recreate with `-e REDIS_HOST=redis` |
| nw-batch | Exited (137) immediately | `docker inspect` -> `exit=137 oom=true`, empty logs | Memory limit (32MB) too low for ~100MB allocation (OOMKilled) | Increase `--memory 256m --memory-swap 256m` |
| nw-admin | Stuck in `Created` state | `docker inspect` -> `Bind for 127.0.0.1:8080 failed: port is already allocated` | Host port `8080` already occupied by `proxy` container | Map to an available host port (`-p 127.0.0.1:8082:8000`) |
| nw-worker | Stuck in `Created` state | `docker inspect` -> `exit=127`, `exec: "gunicron": executable file not found in $PATH` | Typo in overridden CMD (`gunicron` instead of `gunicorn`) | Remove broken CMD override and use image default |
