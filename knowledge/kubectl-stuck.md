---
title: kubectl commands hang or time out when API server is unresponsive
tags: api-server, debugging, network
source: https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics/
---
## Symptoms
- `kubectl get pods` or any `kubectl` command hangs forever
- Request times out: `The connection to the server was refused`
- API server is unreachable but the cluster is still running

## Cause
K3s API server is overwhelmed, crashed, or has network issues. On resource-constrained edge devices, it can become unresponsive under load.

## Fix
1. Test API server directly:
   ```bash
   curl -k https://<SERVER_IP>:6443/healthz
   # or from the server itself:
   curl -k https://127.0.0.1:6443/healthz
   ```

2. If timeout, check the K3s service:
   ```bash
   sudo systemctl status k3s
   sudo journalctl -u k3s -n 50
   ```

3. Check if the process is running:
   ```bash
   ps aux | grep k3s
   sudo systemctl restart k3s
   ```

4. If still stuck, increase the kubectl timeout:
   ```bash
   kubectl --request-timeout=10s get pods
   ```

5. Check API server resource usage:
   ```bash
   kubectl top pod -n kube-system
   ```

6. If the server is out of memory or disk, restart and clean up:
   ```bash
   sudo systemctl restart k3s
   # Or on the server node:
   sudo /usr/local/bin/k3s-killall.sh
   sudo systemctl start k3s
   ```

7. For persistent stability, monitor API server metrics:
   ```bash
   kubectl logs -n kube-system -l component=kube-apiserver
   ```
