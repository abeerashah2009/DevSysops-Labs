# Lab 11: Professional Cloud Security I
## Securing a Cloud-Native Workload End to End

### Overview
This lab demonstrates an end-to-end cloud-native security workflow covering Infrastructure as Code, object storage, secrets management, container hardening, Kubernetes security, network segmentation, incident response, and automated security validation.

### Technologies
- Ubuntu 24.04
- Docker
- Terraform
- Trivy
- MinIO
- OpenBao
- Kubernetes (K3s / k3d)
- kubectl
- YAML
- Python / Flask
- Bash

### Tasks Completed

#### Task 1 – Infrastructure and Kubernetes Security
- Reviewed insecure Terraform and Kubernetes configurations.
- Implemented hardened cloud infrastructure configurations.
- Enabled encryption, access restrictions, and least-privilege permissions.
- Applied Kubernetes restricted security settings.
- Trivy reported no HIGH/CRITICAL misconfigurations in fixed configurations.

#### Task 2 – Secure Object Storage
- Configured MinIO buckets and access policies.
- Enabled SSE-S3 encryption.
- Tested authorized and unauthorized user access.
- Verified anonymous access was denied.

#### Task 3 – Secrets Management with OpenBao
- Configured OpenBao audit logging and KV secrets.
- Implemented least-privilege policies and AppRole authentication.
- Configured Transit encryption.
- Rotated encryption keys and retired old ciphertext versions.

#### Task 4 – Container Security
- Built an insecure reference image and a hardened application image.
- Used a non-root application user.
- Applied multi-stage image construction and secure runtime settings.
- Scanned images and Dockerfile configurations with Trivy.
- Hardened image had no HIGH/CRITICAL vulnerabilities in the final scan.

#### Task 5 – Kubernetes Admission Control and RBAC
- Created a K3s cluster with secrets encryption enabled.
- Enforced the Restricted Pod Security Standard.
- Configured least-privilege RBAC.
- Deployed the hardened shop-api application.
- Integrated application credentials through Kubernetes Secrets.

#### Task 6 – Network Segmentation and Encryption
- Verified Kubernetes encryption at rest.
- Configured default-deny ingress NetworkPolicy.
- Allowed frontend-to-API traffic.
- Verified unauthorized intruder traffic was blocked.

#### Task 7 – Incident Detection and Response
- Simulated a leaked machine credential.
- Reviewed OpenBao audit events.
- Revoked compromised access and destroyed outstanding Secret IDs.
- Disabled the affected MinIO user.
- Rotated the application database credential.
- Restarted the application and verified recovery.
- Documented the incident response.

#### Task 8 – Automated Security Gate
- Created an automated pre-deployment security gate.
- Validated IaC, Kubernetes manifests, Dockerfile, image vulnerabilities, object storage access, namespace security, NetworkPolicy, and image environment variables.
- Verified that the hardened build passed and the insecure build was rejected.

### Security Validation Results

Final automated validation:

- Total checks: 28
- Passed: 28
- Failed: 0

Security gate:
- Hardened build: PASSED
- Insecure build: BLOCKED
- Exit code: 0

### Repository Structure

- `app/` – Hardened Flask application and Dockerfile.
- `iac/` – Insecure reference and fixed Terraform configurations.
- `k8s/` – Kubernetes application, RBAC, and network policies.
- `minio/` – Object storage access policy documents.
- `scripts/` – Automated security gate.
- `evidence/` – Task-wise evidence and incident report.

### Evidence
Task-wise validation summaries and incident response documentation are available in the `evidence/` directory.

### Security Note
No production credentials, passwords, tokens, private keys, audit logs, or local secret files are included in this repository.

### Conclusion
This lab demonstrates practical implementation of cloud-native security controls, secrets management, container hardening, Kubernetes protection, incident response, and automated security validation.
