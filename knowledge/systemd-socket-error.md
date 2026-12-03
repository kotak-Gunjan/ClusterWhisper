---
title: K3s service fails to start (port already in use or leftover install)
tags: install, systemd, permissions, socket, port
source: https://docs.k3s.io/installation/uninstall
---
## Symptoms
- `sudo systemctl status k3s` shows `Job for k3s.service failed`
- Logs show `address already in use`, `socket already in use` or `permission denied`
- Service keeps restarting

## Cause
Another program is already using a K3s port (6443 or 10250), often an old Kubernetes install such as MicroK8s, or a previous K3s install was not removed cleanly.

## Fix
1. Read the real error:
   ```bash
   sudo journalctl -u k3s -n 100 --no-pager
   ```
2. Find what is using the ports:
   ```bash
   sudo ss -tlnp | grep -E ':6443|:10250'
   ```
   Stop that service properly (for example `sudo snap stop microk8s`) instead of killing processes.
3. Make sure commands run with `sudo`. K3s needs root to manage `/var/lib/rancher/k3s` and `/etc/rancher/k3s`.
4. If the install is broken, remove it with the script K3s installed, then reinstall:
   ```bash
   /usr/local/bin/k3s-uninstall.sh          # on a server
   /usr/local/bin/k3s-agent-uninstall.sh    # on an agent
   curl -sfL https://get.k3s.io | sh -
   ```
   Uninstalling deletes cluster data on that node.
