# NimbusPay Cloud Security Standards Review

**Report generated:** 2026-12-18T13:41:09+00:00

## Consolidated results

| Security area | Before | After | Verdict |
|---|---:|---:|---|
| Lynis hardening index | 59 | 65 | IMPROVED |
| Docker CIS benchmark score | 4 | 31 | IMPROVED |
| Trivy CRITICAL vulnerabilities | 31 | 0 | MEETS |
| Checkov failed checks | 13 | 0 | MEETS |
| Kubernetes benchmark failures | 12 | 9 | IMPROVED |
| Pod Security Admission restricted policy | Not verified | Enforced | MEETS |

## Register summary

- Registered controls: **15**

## Accepted exceptions

- Docker userland-proxy remains enabled because published loopback ports depend on it.
- Daemon-wide no-new-privileges is not enabled because it conflicts with privileged Kind nodes; it is applied per container instead.
- Kind node containers run privileged for this lab environment and are not permitted in production.
- Remaining Lynis suggestions are accepted for this environment and should be reviewed in the next cycle.

## Review notes

- Results are based on the evidence files available in the evidence directory.
- A zero CRITICAL count does not mean that all vulnerability severities are zero.
- Remaining Kubernetes benchmark failures and warnings should be reviewed.
- Accepted exceptions must be reassessed before production deployment.
