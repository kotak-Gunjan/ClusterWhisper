---
title: Disk full - DiskPressure, evicted pods and no space left on device
tags: disk-space, storage, edge-devices, images, diskpressure
source: https://docs.k3s.io/cli/server
---
## Symptoms
- Node shows `DiskPressure` in `kubectl describe node`
- Pods are evicted or images fail to pull
- Logs show `no space left on device`
- `df -h` shows the root partition nearly full

## Cause
On small SD cards, container images, container logs and system logs fill the disk. When free space drops below the kubelet threshold, it evicts pods.

## Fix
1. See what is using space:
   ```bash
   df -h
   sudo du -sh /var/lib/rancher/k3s/* /var/log/* 2>/dev/null | sort -h
   ```
2. Remove unused container images:
   ```bash
   sudo k3s crictl rmi --prune
   ```
3. Shrink system logs:
   ```bash
   sudo journalctl --vacuum-size=100M
   ```
4. Don't delete files inside `/var/lib/rancher/k3s/agent/containerd` by hand. It can corrupt containerd.
5. Make the kubelet clean images earlier, in `/etc/rancher/k3s/config.yaml`:
   ```yaml
   kubelet-arg:
     - "image-gc-high-threshold=75"
     - "image-gc-low-threshold=60"
   ```
   Then restart K3s. For long-term use, prefer an SSD over an SD card.
