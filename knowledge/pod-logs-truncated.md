---
title: Pod logs are truncated, missing or don't show recent entries
tags: logging, debugging, container-logs, kubelet
source: https://kubernetes.io/docs/concepts/cluster-administration/logging/
---
## Symptoms
- `kubectl logs <pod>` shows only partial output or nothing
- Logs from before a restart are missing
- Old log lines disappear quickly on busy pods

## Cause
The kubelet rotates container logs when they reach a size limit (10Mi by default) and keeps only a few files. After a container restarts, `kubectl logs` shows the new container unless you ask for the previous one.

## Fix
1. Get logs from the container before its last restart:
   ```bash
   kubectl logs <pod> --previous
   ```
2. Show recent lines with timestamps:
   ```bash
   kubectl logs <pod> --tail=100 --timestamps
   ```
3. For pods with several containers, name the container: `kubectl logs <pod> -c <container>`
4. Keep more logs by raising the kubelet limits in `/etc/rancher/k3s/config.yaml`:
   ```yaml
   kubelet-arg:
     - "container-log-max-size=50Mi"
     - "container-log-max-files=5"
   ```
   Then restart K3s (`k3s` or `k3s-agent`). Watch disk space on small SD cards.
5. For long-term history, send logs to a central system such as Loki or ELK.
