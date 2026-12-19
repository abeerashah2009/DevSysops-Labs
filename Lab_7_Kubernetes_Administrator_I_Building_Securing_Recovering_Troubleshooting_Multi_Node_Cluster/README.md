

# Kubernetes Administrator I: Building, Securing, Recovering and Troubleshooting a Multi-Node Cluster

## Overview

This lab demonstrates the deployment, administration, security, backup, recovery, and troubleshooting of a multi-node Kubernetes cluster using kind.

The environment simulates a shipment-tracking application for Northwind Logistics.

## Environment

- Kubernetes: v1.35.8
- Cluster: kind
- Nodes: 1 control plane and 2 workers
- Container runtime: Docker
- Networking: Calico
- Package management: Helm
- Configuration management: Kustomize
- Operating system: Ubuntu 24.04

## Tasks Completed

### Task 1 — Cluster Bootstrap and CNI
- Built a three-node Kubernetes cluster.
- Configured Calico networking.
- Verified node readiness and cluster components.

### Task 2 — Application Deployment and Rollouts
- Deployed frontend and API workloads.
- Configured ConfigMaps, Secrets, resource requests and limits.
- Tested health probes, rollout history, and rollback.

### Task 3 — Scheduling and Resource Governance
- Installed metrics-server.
- Configured node labels and taints.
- Tested scheduling constraints, ResourceQuota, LimitRange, and PodDisruptionBudget.

### Task 4 — Services, DNS, Ingress and Network Policies
- Configured ClusterIP services and DNS.
- Deployed NGINX Ingress Controller.
- Tested application routing and NetworkPolicy isolation.

### Task 5 — Persistent Storage
- Configured static local PersistentVolumes and PersistentVolumeClaims.
- Deployed a Redis StatefulSet.
- Verified persistent data after pod recreation.

### Task 6 — Authentication and RBAC
- Created and approved a Kubernetes CSR.
- Configured user authentication and namespace-scoped RBAC.
- Created a ServiceAccount and least-privilege permissions.
- Tested Kubernetes API authorization.

### Task 7 — etcd Backup and Restore
- Inspected etcd configuration and health.
- Created and preserved an etcd snapshot.
- Simulated data loss.
- Restored etcd into `/var/lib/etcd-restored`.
- Verified restored workloads, namespace, and application availability.

### Task 8 — Incident Diagnosis and Recovery
- Diagnosed scheduler configuration failure.
- Recovered CoreDNS availability.
- Corrected an invalid API Service selector.
- Repaired worker kubelet CA configuration.
- Recovered Calico and kube-proxy service routing.
- Verified all cluster nodes and critical workloads returned to healthy state.

## Final Verification

- Kubernetes nodes: 3/3 Ready
- Calico: 3/3 Running and Ready
- CoreDNS: 2/2 Running and Ready
- kube-scheduler: Running
- API deployment: 2/2 Ready
- Frontend deployment: 3/3 Ready
- Redis StatefulSet: 1/1 Running
- `nightly-report` Job: Complete
- etcd restored data directory: Verified
- etcd endpoint health: Passed
- Frontend and API ingress routes: HTTP 200

## Evidence

Task verification logs are available in the `evidence/` directory.

## Security Notes

- Private keys, kubeconfig credentials, and access tokens are not included in this repository.
- RBAC permissions were tested to verify least-privilege access
