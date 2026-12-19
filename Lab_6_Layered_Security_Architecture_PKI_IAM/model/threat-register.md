# Northwind Health - STRIDE Threat Register

## System Scope
Healthcare API protected by network segmentation, PKI, Keycloak IAM,
NGINX ModSecurity WAF and controlled database access.

| ID | Threat | STRIDE Category | Impact | Mitigation |
|---|---|---|---|---|
| T01 | Forged user identity | Spoofing | Unauthorized patient access | Keycloak authentication and JWT validation |
| T02 | Patient data altered in transit | Tampering | Incorrect medical records | TLS encryption and certificate validation |
| T03 | Unauthorized access to patient records | Information Disclosure | Exposure of sensitive data | API RBAC and data-zone isolation |
| T04 | User denies performing an action | Repudiation | Weak auditability | Centralized security and access logs |
| T05 | Malicious API requests | Denial of Service | Service interruption | WAF rules, rate limiting and resource limits |
| T06 | Privilege escalation | Elevation of Privilege | Administrative compromise | Least privilege and role-based access |
| T07 | Compromised certificate authority | Spoofing | Fraudulent certificates | Offline Root CA and protected private key |
| T08 | Lateral movement between zones | Elevation of Privilege | Wider infrastructure compromise | Firewall rules and network segmentation |

## Trust Boundaries
- Internet to Edge: untrusted external traffic.
- Edge to Application: only WAF-approved requests.
- Application to Data: authorized database traffic only.
- Application to Identity/PKI: controlled authentication and certificate operations.

## Security Assumptions
- Root CA private key remains offline.
- Intermediate CA handles certificate issuance.
- API validates JWT signatures and authorization roles.
- Database is not directly exposed to the Internet.
- Security controls are tested after deployment.
