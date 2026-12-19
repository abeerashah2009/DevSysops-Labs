# WAF Tuning Assessment

## Observed results

- SQL injection request: blocked with HTTP 403.
- XSS request: blocked with HTTP 403.
- Local file inclusion request: blocked with HTTP 403.
- Legitimate `GET /records?q=O'Brien` with Alice's clinician token: HTTP 200.

## Relevant CRS rule IDs observed

- 942100: SQL injection detection.
- 941100: XSS detection.
- 930120 and 930110: local file/path traversal detection.
- 949110: inbound anomaly score blocking evaluation.

## Tuning decision

No false positive was reproduced for `O'Brien` at the current paranoia level.
Therefore, no exclusion is applied.

If a future false positive is confirmed, scope any exclusion to the
specific triggering rule, URI path `/records`, and argument `ARGS:q`.
Do not disable the rule globally or exclude other arguments.
