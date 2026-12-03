---
title: PersistentVolumeClaim stays Pending - no volume provisioned
tags: storage, pvc, persistent-volumes
source: https://kubernetes.io/docs/concepts/storage/persistent-volumes/
---
## Symptoms
- `kubectl get pvc` shows `Pending` status
- Pod waiting for volume: `pod is waiting on PersistentVolumeClaim`
- No `PersistentVolume` created

## Cause
K3s uses the local-path storage provider by default, but it must exist and be healthy. The storage class is missing or the node directory doesn't exist.

## Fix
1. Check the storage class:
   ```bash
   kubectl get storageclass
   ```

2. If `local-path` is missing or broken, reinstall it:
   ```bash
   kubectl apply -f https://raw.githubusercontent.com/rancher/local-path-provisioner/master/deploy/local-path-storage.yaml
   ```

3. Check the provisioner logs:
   ```bash
   kubectl logs -n local-path-storage -l app=local-path-provisioner
   ```

4. Ensure the node has the data directory:
   ```bash
   sudo mkdir -p /opt/local-path-provisioner
   sudo chmod 777 /opt/local-path-provisioner
   ```

5. If using a different storage class, ensure it's installed and the backing storage exists (e.g., NFS server is reachable).

6. For testing, create a simple PVC:
   ```bash
   cat <<EOF | kubectl apply -f -
   apiVersion: v1
   kind: PersistentVolumeClaim
   metadata:
     name: test-pvc
   spec:
     accessModes:
       - ReadWriteOnce
     storageClassName: local-path
     resources:
       requests:
         storage: 1Gi
   EOF
   ```
