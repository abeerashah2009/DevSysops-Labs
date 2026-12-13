# Building and Assuring a Zero Trust Microservice Environment on Kubernetes

## Project Overview

This lab implements and validates a Zero Trust microservice environment on a Kubernetes cluster. It combines workload identity, network isolation, admission control, mutual TLS, centralized secrets, and OIDC-based access control.

The environment uses a local kind cluster and supporting Docker services.

## Architecture and Technologies

- Kubernetes with kind
- Calico CNI
- Kyverno admission policies
- Kubernetes NetworkPolicies
- Linkerd service mesh and mutual TLS
- Linkerd AuthorizationPolicy and MeshTLSAuthentication
- HashiCorp Vault with Kubernetes authentication
- Keycloak OIDC identity provider
- oauth2-proxy
- kube-bench CIS checks
- Kubescape NSA framework scan
- Trivy image vulnerability scans
- Lynis host audit
- Python and Bash validation scripts

## Implementation Tasks

1. Created the kind Kubernetes cluster and configured Calico networking.
2. Installed Kyverno and enforced security policies for privileged containers, privilege escalation, pinned images, and dedicated service accounts.
3. Applied default-deny NetworkPolicies and explicitly allowed required service traffic.
4. Installed Linkerd and enabled workload identity with mutual TLS.
5. Configured Linkerd authorization policies for Orders and Payments services.
6. Integrated Vault with Kubernetes authentication and restricted secret access.
7. Configured Keycloak OIDC, user groups, and oauth2-proxy protection for the admin API.
8. Performed CIS, NSA, image vulnerability, host audit, and live security checks.

## Validation Results

### Live Security Probes

- 12 probes passed.
- 0 probes failed.
- Frontend-to-Orders communication succeeded.
- Frontend-to-Payments traffic was isolated.
- Untrusted workload access was blocked.
- Authorized worker-to-Payments communication succeeded.
- Linkerd metrics confirmed mTLS and rogue identity denial.
- Kyverno admission-denial evidence was verified.
- Unauthenticated OAuth2 proxy requests were denied.
- Vault and required Kubernetes security resources were present.

### Security Scan Findings

| Scanner | Result |
|---|---|
| kube-bench | 60 PASS, 11 FAIL, 59 WARN |
| Kubescape NSA | 70.41% compliance; 83% scan coverage |
| Trivy curl image | 6 HIGH, 0 CRITICAL |
| Trivy http-echo image | 29 HIGH, 2 CRITICAL |
| Lynis | Incomplete; no valid hardening index |

**Overall assurance verdict: NOT ASSURED**

The live probes passed, but the image scans identified two critical vulnerabilities. The kube-bench and Kubescape findings also require review. Lynis did not complete, so no host hardening score is claimed.

## Evidence

The `evidence/` directory contains:

- Cluster and Calico installation records
- Kyverno admission-denial and policy verification
- NetworkPolicy verification
- Linkerd mTLS metrics and authorization-denial records
- Vault verification
- Keycloak and OIDC verification
- kube-bench output
- Kubescape NSA JSON report
- Trivy JSON vulnerability reports
- Lynis partial audit output
- Live security probe results
- Final assurance report

## Validation Scripts

Run the live probes:

```bash
bash scripts/zt-probes.sh
```

Regenerate the assurance report:

```bash
python3 scripts/zt_report.py
```

The report reads the evidence files in `~/zt-lab/evidence`. To regenerate it from the repository, update the evidence path in the script or copy the repository evidence to that location.

## Limitations and Security Notes

- This is a lab environment using kind, not a production security certification.
- Vault was configured in development mode with in-memory storage; it must be replaced with a production configuration for real deployments.
- Trivy critical findings must be remediated before production use.
- kube-bench and Kubescape findings require further hardening and review.
- Lynis needs a successful full audit before a hardening score can be reported.

## Repository Structure

```text
.
├── app/
├── evidence/
├── mesh/
├── networkpolicies/
├── policies/
├── scripts/
└── vault/
```
