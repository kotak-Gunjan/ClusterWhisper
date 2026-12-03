---
title: Pod stuck in Pending because of storage (PVC)
tags: storage, pvc, local-path
source: https://docs.k3s.io/storage
---
## Symptoms
- Pod stays `Pending`
- `kubectl describe pvc <name>` shows `waiting for first consumer` or `no persistent volumes available`

## Cause
K3s ships the `local-path` storage class. It creates the volume only once a pod is scheduled, and the volume is tied to that one node. Errors also happen if the storage class name in the PVC does not exist.

## Fix
1. List classes: `kubectl get storageclass`
2. Use `storageClassName: local-path` (or leave it empty to use the default)
3. Check the provisioner: `kubectl -n kube-system logs deploy/local-path-provisioner`
4. Remember the data stays on one node. For data shared across nodes, use NFS or Longhorn.
