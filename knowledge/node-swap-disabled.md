---
title: Swap must be disabled - K3s refuses to run
tags: kubernetes-requirement, system-config, linux
source: https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin
---
## Symptoms
- K3s service fails to start
- Kubelet logs show: `running with swap on is not supported, please disable swap`
- `free -h` shows non-zero Swap

## Cause
Kubernetes (and K3s) doesn't support swap memory. Swap can cause unpredictable performance and memory pressure issues that break the scheduler.

## Fix
1. Check if swap is enabled:
   ```bash
   free -h
   swapon --show
   ```

2. Turn off swap immediately (until reboot):
   ```bash
   sudo swapoff -a
   ```

3. Disable swap permanently:
   - **For Ubuntu/Debian:**
     ```bash
     # Comment out the swap line in /etc/fstab
     sudo sed -i '/ swap / s/^/#/' /etc/fstab
     ```
   - **For Raspberry Pi OS:**
     ```bash
     sudo dphys-swapfile swapoff
     sudo dphys-swapfile uninstall
     sudo systemctl disable dphys-swapfile.service
     ```

4. After disabling, reboot to verify:
   ```bash
   sudo reboot
   free -h  # Should show 0 for Swap
   ```

5. Now install or start K3s:
   ```bash
   curl -sfL https://get.k3s.io | sh -
   # Or restart if already installed:
   sudo systemctl restart k3s
   ```
