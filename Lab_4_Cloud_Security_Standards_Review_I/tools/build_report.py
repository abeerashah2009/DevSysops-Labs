#!/usr/bin/env python3
"""Build the NimbusPay Cloud Security Standards Review report."""

import csv
import datetime
import json
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
EV = BASE / "evidence"
REGISTER = BASE / "register" / "controls.csv"

SEVERITIES = ("CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN")

EXCEPTIONS = [
    "Docker userland-proxy remains enabled because published loopback ports depend on it.",
    "Daemon-wide no-new-privileges is not enabled because it conflicts with privileged Kind nodes; it is applied per container instead.",
    "Kind node containers run privileged for this lab environment and are not permitted in production.",
    "Remaining Lynis suggestions are accepted for this environment and should be reviewed in the next cycle.",
]


def read_json(path):
    if not path.exists():
        raise FileNotFoundError(f"Evidence file not found: {path}")
    return json.loads(path.read_text())


def lynis_index(path):
    for line in path.read_text().splitlines():
        if line.startswith("hardening_index="):
            return int(line.strip().split("=", 1)[1])
    raise ValueError(f"hardening_index not found in {path}")


def docker_bench_score(path):
    return int(read_json(path).get("score", 0))


def trivy_severity_counts(path):
    counts = {s: 0 for s in SEVERITIES}
    data = read_json(path)

    for result in data.get("Results") or []:
        for vulnerability in result.get("Vulnerabilities") or []:
            severity = vulnerability.get("Severity", "UNKNOWN")
            if severity in counts:
                counts[severity] += 1

    return counts


def checkov_failed(path):
    data = read_json(path)

    if isinstance(data, list):
        return sum(
            item.get("summary", {}).get("failed", 0)
            for item in data
        )

    return data.get("summary", {}).get("failed", 0)


def kube_bench_fail(path):
    return int(read_json(path).get("Totals", {}).get("total_fail", 0))


def verdict(before, after, lower_is_better, target=None):
    if target is not None:
        ok = after <= target if lower_is_better else after >= target
        return "MEETS" if ok else "GAP"

    if before == after:
        return "UNCHANGED"

    improved = after < before if lower_is_better else after > before
    return "IMPROVED" if improved else "REGRESSED"


def main():
    rows = []

    lynis_before = lynis_index(EV / "lynis-before.dat")
    lynis_after = lynis_index(EV / "lynis-after.dat")
    rows.append((
        "Lynis hardening index",
        lynis_before,
        lynis_after,
        verdict(lynis_before, lynis_after, False),
    ))

    docker_before = docker_bench_score(EV / "docker-bench-before.log.json")
    docker_after = docker_bench_score(EV / "docker-bench-after.log.json")
    rows.append((
        "Docker CIS benchmark score",
        docker_before,
        docker_after,
        verdict(docker_before, docker_after, False),
    ))

    trivy_before = trivy_severity_counts(EV / "trivy-legacy.json")
    trivy_after = trivy_severity_counts(EV / "trivy-hardened.json")
    rows.append((
        "Trivy CRITICAL vulnerabilities",
        trivy_before["CRITICAL"],
        trivy_after["CRITICAL"],
        verdict(
            trivy_before["CRITICAL"],
            trivy_after["CRITICAL"],
            True,
            target=0,
        ),
    ))

    checkov_before = checkov_failed(EV / "checkov-before.json")
    checkov_after = checkov_failed(EV / "checkov-after.json")
    rows.append((
        "Checkov failed checks",
        checkov_before,
        checkov_after,
        verdict(checkov_before, checkov_after, True, target=0),
    ))

    kube_before = kube_bench_fail(EV / "kube-bench-before.json")
    kube_after = kube_bench_fail(EV / "kube-bench-after.json")
    rows.append((
        "Kubernetes benchmark failures",
        kube_before,
        kube_after,
        verdict(kube_before, kube_after, True),
    ))

    psa_file = EV / "psa-rejection.txt"
    psa_ok = psa_file.exists() and "violates PodSecurity" in psa_file.read_text()
    rows.append((
        "Pod Security Admission restricted policy",
        "Not verified",
        "Enforced" if psa_ok else "Not verified",
        "MEETS" if psa_ok else "GAP",
    ))

    with REGISTER.open(newline="") as handle:
        controls = list(csv.DictReader(handle))

    report = [
        "# NimbusPay Cloud Security Standards Review",
        "",
        f"**Report generated:** {datetime.datetime.now().astimezone().isoformat(timespec='seconds')}",
        "",
        "## Consolidated results",
        "",
        "| Security area | Before | After | Verdict |",
        "|---|---:|---:|---|",
    ]

    for name, before, after, result in rows:
        report.append(f"| {name} | {before} | {after} | {result} |")

    report.extend([
        "",
        "## Register summary",
        "",
        f"- Registered controls: **{len(controls)}**",
        "",
        "## Accepted exceptions",
        "",
    ])

    report.extend(f"- {exception}" for exception in EXCEPTIONS)

    report.extend([
        "",
        "## Review notes",
        "",
        "- Results are based on the evidence files available in the evidence directory.",
        "- A zero CRITICAL count does not mean that all vulnerability severities are zero.",
        "- Remaining Kubernetes benchmark failures and warnings should be reviewed.",
        "- Accepted exceptions must be reassessed before production deployment.",
        "",
    ])

    output = EV / "review-report.md"
    output.write_text("\n".join(report))
    print(f"Report created: {output}")
    print(f"Controls found: {len(controls)}")
    print("Review report generated successfully.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
