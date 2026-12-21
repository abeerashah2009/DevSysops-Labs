# Incident Report: Leaked AppRole secret_id (shop-app)

## Summary
A shop-app AppRole Secret ID was exposed and used to authenticate to OpenBao. The attacker read the shop DB credential and made five denied requests; the token and Secret IDs were revoked or destroyed, the analyst account was disabled, and the DB credential was rotated.

## Timeline (UTC)
- First malicious request: 2026-12-21T08:03:59.610994716Z
- Last malicious request: 2026-12-21T08:03:59.678072607Z
- Containment actions completed: 2026-12-21T08:15:23Z
- Recovery: OpenBao secret version 2; Kubernetes Secret updated and shop-api rollout successful.

## Indicators
- Token accessor: 1XA4upSKFfyEaMLAiauC8AnM
- Role: shop-app
- Source address: 172.17.0.1
- Denied paths: secret/data/finance/bank, secret/data/finance/payroll, sys/auth, sys/policies/acl/shop-app, transit/keys/shop-key

## Impact
- Data accessed: secret/data/shop/db; credential considered compromised.
- Finance secrets, ACL policy, Transit key metadata, auth configuration, and finance payroll were denied.
- Raw Secret ID matches in audit log: 0.

## Containment and eradication
- Revoked attacker token by accessor.
- Destroyed all outstanding shop-app Secret IDs.
- Verified attacker token returned HTTP 403 before reconnect.
- Verified leaked Secret ID login was rejected.
- Disabled MinIO analyst account and verified access was denied.

## Recovery
- Generated a new random DB password.
- Updated OpenBao secret/shop/db to version 2.
- Updated Kubernetes Secret shop-db.
- Restarted shop-api and confirmed successful rollout.
- Verified application health reported db_secret_loaded=true.
- Production follow-up: rotate the database-side password too.

## Lessons learned / preventive controls
- Bind Secret IDs to approved source CIDRs using secret_id_bound_cidrs.
- Use response wrapping when delivering Secret IDs.
- Reduce Secret ID TTL and max uses.
- Alert on three or more permission denials per token within five minutes.
- Rotate exposed credentials immediately and prefer dynamic database credentials.
