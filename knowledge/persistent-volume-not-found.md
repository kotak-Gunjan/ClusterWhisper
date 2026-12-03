---
title: PersistentVolumeClaim stays Pending - no volume provisioned
tags: storage, pvc, persistent-volumes, local-path, pending
source: https://docs.k3s.io/storage
---
## Symptoms
- `kubectl get pvc` shows `Pending`
- Pod events show it is waiting for a PersistentVolumeClaim
- No PersistentVolume is created

## Cause
K3s includes the local-path provisioner and a `local-path` storage class. A PVC stays Pending if it asks for a storage class that doesn't exist, the provisioner isn't running, local storage was disabled, or it asks for an access mode local-path can't provide (such as ReadWriteMany).

## Fix
1. Check the storage classes and what the PVC asks for:
   ```bash
   kubectl get storageclass
   kubectl describe pvc <name> -n <namespace>
   ```
2. Check the provisioner (it runs in `kube-system` in K3s):
   ```bash
   kubectl get pods -n kube-system -l app=local-path-provisioner
   kubectl logs -n kube-system -l app=local-path-provisioner
   ```
3. If `local-path` is missing, check `/etc/rancher/k3s/config.yaml` for `disable: local-storage` and remove it, then restart K3s. Don't apply the upstream provisioner manifest on top of K3s.
4. Use `ReadWriteOnce` with local-path. For storage shared across nodes, use NFS or Longhorn.
5. Volumes are stored on the node under `/var/lib/rancher/k3s/storage` by default.
