# Lab 4: Cloud Security Standards Review

## Project Overview

This project demonstrates a practical cloud security standards review for the NimbusPay environment. It evaluates security configurations, identifies weaknesses, applies hardening measures, and collects evidence to verify improvements.

## Objectives

- Review Linux host security using Lynis.
- Assess Docker security against CIS benchmarks.
- Scan container images and configurations using Trivy.
- Generate a Software Bill of Materials (SBOM).
- Evaluate Infrastructure as Code using Checkov.
- Review Kubernetes security using kube-bench.
- Enforce Kubernetes Pod Security Admission.
- Build a consolidated security assessment report.
- Validate security evidence and control register.

## Tools and Technologies

- Linux / Ubuntu
- Docker
- Trivy
- Checkov
- Lynis
- Kubernetes
- Kind
- kubectl
- Python
- Bash
- JSON and YAML

## Project Structure

- `app/` – Application security and container configurations.
- `evidence/` – Security scan results, benchmark reports, and collected evidence.
- `host/` – Host security review materials.
- `iac/` – Infrastructure as Code configurations.
- `k8s/` – Kubernetes manifests and security configurations.
- `register/` – Security controls register.
- `tools/` – Python report-generation and validation scripts.
- `check-lab.sh` – Lab validation checklist.

## Key Security Results

| Security Assessment | Before | After |
|---|---:|---:|
| Lynis hardening index | 59 | 65 |
| Docker CIS benchmark score | 4 | 31 |
| Trivy Critical vulnerabilities | 31 | 0 |
| Checkov failed checks | 13 | 0 |
| Kubernetes benchmark failures | 12 | 9 |

Additional results:

- Hardened container configured to run as non-root user.
- SBOM generated for the application image.
- Kubernetes restricted Pod Security Admission enforced.
- Insecure pod deployment rejected.
- Hardened payments API pod successfully deployed.
- Consolidated security review report generated.

## Evidence and Validation

The project includes collected evidence for security assessments and remediation activities.

Validation results:

- Security controls registered: 15
- Evidence files present: 14/14
- Automated validation checks: 18/18 PASS
- Validation failures: 0

Run the validation script:

```bash
./check-lab.sh
```

Generate the consolidated report:

```bash
python3 tools/build_report.py
```

Validate the control register:

```bash
python3 tools/validate_register.py register/controls.csv --check-evidence
```

## Security Notes

Some environment-specific exceptions remain documented, including privileged Kind nodes and selected Docker daemon settings. These exceptions are accepted for this lab environment and must be reviewed before production use.

A zero Critical vulnerability count does not mean that all vulnerability severities are zero.

## Conclusion

This lab demonstrates practical cloud security assessment, vulnerability analysis, infrastructure hardening, Kubernetes security enforcement, evidence collection, and automated validation.
