#!/usr/bin/env bash
set -uo pipefail

LAB="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$LAB"

PASS=0
FAIL=0

check() {
    local description="$1"
    shift
    if "$@" >/dev/null 2>&1; then
        printf 'PASS: %s\n' "$description"
        ((PASS+=1))
    else
        printf 'FAIL: %s\n' "$description"
        ((FAIL+=1))
    fi
}

echo "===== SERVER MAINTENANCE LAB VALIDATION ====="

# 1-7: Required tools
check "ShellCheck installed" command -v shellcheck
check "Bats installed" command -v bats
check "timeout installed" command -v timeout
check "flock installed" command -v flock
check "curl installed" command -v curl
check "tar installed" command -v tar
check "sha256sum installed" command -v sha256sum

# 8-15: Project files and evidence
check "maint.sh executable" test -x bin/maint.sh
check "install-cron.sh executable" test -x bin/install-cron.sh
check "Configuration exists" test -s etc/maint.conf
check "Bats test file exists" test -s tests/maint.bats
check "README exists" test -s README.md
check "Task 6 evidence exists" test -s evidence/task-06-health-checks.txt
check "Task 7 evidence exists" test -s evidence/task-07-bats-testing.txt
check "Task 8 evidence exists" test -s evidence/task-08-cron-scheduling.txt

# 16-18: Static analysis and tests
check "ShellCheck project scripts" shellcheck bin/*.sh lib/*.sh setup/*.sh
check "Bash syntax checks" bash -n bin/maint.sh
check "All Bats tests pass" bats tests

# 19-20: CLI
check "CLI help works" bin/maint.sh -h
check "CLI version works" bin/maint.sh -V

# 21-24: Cron and health
check "Exactly one cron block" bash -c '[[ "$(crontab -l 2>/dev/null | grep -c "^# BEGIN maint-lab$")" -eq 1 ]]'
check "Production cron schedule set" bash -c 'crontab -l 2>/dev/null | grep -q "^30 2 \* \* \* timeout 1800 "'
check "Cron execution log exists" test -s var/log/cron.log
check "HTTP health endpoint responds" curl -fsS http://127.0.0.1:8080/health.txt

echo
echo "RESULT: $PASS passed, $FAIL failed"
(( FAIL == 0 ))
