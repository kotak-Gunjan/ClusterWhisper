---
title: Node stays NotReady or Unknown after joining
tags: agent, cluster-join, networking
source: https://docs.k3s.io/cluster-access#kubectl-configuration-file
---
## Symptoms
- `kubectl get nodes` shows the agent as `NotReady` or `Unknown`
- Node appears briefly then disappears from the list
- Logs show: `node not ready` or `connection refused`

## Cause
The agent cannot communicate with the server over the network, the join token is wrong, or kubelet is stuck in a crash loop.

## Fix
1. Check the agent logs:
   ```bash
   sudo journalctl -u k3s-agent -n 50
   ```

2. Verify the join token and server address:
   ```bash
   cat /var/lib/rancher/k3s/agent/etc/node-token
   # Token should match: cat /var/lib/rancher/k3s/server/node-token
   ```

3. Check network connectivity from agent to server:
   ```bash
   curl -k https://<SERVER_IP>:6443/healthz
   ```

4. If network is blocked, check firewall on both sides:
   - Server needs port 6443 (API server) and 10250 (kubelet)
   - Agent needs outbound access to server

5. Restart the agent:
   ```bash
   sudo systemctl restart k3s-agent
   ```

6. Check kubelet on the node:
   ```bash
   sudo systemctl status k3s-agent
   kubectl logs -n kube-system -l component=kubelet
   ```
