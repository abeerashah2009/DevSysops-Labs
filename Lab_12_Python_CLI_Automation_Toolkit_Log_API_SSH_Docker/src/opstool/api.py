"""HTTP API automation: health checks, JSON posting, token auth."""
import logging
import os
import socket
import time
from pathlib import Path

import click
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from opstool import __version__, logparser

log = logging.getLogger(__name__)


def build_session(retries: int, backoff: float) -> requests.Session:
    retry = Retry(
        total=retries, connect=retries, read=retries, status=retries,
        backoff_factor=backoff,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET", "HEAD"}),
        raise_on_status=False,
    )
    session = requests.Session()
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    session.headers["User-Agent"] = f"opstool/{__version__}"
    return session


def check_endpoint(session: requests.Session, base_url: str, path: str, timeout: float) -> dict:
    url = base_url.rstrip("/") + path
    start = time.monotonic()
    try:
        resp = session.get(url, timeout=timeout)
        resp.raise_for_status()
        return {"path": path, "ok": True, "status": resp.status_code,
                "elapsed": round(time.monotonic() - start, 2), "error": None}
    except requests.HTTPError as exc:
        code = exc.response.status_code
        return {"path": path, "ok": False, "status": code,
                "elapsed": round(time.monotonic() - start, 2), "error": f"HTTP {code}"}
    except requests.RequestException as exc:
        log.debug("request to %s failed: %s", url, exc)
        return {"path": path, "ok": False, "status": None,
                "elapsed": round(time.monotonic() - start, 2), "error": type(exc).__name__}


@click.group("api")
def api_group():
    """Call and check HTTP APIs."""


@api_group.command("check")
@click.option("--path", "paths", multiple=True, default=("/get",), show_default=True)
@click.pass_context
def api_check(ctx, paths):
    a = ctx.obj["api"]
    session = build_session(a["retries"], a["backoff"])
    results = [check_endpoint(session, a["base_url"], p, a["timeout"]) for p in paths]
    click.echo(f"{'PATH':<20} {'RESULT':<7} {'STATUS':<7} {'ELAPSED':<8} ERROR")
    for r in results:
        click.echo(f"{r['path']:<20} {'OK' if r['ok'] else 'FAIL':<7} "
                   f"{str(r['status'] or '-'):<7} {r['elapsed']:<8.2f} {r['error'] or '-'}")
    failed = [r["path"] for r in results if not r["ok"]]
    if failed:
        log.warning("%d endpoint(s) failed: %s", len(failed), ", ".join(failed))
        ctx.exit(1)


@api_group.command("post-summary")
@click.argument("logfile", required=False, type=click.Path(dir_okay=False))
@click.pass_obj
def api_post_summary(cfg, logfile):
    a = cfg["api"]
    path = Path(logfile or cfg["logs"]["default_file"])
    if not path.is_file():
        raise click.ClickException(f"log file not found: {path}")
    summary = logparser.summarize(path.read_text(encoding="utf-8").splitlines(), cfg["logs"]["top"])
    session = build_session(a["retries"], a["backoff"])
    try:
        resp = session.post(a["base_url"].rstrip("/") + "/post",
                            json={"host": socket.gethostname(), "summary": summary},
                            timeout=a["timeout"])
        resp.raise_for_status()
    except requests.RequestException as exc:
        raise click.ClickException(f"POST failed: {exc}")
    echoed = resp.json()["json"]["summary"]
    click.echo(f"POST /post -> {resp.status_code}; server received "
               f"parsed={echoed['parsed']} error_rate_5xx={echoed['error_rate_5xx']}")


@api_group.command("whoami")
@click.pass_obj
def api_whoami(cfg):
    token = os.environ.get("OPSTOOL_API_TOKEN")
    if not token:
        raise click.ClickException("OPSTOOL_API_TOKEN is not set")
    a = cfg["api"]
    session = build_session(a["retries"], a["backoff"])
    resp = session.get(a["base_url"].rstrip("/") + "/bearer",
                       headers={"Authorization": f"Bearer {token}"}, timeout=a["timeout"])
    if resp.status_code == 401:
        raise click.ClickException("token rejected (HTTP 401)")
    resp.raise_for_status()
    click.echo(f"authenticated={resp.json()['authenticated']} token=***{token[-4:]}")
