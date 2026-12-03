---
title: kubectl hangs or times out (API server not responding)
tags: api-server, kubectl, hangs, timeout, debugging
source: https://docs.k3s.io/cluster-access
---
## Symptoms
- `kubectl get pods` or any `kubectl` command hangs
- `The connection to the server ... was refused` or `i/o timeout`
- Workloads may still be running

## Cause
In K3s the API server runs inside the `k3s` process on the server node. It stops answering if the service is down, the node is out of memory or disk, the datastore is slow (common on SD cards), or kubectl points to the wrong address.

## Fix
1. Check kubectl is pointing at the right server:
   ```bash
   kubectl config view --minify | grep server
   ```
2. Test the API port. Any reply, even `401 Unauthorized`, means the API server is up:
   ```bash
   curl -k https://<SERVER_IP>:6443/livez
   ```
3. On the server node, check K3s and its logs (API server logs are in here):
   ```bash
   sudo systemctl status k3s
   sudo journalctl -u k3s -n 100 --no-pager
   ```
4. Check memory and disk on the server:
   ```bash
   free -h
   df -h
   ```
5. Use a timeout so commands fail fast while debugging:
   ```bash
   kubectl get nodes --request-timeout=10s
   ```
6. Restart K3s: `sudo systemctl restart k3s`. On a Raspberry Pi, an SSD instead of an SD card makes the datastore much more reliable.
