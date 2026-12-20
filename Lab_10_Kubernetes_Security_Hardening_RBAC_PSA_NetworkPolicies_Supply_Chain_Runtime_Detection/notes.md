## Task 1 – Independent kube-bench Finding

### Check 1.1.12 – Ensure that the etcd data directory ownership is set to etcd:etcd

This check protects the etcd database files from unauthorized access or modification by ensuring that they are owned by the dedicated etcd user and group. In a kind lab cluster, etcd runs inside a container and its data directory ownership may differ from a traditional production Kubernetes host, so this finding can reasonably remain failing in this environment.

## Task 8 Reflection

Pod Security Admission with the restricted profile enforces
non-root execution. The outsider probe runs as UID 101,
and its attempt to read /etc/shadow was denied.

Falco successfully detected an interactive shell and wget
execution in the shop namespace using the custom rule.

The sensitive-file Falco alert was not observed, so that
specific detection remains unverified.
