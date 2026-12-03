---
title: Swap on Raspberry Pi and edge nodes (should it be disabled?)
tags: swap, memory, raspberry-pi, sd-card, system-config, linux
source: https://docs.k3s.io/installation/requirements
---
## Symptoms
- Guides say swap must be disabled before installing Kubernetes
- Node becomes very slow under memory pressure, pods time out instead of being restarted
- SD card wears out or the system freezes during heavy swapping
- `free -h` shows swap in use

## Cause
Unlike kubeadm, K3s starts even when swap is on. The problem is behaviour, not start-up: with swap, memory limits and evictions are less predictable, and heavy swapping on an SD card is slow and wears the card.

## Fix
1. Check swap:
   ```bash
   free -h
   swapon --show
   ```
2. Turn swap off now (until reboot):
   ```bash
   sudo swapoff -a
   ```
3. Turn it off permanently on Raspberry Pi OS:
   ```bash
   sudo dphys-swapfile swapoff
   sudo systemctl disable dphys-swapfile
   ```
   On Ubuntu or Debian, comment out the swap line in `/etc/fstab`.
4. Set memory requests and limits on your pods so the node is not overcommitted.
