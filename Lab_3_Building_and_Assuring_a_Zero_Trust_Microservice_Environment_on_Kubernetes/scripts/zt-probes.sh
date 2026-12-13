#!/usr/bin/env bash
set +e
export PATH="/usr/local/bin:$PATH"
EV="$HOME/zt-lab/evidence"
OUT="$EV/probes.txt"
mkdir -p "$EV"
: > "$OUT"

probe() {
  if [ "$3" = "$4" ]; then
    echo "$1 | PASS | $2 | $4" | tee -a "$OUT"
  else
    echo "$1 | FAIL | $2 | expected=$3 actual=$4" | tee -a "$OUT"
  fi
}

http() {
  kubectl -n zt-shop exec deploy/frontend -c frontend -- \
    curl -sS -m 8 -o /dev/null -w '%{http_code}' "$1" 2>/dev/null
}

echo "===== ZERO TRUST LIVE PROBES ====="

A=$(http http://orders.zt-shop.svc)
probe P01 "Frontend to Orders allowed" 200 "$A"

A=$(http http://payments.zt-shop.svc)
case "$A" in 000|504) R=blocked ;; *) R=unexpected ;; esac
probe P02 "Frontend to Payments isolated" blocked "$R"

A=$(kubectl -n untrusted exec attacker -- curl -sS -m 8 -o /dev/null -w '%{http_code}' http://orders.zt-shop.svc 2>/dev/null)
[ -z "$A" ] && A=000
probe P03 "Untrusted to Orders blocked" 000 "$A"

A=$(kubectl -n zt-shop exec deploy/orders-worker -c worker -- curl -sS -m 8 -o /dev/null -w '%{http_code}' http://payments.zt-shop.svc 2>/dev/null)
[ -z "$A" ] && A=000
probe P04 "Worker to Payments allowed" 200 "$A"

R=$(linkerd diagnostics proxy-metrics -n zt-shop deploy/orders 2>/dev/null | grep '^inbound_http_authz_deny_total' | grep 'tls="true"' | grep -c 'client_id="rogue.zt-shop.serviceaccount.identity.linkerd.cluster.local"')
[ "$R" -gt 0 ] && A=yes || A=no
probe P05 "Rogue identity denied over mTLS" yes "$A"

R=$(linkerd diagnostics proxy-metrics -n zt-shop deploy/orders 2>/dev/null | grep '^request_total' | grep 'client_id="frontend.zt-shop.serviceaccount.identity.linkerd.cluster.local"' | grep -c 'tls="true"')
[ "$R" -gt 0 ] && A=yes || A=no
probe P06 "Frontend mTLS identity" yes "$A"

R=$(kubectl describe clusterpolicy zt-pinned-images 2>/dev/null | grep -c 'Pod zt-shop/bad:.*latest tag is forbidden')
[ "$R" -gt 0 ] && A=yes || A=no
probe P07 "Kyverno latest-image denial evidence" yes "$A"

A=$(curl -sS -m 5 -o /dev/null -w '%{http_code}' http://127.0.0.1:4180/)
case "$A" in 401|403) R=denied ;; *) R=unexpected ;; esac
probe P08 "OAuth2 proxy unauthenticated denial" denied "$R"

A=$(kubectl -n zt-shop get sa orders -o name 2>/dev/null)
[ -n "$A" ] && A=present || A=missing
probe P09 "Orders service account" present "$A"

A=$(kubectl -n zt-shop get netpol default-deny-all -o name 2>/dev/null)
[ -n "$A" ] && A=present || A=missing
probe P10 "Default deny policy" present "$A"

A=$(kubectl -n zt-shop get authorizationpolicy orders-allow-frontend -o name 2>/dev/null)
[ -n "$A" ] && A=present || A=missing
probe P11 "Orders authorization policy" present "$A"

A=$(kubectl get pods -n vault --field-selector=status.phase=Running -o name 2>/dev/null | head -1)
[ -n "$A" ] && A=running || A=missing
probe P12 "Vault running" running "$A"

echo "===== TOTALS ====="
echo "PASS=$(grep -c '| PASS |' "$OUT") FAIL=$(grep -c '| FAIL |' "$OUT")"
