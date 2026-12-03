---
title: Pod logs are truncated or don't show recent entries
tags: logging, debugging, container-logs
source: https://kubernetes.io/docs/concepts/cluster-administration/logging/
---
## Symptoms
- `kubectl logs <pod>` shows only partial output or empty logs
- Logs don't include recent activity
- Previous container logs are unavailable: `Error from server: container <name> in pod <name> is waiting to start: BackOff`

## Cause
On edge devices with limited storage, container logs fill up and are rotated or deleted. Kubelet may also have log size limits configured too low.

## Fix
1. Check if the pod container is running:
   ```bash
   kubectl get pod <name> -o yaml | grep -A 5 "containerStatuses"
   ```

2. View logs with size and line limits:
   ```bash
   kubectl logs <pod> --tail=50
   kubectl logs <pod> --timestamps=true
   ```

3. Try to get previous logs:
   ```bash
   kubectl logs <pod> --previous
   ```

4. If logs are disk-full, clean up:
   ```bash
   sudo du -sh /var/log/pods/
   sudo journalctl --vacuum=50M
   ```

5. Check kubelet's container log size limits:
   ```bash
   sudo cat /etc/systemd/system/k3s.service | grep -i container
   # Or check the kubelet config:
   sudo systemctl cat k3s | grep -i kubeconfig
   ```

6. Increase container log retention:
   ```bash
   cat <<EOF | sudo tee /etc/systemd/system/k3s.service.d/container-logs.conf
   [Service]
   Environment="KUBELET_EXTRA_ARGS=--container-log-max-size=50Mi --container-log-max-files=5"
   EOF
   sudo systemctl daemon-reload
   sudo systemctl restart k3s
   ```
