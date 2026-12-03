---
title: K3s fails to start on Raspberry Pi (memory cgroup missing)
tags: raspberry-pi, install, cgroups
source: https://docs.k3s.io/installation/requirements
---
## Symptoms
- `k3s` service keeps restarting after install on a Raspberry Pi
- Logs show: `failed to find memory cgroup (v2)` or `Failed to find memory cgroup, you may need to add "cgroup_memory=1 cgroup_enable=memory" to your linux cmdline`

## Cause
Raspberry Pi OS does not enable the memory cgroup by default. K3s (and the kubelet) needs it to manage container memory.

## Fix
1. Open the boot command line file:
   - Raspberry Pi OS Bookworm: `/boot/firmware/cmdline.txt`
   - Older releases: `/boot/cmdline.txt`
2. Add to the end of the existing single line (do not add a new line):
   `cgroup_memory=1 cgroup_enable=memory`
3. Reboot: `sudo reboot`
4. Check the service: `sudo systemctl status k3s`
