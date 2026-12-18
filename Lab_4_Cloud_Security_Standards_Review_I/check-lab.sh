#!/usr/bin/env bash
set +e

PASS=0
FAIL=0

check() {
    NAME="$1"
    shift
    if "$@" >/dev/null 2>&1; then
        echo "PASS: $NAME"
        PASS=$((PASS + 1))
    else
        echo "FAIL: $NAME"
        FAIL=$((FAIL + 1))
    fi
}

echo "=== NimbusPay Cloud Security Lab Validation ==="

check "Docker installed" command -v docker
check "Trivy installed" command -v trivy
check "Kind installed" command -v kind
check "kubectl installed" command -v kubectl
check "Lynis installed" command -v lynis
check "jq installed" command -v jq
check "Checkov installed" command -v checkov

check "Register validation" python3 tools/validate_register.py register/controls.csv --check-evidence
check "Report builds successfully" python3 tools/build_report.py

check "Lynis before evidence exists" test -s evidence/lynis-before.dat
check "Lynis after evidence exists" test -s evidence/lynis-after.dat
check "Docker benchmark evidence exists" test -s evidence/docker-bench-after.log.json
check "Trivy hardened report exists" test -s evidence/trivy-hardened.json
check "SBOM evidence exists" test -s evidence/sbom-payments-web.cdx.json
check "Checkov after report exists" test -s evidence/checkov-after.json
check "Kubernetes benchmark evidence exists" test -s evidence/kube-bench-after.json
check "PSA rejection evidence exists" test -s evidence/psa-rejection.txt
check "Review report exists" test -s evidence/review-report.md

echo
echo "=== RESULTS ==="
echo "PASS: $PASS"
echo "FAIL: $FAIL"

if [ "$FAIL" -gt 0 ]; then
    exit 1
fi
exit 0
