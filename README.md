# Kubernetes and Cloud-Native Bookshop

## Project Overview

A practical Kubernetes project demonstrating cluster administration, application deployment, networking, persistent storage, security, observability, and autoscaling using a three-node kind cluster.

## Environment

- Kubernetes: v1.35.8
- kind: v0.33.0
- Docker: 29.9.0
- Nodes: 1 control-plane and 2 workers
- Namespace: `bookshop`

## Tasks Completed

### Task 1 – Cluster Architecture
- Created a three-node Kubernetes cluster.
- Explored cluster components and API server access.

### Task 2 – Container Images and Pods
- Worked with frontend container images.
- Created and tested Kubernetes Pods.

### Task 3 – Deployments and Rollbacks
- Created and scaled Deployments.
- Practised rolling updates.
- Diagnosed a failed rollout and performed rollback.

### Task 4 – Configuration and Secrets
- Created ConfigMaps and Secrets.
- Mounted configuration into containers.
- Configured Catalog Deployment and readiness probes.

### Task 5 – Services and Ingress
- Configured ClusterIP and NodePort Services.
- Explored service discovery and kube-proxy.
- Deployed ingress-nginx and created an Ingress resource.
- Ingress admission image-pull issues and HTTP 502 responses were observed during testing.

### Task 6 – Redis and Persistent Storage
- Deployed Redis using StatefulSet.
- Configured persistent volume claims.
- Tested Redis data persistence after Pod recreation.

### Task 7 – RBAC and Pod Security
- Created ServiceAccount, Role, and RoleBinding.
- Tested permitted and denied API operations.
- Applied restricted Pod Security Admission.
- Ran a secure frontend container with non-root UID, read-only root filesystem, dropped capabilities, and seccomp.

### Task 8 – Monitoring and Autoscaling
- Installed metrics-server and verified `kubectl top`.
- Installed Prometheus Helm chart version 25.27.0.
- Enabled kube-state-metrics.
- Configured resource requests, limits, and six-hour retention.
- Created an autoscaling/v2 HPA for Catalog with minimum 2 and maximum 5 replicas.
- Deployed two BusyBox load-generator replicas.
- Observed CPU utilization reach 363% against a 50% target.
- Verified Catalog scaled up to 5 replicas.
- Stopped load generation and verified Catalog returned to 2 replicas.

## Repository Structure

```text
DevSysops-Labs/
├── README.md
└── Lab_8_Kubernetes_and_Cloud_Native_Associates_I_Operating_a_Cloud_Native_Bookshop_on_Kubernetes/
    ├── manifests/
    └── evidence/
```

## Evidence

Task manifests and command outputs are stored in the lab directory under `manifests/` and `evidence/`.

## Key Skills

- Kubernetes cluster administration
- Pods, Deployments, and StatefulSets
- Services and Ingress
- ConfigMaps and Secrets
- Persistent storage
- RBAC and Pod Security
- Helm
- Prometheus and metrics-server
- Horizontal Pod Autoscaling
- Troubleshooting and verification
