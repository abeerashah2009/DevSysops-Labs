# Lab 9 — Kubernetes Application Developer

## Overview

This lab demonstrates building, configuring, deploying, troubleshooting, and maintaining a cloud-native Bookstore API on a local Kubernetes cluster using k3d.

The practical work covers Kubernetes workloads, security, networking, deployment strategies, configuration management, Helm, Kustomize, and application troubleshooting.

## Environment

- Ubuntu 24.04
- Docker
- k3d
- Kubernetes / kubectl
- Helm
- Kustomize
- Python application
- Traefik Ingress Controller

## Tasks Completed

### Task 1 — Build and Load the Application Image
- Built the Bookstore API container image.
- Created versioned images.
- Used a non-root container configuration.
- Loaded images into the k3d cluster nodes.

### Task 2 — Guardrails, Configuration and RBAC
- Created the bookstore namespace.
- Configured ResourceQuota and LimitRange.
- Created ConfigMaps and Secrets.
- Configured ServiceAccount and RBAC permissions.

### Task 3 — Hardened Deployment
- Deployed the API with three replicas.
- Configured readiness and liveness probes.
- Applied container security settings.
- Configured resource requests and limits.
- Verified the deployment.

### Task 4 — Multi-Container Pods, Jobs and CronJobs
- Created an init-container and sidecar logging setup.
- Deployed an inventory-check Job.
- Configured a reporting CronJob.
- Verified job execution and pod status.

### Task 5 — Ingress and NetworkPolicies
- Configured Traefik Ingress.
- Applied default-deny network policies.
- Allowed approved application and ingress traffic.
- Verified ingress access and network restrictions.

### Task 6 — Rolling Updates, Rollback and Canary
- Performed application version updates.
- Tested a broken image deployment.
- Practised rollout rollback.
- Deployed a canary alongside the stable version.
- Verified traffic distribution and promoted the new version.

### Task 7 — Kustomize and Helm
- Created a Kustomize base and staging overlay.
- Configured environment-specific replicas and settings.
- Built and linted a Helm chart.
- Installed and upgraded the Helm release.
- Practised Helm rollback.

### Task 8 — Troubleshooting and Maintenance
- Diagnosed and fixed a missing ConfigMap key.
- Identified and removed an invalid container command.
- Corrected a readiness probe port.
- Tested ResourceQuota enforcement and restored API replicas.
- Used an ephemeral debugging container.
- Inspected processes and application health.
- Collected node and pod metrics.
- Migrated an Ingress to `networking.k8s.io/v1`.
- Verified the migrated Ingress returned HTTP 200.

## Evidence

Command outputs and verification results are stored in the `evidence/` directory.

| Evidence file | Description |
|---|---|
| `step-0-environment-setup.txt` | Environment setup |
| `task-1-image-build.txt` | Container image build |
| `task-2-guardrails-config-rbac.txt` | Quotas, configuration and RBAC |
| `task-3-hardened-deployment.txt` | Secure API deployment |
| `task-4-multicontainer-jobs-cronjobs.txt` | Pods, Jobs and CronJobs |
| `task-5-ingress-networkpolicies.txt` | Ingress and network policies |
| `task-6-rolling-updates-rollback-canary.txt` | Rollouts and canary deployment |
| `task-7-kustomize-helm.txt` | Kustomize and Helm |
| `task-8-troubleshooting-maintenance.txt` | Troubleshooting and maintenance |

## Repository Structure

```text
Lab_9_Kubernetes_Application_Developer/
├── app/
├── k8s/
├── kustomize/
│   ├── base/
│   └── overlays/
│       └── staging/
├── helm/
├── evidence/
└── README.md
```

## Result

Completed the eight core practical tasks, including Kubernetes deployment, security, networking, rollout management, configuration, Helm, Kustomize, debugging, and maintenance.

Evidence files contain the corresponding terminal outputs and verification results.
