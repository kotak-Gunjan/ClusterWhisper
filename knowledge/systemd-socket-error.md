---
title: K3s fails to start - socket permission or unit file error
tags: install, systemd, permissions
source: https://docs.k3s.io/installation/uninstall
---
## Symptoms
- `sudo systemctl status k3s` shows error: `Job for k3s.service failed`
- Logs show: `cannot open shared object file`, `permission denied`, or `socket already in use`
- Service keeps restarting or failing to start

## Cause
K3s service file is misconfigured, another process is using the port, or there's a permission issue with the kubeconfig or data directory.

## Fix
1. Check the full error:
   ```bash
   sudo systemctl status k3s -l
   sudo journalctl -u k3s -n 100
   ```

2. If port is already in use:
   ```bash
   sudo ss -tlnp | grep 6443
   sudo ss -tlnp | grep 10250
   # Kill any existing k3s processes:
   sudo pkill -f k3s
   sudo pkill -f containerd
   ```

3. Check permissions on the data directory:
   ```bash
   ls -la /var/lib/rancher/k3s/
   sudo chmod 755 /var/lib/rancher/k3s
   ```

4. If the kubeconfig is corrupted, regenerate it:
   ```bash
   sudo rm /etc/rancher/k3s/k3s.yaml
   sudo systemctl restart k3s
   ```

5. Completely uninstall and reinstall:
   ```bash
   curl -sfL https://get.k3s.io | sh -s - --uninstall
   # Remove residual files:
   sudo rm -rf /var/lib/rancher/k3s /etc/rancher/k3s
   # Reinstall:
   curl -sfL https://get.k3s.io | sh -
   ```

6. Enable and start the service:
   ```bash
   sudo systemctl enable k3s
   sudo systemctl start k3s
   sudo systemctl status k3s
   ```
