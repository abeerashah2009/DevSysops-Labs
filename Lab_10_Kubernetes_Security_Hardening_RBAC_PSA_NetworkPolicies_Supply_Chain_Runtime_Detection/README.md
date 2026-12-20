# Kubernetes Security Hardening Lab

## Overview
Hands-on Kubernetes security hardening using a multi-node Kind cluster. This lab covers cluster configuration, encryption at rest, least-privilege access, supply-chain security, Pod Security Admission, network policies, policy enforcement, and runtime threat detection.

## Environment
- Kubernetes: Kind
- Cluster context: `kind-secure`
- Container runtime: Docker
- Tools: kubectl, Helm, kube-bench, Trivy, Kubesec, Cosign, Kyverno, Gatekeeper, Falco

## Tasks Completed

1. **Cluster Security Benchmarking** — Ran kube-bench, reviewed findings, and applied control-plane hardening.
2. **Encryption at Rest** — Configured API-server encryption for Kubernetes Secrets and verified encrypted etcd storage.
3. **RBAC and Least Privilege** — Created user access with certificates, Role/RoleBinding, and a restricted ServiceAccount.
4. **Supply-Chain Security** — Scanned images and manifests, signed approved images with Cosign, and verified signatures.
5. **Pod Security Admission** — Applied restricted Pod Security standards and deployed compliant workloads.
6. **Network Policies** — Configured namespace-level traffic controls and tested workload connectivity.
7. **Policy Enforcement** — Deployed Gatekeeper constraints and Kyverno admission policies for namespace labels, image registries, and image tags.
8. **Runtime Threat Detection** — Deployed Falco as a DaemonSet and configured a custom rule to detect network tools executed in the `shop` namespace.

## Evidence
Task evidence and verification outputs are stored in the `evidence/` directory. Kubernetes manifests and configuration files are stored in `manifests/`.

## Security Note
Private keys, encryption keys, and other credentials are excluded from version control. Public certificates and public signing keys may be included where appropriate.

## Repository
`DevSysops-Labs`
