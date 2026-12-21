#!/usr/bin/env bash
# security-gate.sh - fail-closed pre-deployment cloud security gate
set -uo pipefail

LAB="${LAB:-$HOME/seclab}"
IAC_DIR="${IAC_DIR:-$LAB/iac/fixed}"
K8S_DIR="${K8S_DIR:-$LAB/k8s/app}"
APP_DIR="${APP_DIR:-$LAB/app}"
IMAGE="${IMAGE:-shop-api:1.0}"
S3_URL="${S3_URL:-http://127.0.0.1:9000}"
FAILS=0

pass() { printf 'PASS  %s\n' "$1"; }
fail() { printf 'FAIL  %s\n' "$1"; FAILS=$((FAILS + 1)); }
check() {
  local name="$1"
  shift
  if "$@" >/dev/null 2>&1; then pass "$name"; else fail "$name"; fi
}

anon_blocked() {
  local code
  code=$(curl -s -o /dev/null -w '%{http_code}' \
    "$S3_URL/finance-reports/q1-report.csv") || return 1
  [ "$code" = "403" ]
}

psa_restricted() {
  local label
  label=$(kubectl get ns shop \
    -o jsonpath='{.metadata.labels.pod-security\.kubernetes\.io/enforce}') || return 1
  [ "$label" = "restricted" ]
}

no_secret_env() {
  if sudo docker inspect "$IMAGE" --format '{{json .Config.Env}}' |
      grep -Eiq '(PASSWORD|SECRET|TOKEN)'; then
    return 1
  else
    return 0
  fi
}

echo "== Cloud security gate: image=$IMAGE iac=$IAC_DIR"

check "IaC has no HIGH/CRITICAL misconfigurations" \
  trivy config -q --severity HIGH,CRITICAL --exit-code 1 "$IAC_DIR"

check "Kubernetes manifests have no HIGH/CRITICAL misconfigurations" \
  trivy config -q --severity HIGH,CRITICAL --exit-code 1 "$K8S_DIR"

check "Dockerfile has no HIGH/CRITICAL misconfigurations" \
  trivy config -q --severity HIGH,CRITICAL --exit-code 1 "$APP_DIR"

check "Image has no fixable HIGH/CRITICAL vulnerabilities" \
  trivy image -q --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 "$IMAGE"

check "Object storage blocks anonymous reads" anon_blocked
check "Namespace enforces restricted PSS" psa_restricted

check "NetworkPolicy default-deny-ingress present" \
  kubectl -n shop get networkpolicy default-deny-ingress

check "Image has no secrets in ENV" no_secret_env

echo "----"
if [ "$FAILS" -eq 0 ]; then
  echo "GATE RESULT: PASSED"
  exit 0
fi
echo "GATE RESULT: FAILED ($FAILS check(s))"
exit 1
