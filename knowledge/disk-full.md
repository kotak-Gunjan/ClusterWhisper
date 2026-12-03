---
title: Disk full - pods failing to start and stuck on ImagePull
tags: disk-space, storage, edge-devices
source: https://kubernetes.io/docs/concepts/cluster-administration/manage-deployment/#setting-the-storage-requirement-for-an-api-object
---
## Symptoms
- Pods cannot pull images and show `ImagePullBackOff`
- Node shows `DiskPressure` condition when running `kubectl describe node`
- Kubelet logs show: `no space left on device`
- `df -h` shows root partition at 100% or close

## Cause
On edge devices with limited storage, container images, logs, and temp files accumulate quickly. K3s doesn't have automatic cleanup configured by default.

## Fix
1. Check disk usage:
   ```bash
   df -h
   du -sh /var/lib/k3s/*
   ```
2. Clean up old logs and containers:
   ```bash
   sudo k3s ctr images prune -a
   sudo journalctl --vacuum=100M
   ```
3. Remove old Docker/container data if present:
   ```bash
   sudo rm -rf /var/lib/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/*
   ```
4. Restart K3s:
   ```bash
   sudo systemctl restart k3s
   ```
5. For long-term: set kubelet eviction thresholds in K3s config (`/etc/systemd/system/k3s.service.env` or systemd drop-in).
