#!/usr/bin/env bash
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/env.sh"

pass=0
fail=0

printf "%-4s %-16s %-55s %s\n" ID DOMAIN CONTROL RESULT

while IFS='|' read -r id domain control cmd; do
  [ -z "$id" ] && continue
  if bash -c "source '$SCRIPT_DIR/env.sh'; $cmd" >/dev/null 2>&1; then
    result=PASS
    pass=$((pass+1))
  else
    result=FAIL
    fail=$((fail+1))
  fi
  printf "%-4s %-16s %-55s %s\n" "$id" "$domain" "${control:0:55}" "$result"
done < "$NW/controls/matrix.txt"

echo "PASS=$pass FAIL=$fail"
[ "$fail" -eq 0 ]
