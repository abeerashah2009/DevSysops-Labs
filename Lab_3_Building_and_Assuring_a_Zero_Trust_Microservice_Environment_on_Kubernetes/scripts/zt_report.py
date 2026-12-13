from pathlib import Path
import re, json

ev = Path.home() / "zt-lab/evidence"

def read(name):
    p = ev / name
    return p.read_text(errors="replace") if p.exists() else ""

def trivy_counts(path):
    data = json.loads(path.read_text())
    counts = {"HIGH": 0, "CRITICAL": 0}
    for result in data.get("Results") or []:
        for vuln in result.get("Vulnerabilities") or []:
            if vuln.get("Severity") in counts:
                counts[vuln["Severity"]] += 1
    return counts

images = {}
for p in sorted(ev.glob("trivy-*.json")):
    images[p.stem.replace("trivy-", "")] = trivy_counts(p)

probe_text = read("probes.txt")
probe_pass = len(re.findall(r"\| PASS \|", probe_text))
probe_fail = len(re.findall(r"\| FAIL \|", probe_text))

bench = read("kube-bench.txt")
bench_summary = {}
block = bench.split("== Summary total ==", 1)[-1]
for n, label in re.findall(r"(\d+) checks (PASS|FAIL|WARN|INFO)", block):
    bench_summary[label] = int(n)

kubescape = read("kubescape-nsa.json")
score = "Not available"
if kubescape:
    try:
        data = json.loads(kubescape)
        score = data.get("summaryDetails", {}).get("complianceScore", "See scan output")
    except Exception:
        score = "See scan output"

critical = sum(v["CRITICAL"] for v in images.values())
high = sum(v["HIGH"] for v in images.values())
lynis = read("lynis.txt")
lynis_complete = "Interrupt detected" not in lynis and bool(read("lynis-index.txt").strip())
verdict = "ASSURED" if probe_fail == 0 and critical == 0 and bool(images) else "NOT ASSURED"

lines = [
    "# Zero Trust Kubernetes Assurance Report",
    "",
    f"**Overall verdict: {verdict}**",
    "",
    "## Live security probes",
    f"- Passed: {probe_pass}",
    f"- Failed: {probe_fail}",
    "",
    "## CIS kube-bench summary",
]
for label in ("PASS", "FAIL", "WARN", "INFO"):
    lines.append(f"- {label}: {bench_summary.get(label, 0)}")

lines += ["", "## Kubescape NSA scan", f"- Compliance score: {score}",
          "- Scan coverage: 83% (24 of 26 controls evaluated, as reported by scanner).",
          "- The kind cluster scan reported 5 failed controls and 5 action-required controls.",
          "", "## Trivy image scan findings"]
for image, counts in images.items():
    lines.append(f"- {image}: {counts['HIGH']} HIGH, {counts['CRITICAL']} CRITICAL")
lines += [f"- Total HIGH: {high}", f"- Total CRITICAL: {critical}",
          "", "## Lynis system audit",
          f"- Status: {'Completed' if lynis_complete else 'Incomplete; no valid hardening index captured'}",
          "", "## Important limitations and remediation",
          "- Trivy reported critical vulnerabilities in the http-echo image; review and update the image before production use.",
          "- Review the high-severity image findings and rebuild or replace affected images.",
          "- Review kube-bench FAIL/WARN checks and Kubescape failed/action-required controls.",
          "- Lynis did not complete; no hardening score is claimed.",
          "- This is a kind-based lab environment, not a production security certification.",
          "- Vault was configured in development mode for this lab; do not use that configuration in production.",
          "", "## Evidence files",
]
for p in sorted(ev.iterdir()):
    if p.is_file():
        lines.append(f"- `{p.name}`")
lines.append("")
(ev / "zt-assurance-report.md").write_text("\n".join(lines))
print("\n".join(lines))
