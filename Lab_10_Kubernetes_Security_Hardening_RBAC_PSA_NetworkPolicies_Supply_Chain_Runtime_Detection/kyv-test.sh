#!/bin/bash
IMAGE="$1"
kubectl --context kind-secure create --dry-run=server -f - <<YAML
apiVersion: v1
kind: Pod
metadata:
  name: kyv-test
  namespace: shop
spec:
  securityContext:
    runAsNonRoot: true
    runAsUser: 101
    seccompProfile:
      type: RuntimeDefault
  containers:
  - name: test
    image: ${IMAGE}
    securityContext:
      allowPrivilegeEscalation: false
      capabilities:
        drop: ["ALL"]
YAML
