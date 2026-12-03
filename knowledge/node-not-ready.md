---
title: Node stays NotReady or Unknown after joining
tags: agent, cluster-join, networking, notready
source: https://docs.k3s.io/installation/requirements#networking
---
## Symptoms
- `kubectl get nodes` shows a node as `NotReady` or `Unknown`
- Node appears briefly then stops reporting
- Agent logs show `connection refused` or `node not ready`

## Cause
The agent can't keep talking to the server (network, firewall or wrong address), the node has run out of memory or disk, or the network plugin isn't ready on that node.

## Fix
1. See why the node is not ready (look at Conditions and Events):
   ```bash
   kubectl describe node <node-name>
   ```
2. On the agent, read its logs. The kubelet runs inside this service:
   ```bash
   sudo journalctl -u k3s-agent -n 100 --no-pager
   ```
3. Check the server address and token the agent uses:
   ```bash
   sudo cat /etc/systemd/system/k3s-agent.service.env
   ```
   Compare `K3S_TOKEN` with the server's `/var/lib/rancher/k3s/server/node-token`.
4. Check connectivity from the agent to the server:
   ```bash
   nc -zv <SERVER_IP> 6443
   ```
   Nodes also need TCP 10250 and UDP 8472 (Flannel VXLAN) open between them.
5. Check memory and disk on the node: `free -h` and `df -h`.
6. Restart the agent: `sudo systemctl restart k3s-agent`
