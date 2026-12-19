# Lab 6 – Layered Security Architecture, PKI & IAM

## Project Overview

This lab implements a layered security architecture for a simulated Northwind Health environment.

The project focuses on infrastructure security, Public Key Infrastructure (PKI), network segmentation, Identity and Access Management (IAM), application security, container hardening, and host assurance.

The implementation follows a defence-in-depth approach, with security controls validated through practical tests and documented evidence.

## Technologies Used

- Ubuntu 24.04
- Docker and Docker Compose
- Python and Flask
- Keycloak
- Smallstep step-ca
- OpenSSL
- nftables
- ModSecurity and OWASP Core Rule Set (CRS)
- Trivy
- Lynis
- OpenSCAP
- SCAP Security Guide
- PyTM
- Linux shell scripting

## Tasks Completed

### Task 1 – Threat Modelling

- Created a threat model using PyTM.
- Defined trust boundaries and data flows.
- Generated baseline and hardened threat reports.
- Documented residual risks.

**Evidence:**
- `model/dfd.svg`
- `model/tm.py`
- `reports/threats-baseline.tsv`
- `reports/threats-hardened.tsv`
- `reports/residual-risk.md`

### Task 2 – Public Key Infrastructure (PKI)

- Created an encrypted offline root CA.
- Configured an online intermediate CA using step-ca.
- Enforced certificate lifetime restrictions.
- Issued and verified application certificates.
- Protected private key permissions.

**Evidence:**
- `pki/`
- `certs/`
- `evidence/task-2-pki-validation.txt`

### Task 3 – Container Network Segmentation

- Deployed the application stack using Docker Compose.
- Created separate edge, application, and data networks.
- Configured an internal data network without external egress.
- Validated network isolation and service connectivity.

**Evidence:**
- `docker-compose.yml`
- `scanner/`
- `evidence/task-3-segmentation-validation.txt`

### Task 4 – Host-Level Network Security

- Implemented host-level segmentation using nftables.
- Restricted edge-zone access to host services.
- Allowed application-zone access to the certificate authority.
- Verified firewall behaviour using network tests.

**Evidence:**
- `nft/nw_host.nft`
- `evidence/task-4-nftables-validation.txt`

### Task 5 – Identity and Access Management

- Deployed Keycloak as the identity provider.
- Created the Northwind realm.
- Configured clinician and auditor roles.
- Applied password complexity and brute-force protection.
- Verified role assignments and access policies.

**Evidence:**
- `reports/access-review.txt`
- `evidence/task-5-keycloak-validation.txt`

### Task 6 – Web Application Firewall and Authorization

- Configured ModSecurity with OWASP CRS.
- Enabled TLS for the application endpoint.
- Tested SQL injection, XSS, and path traversal protection.
- Implemented role-based API authorization.
- Verified valid and invalid JWT access.

**Evidence:**
- `reports/waf-tuning.md`
- `reports/waf-digest.txt`
- `evidence/task-6-application-validation.txt`

### Task 7 – Supply-Chain Security

- Scanned infrastructure configuration using Trivy.
- Identified and fixed the non-root container configuration issue.
- Upgraded PyJWT to version 2.14.0 to address a critical vulnerability.
- Configured the API to run as a non-root user.
- Generated a CycloneDX SBOM.
- Verified the critical vulnerability gate.

**Evidence:**
- `api/Dockerfile`
- `reports/nw-api-sbom.cdx.json`
- `evidence/task-7-trivy-validation.txt`

### Task 8 – Host Assurance and Control Traceability

- Established a Lynis security baseline.
- Evaluated the host against the CIS Ubuntu 24.04 Level 1 Server profile using OpenSCAP.
- Remediated the ICMP redirect configuration.
- Verified Docker networking remained functional.
- Created a 13-control traceability matrix.
- Validated all matrix controls.

**Evidence:**
- `reports/lynis.txt`
- `reports/oscap-results.xml`
- `reports/oscap-report.html`
- `controls/matrix.txt`
- `controls/assure.sh`

## Validation Results

| Validation | Result |
|---|---:|
| Control matrix | 13/13 PASS |
| Final validation checks | 10/10 PASS |
| Final validation failures | 0 |
| Trivy HIGH/CRITICAL IaC misconfigurations | 0 |
| Trivy critical image gate | PASS |
| API runtime | Non-root |
| API health | Healthy |
| OpenSCAP targeted remediation | PASS |

## Repository Structure

```text
Lab_6_Layered_Security_Architecture_PKI_IAM/
├── api/
├── certs/
├── controls/
├── evidence/
├── model/
├── nft/
├── pki/
├── reports/
├── scanner/
├── docker-compose.yml
├── validate_lab.sh
└── README.md
```

## Security Outcomes

- Encrypted offline root CA key.
- Certificate-based trust hierarchy.
- Segmented Docker networks.
- Host-level firewall enforcement.
- Centralized identity management.
- Role-based API authorization.
- Web application attack protection.
- Non-root container execution.
- Software Bill of Materials generation.
- Host security assessment and control traceability.

## Challenge Extension

The optional internal mTLS and automated certificate renewal extension has not been implemented as part of the completed Tasks 1–8. Residual risks R1 and R2 remain documented for future work.

## Conclusion

This lab demonstrates a layered security architecture supported by practical implementation, security testing, vulnerability assessment, and documented evidence.

The final validation script completed successfully with **10 checks passed and 0 failed**. The control traceability matrix also completed with **13 controls passed and 0 failed**.
