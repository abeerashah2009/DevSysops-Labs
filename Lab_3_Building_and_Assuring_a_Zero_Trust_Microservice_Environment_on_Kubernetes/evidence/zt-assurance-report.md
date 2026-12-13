# Zero Trust Kubernetes Assurance Report

**Overall verdict: NOT ASSURED**

## Live security probes
- Passed: 12
- Failed: 0

## CIS kube-bench summary
- PASS: 60
- FAIL: 11
- WARN: 59
- INFO: 0

## Kubescape NSA scan
- Compliance score: 70.40598
- Scan coverage: 83% (24 of 26 controls evaluated, as reported by scanner).
- The kind cluster scan reported 5 failed controls and 5 action-required controls.

## Trivy image scan findings
- curlimages_curl_8.7.1: 6 HIGH, 0 CRITICAL
- hashicorp_http-echo_1.0.0: 29 HIGH, 2 CRITICAL
- Total HIGH: 35
- Total CRITICAL: 2

## Lynis system audit
- Status: Incomplete; no valid hardening index captured

## Important limitations and remediation
- Trivy reported critical vulnerabilities in the http-echo image; review and update the image before production use.
- Review the high-severity image findings and rebuild or replace affected images.
- Review kube-bench FAIL/WARN checks and Kubescape failed/action-required controls.
- Lynis did not complete; no hardening score is claimed.
- This is a kind-based lab environment, not a production security certification.
- Vault was configured in development mode for this lab; do not use that configuration in production.

## Evidence files
- `kube-bench.txt`
- `kubescape-nsa.json`
- `lynis-index.txt`
- `lynis.txt`
- `mtls-linkerd-check.txt`
- `mtls-orders-metrics.txt`
- `probes.txt`
- `trivy-curlimages_curl_8.7.1.json`
- `trivy-hashicorp_http-echo_1.0.0.json`
