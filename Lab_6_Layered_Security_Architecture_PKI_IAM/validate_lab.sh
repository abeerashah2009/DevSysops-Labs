#!/usr/bin/env bash
source "$NW/controls/env.sh"

ok=0
bad=0

check() {
  if bash -c "source '$NW/controls/env.sh'; $2" >/dev/null 2>&1; then
    echo "[PASS] $1"
    ok=$((ok+1))
  else
    echo "[FAIL] $1"
    bad=$((bad+1))
  fi
}

check "T1 DFD and threat reports" "test -s $NW/model/dfd.svg && test -s $NW/reports/threats-hardened.tsv"
check "T2 encrypted root key" "head -1 $PKI/root/root_ca.key.enc | grep -q ENCRYPTED"
check "T3 containers running" "[ \$(docker ps --filter name=nw- --format '{{.Names}}' | grep -cE 'nw-(api|db|keycloak|waf)$') -eq 4 ]"
check "T4 nftables table" "sudo nft list table inet nw_host"
check "T5 Keycloak brute-force" "$KC get realms/northwind --fields bruteForceProtected | grep -q true"
check "T6 WAF SQLi block" "[ \"\$(curl --noproxy '*' -sS --cacert $ROOT_CRT --resolve app.northwind.lab:9443:127.0.0.1 -o /dev/null -w '%{http_code}' '$APP_URL/records?id=1%27%20OR%20%271%27%3D%271')\" = 403 ]"
check "T7 non-root API and SBOM" "[ \"\$(docker exec nw-api id -u)\" != 0 ] && test -s $NW/reports/nw-api-sbom.cdx.json"
check "T8 Lynis and OpenSCAP reports" "test -s $NW/reports/lynis.txt && test -s $NW/reports/oscap-results.xml"
check "T8 send_redirects remediation" "[ \"\$(sysctl -n net.ipv4.conf.all.send_redirects)\" = 0 ]"
check "T8 control matrix" "$NW/controls/assure.sh"

echo "----"
echo "PASSED=$ok FAILED=$bad"
[ "$bad" -eq 0 ]
