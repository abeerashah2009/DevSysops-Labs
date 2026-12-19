#!/usr/bin/env bash
PASS=0; FAIL=0
check() {
  local desc="$1"; shift
  if bash -c "$*" >/dev/null 2>&1; then
    echo "[PASS] $desc"; PASS=$((PASS+1))
  else
    echo "[FAIL] $desc"; FAIL=$((FAIL+1))
  fi
}
DANA_KC="$HOME/cka-lab/rbac/dana.kubeconfig"

echo "== Task 1: cluster and CNI =="
check "3 nodes Ready" '[ "$(kubectl get nodes --no-headers | grep -cw Ready)" -eq 3 ]'
check "calico-node ready on all nodes" 'kubectl -n kube-system rollout status ds/calico-node --timeout=10s'

echo "== Task 2: workloads =="
check "frontend has 3 ready replicas" '[ "$(kubectl -n tracker get deploy frontend -o jsonpath={.status.readyReplicas})" = 3 ]'
check "frontend runs nginx:1.26-alpine" '[ "$(kubectl -n tracker get deploy frontend -o jsonpath={.spec.template.spec.containers[0].image})" = nginx:1.26-alpine ]'
check "rolling update maxUnavailable=0" '[ "$(kubectl -n tracker get deploy frontend -o jsonpath={.spec.strategy.rollingUpdate.maxUnavailable})" = 0 ]'
check "readiness probe on /healthz" '[ "$(kubectl -n tracker get deploy frontend -o jsonpath={.spec.template.spec.containers[0].readinessProbe.httpGet.path})" = /healthz ]'
check "secret mounted in frontend" 'kubectl -n tracker exec deploy/frontend -- cat /etc/tracker/secret/token | grep -q s3cr3t-dev-token'

echo "== Task 3: helm, scheduling, quotas =="
check "metrics-server helm release deployed" 'helm -n kube-system status metrics-server | grep -q "STATUS: deployed"'
check "kubectl top nodes works" 'kubectl top nodes'
check "cka-worker2 tainted dedicated=batch" 'kubectl get node cka-worker2 -o jsonpath={.spec.taints[*].key} | grep -q dedicated'
check "nightly-report job succeeded" '[ "$(kubectl -n batch get job nightly-report -o jsonpath={.status.succeeded})" = 1 ]'
check "batch quota and limitrange exist" 'kubectl -n batch get resourcequota batch-quota && kubectl -n batch get limitrange batch-defaults'
check "frontend PDB exists" 'kubectl -n tracker get pdb frontend-pdb'

echo "== Task 4: networking =="
check "ingress serves frontend" 'curl --noproxy "*" -s -H "Host: tracker.local" http://localhost:8080/ | grep -q "Tracker frontend"'
check "ingress serves api" 'curl --noproxy "*" -s -H "Host: tracker.local" http://localhost:8080/api | grep -q "tracker-api"'
check "frontend can reach api" 'kubectl -n tracker exec deploy/frontend -- wget -qO- -T 3 http://api | grep -q tracker-api'
check "default namespace blocked from api" 'kubectl -n default run np-check-$RANDOM --rm -i --restart=Never --image=busybox:1.36 -- sh -c "wget -qO- -T 3 http://api.tracker >/dev/null 2>&1 && echo REACHABLE || echo BLOCKED" | grep -q BLOCKED'

echo "== Task 5: storage =="
check "archive-pvc Bound" '[ "$(kubectl -n tracker get pvc archive-pvc -o jsonpath={.status.phase})" = Bound ]'
check "data-redis-0 Bound" '[ "$(kubectl -n tracker get pvc data-redis-0 -o jsonpath={.status.phase})" = Bound ]'
check "redis key persisted" '[ "$(kubectl -n tracker exec redis-0 -- redis-cli GET shipment:1001)" = in-transit ]'
check "archive log on cka-worker" 'docker exec cka-worker test -s /mnt/archive/log.txt'

echo "== Task 6: RBAC =="
check "dana can list pods" "kubectl --kubeconfig=$DANA_KC -n tracker get pods"
check "dana cannot delete pods" '[ "$(kubectl auth can-i delete pods -n tracker --as dana --as-group tracker-devs)" = no ]'
check "dana can scale deployments" '[ "$(kubectl auth can-i update deployments --subresource=scale -n tracker --as dana --as-group tracker-devs)" = yes ]'
check "deploy-bot can list nodes" '[ "$(kubectl auth can-i list nodes --as system:serviceaccount:tracker:deploy-bot)" = yes ]'

echo "== Task 7: etcd =="
check "off-node snapshot exists" 'test -s $HOME/cka-lab/etcd/snapshot.db'
check "etcd uses restored data dir" 'docker exec cka-control-plane grep -q "path: /var/lib/etcd-restored" /etc/kubernetes/manifests/etcd.yaml'
check "post-backup configmap absent" '! kubectl -n tracker get configmap post-backup'

echo "== Task 8: troubleshooting =="
check "scheduler Running with correct kubeconfig" '[ "$(kubectl -n kube-system get pod kube-scheduler-cka-control-plane -o jsonpath={.status.phase})" = Running ] && docker exec cka-control-plane grep -q -- "--kubeconfig=/etc/kubernetes/scheduler.conf" /etc/kubernetes/manifests/kube-scheduler.yaml'
check "coredns 2 ready replicas" '[ "$(kubectl -n kube-system get deploy coredns -o jsonpath={.status.readyReplicas})" = 2 ]'
check "api service has endpoints" '[ -n "$(kubectl -n tracker get endpoints api -o jsonpath={.subsets[0].addresses[0].ip})" ]'

echo
echo "Result: $PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ]
