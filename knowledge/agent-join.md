---
title: Agent node does not join the cluster
tags: join, agent, token, networking
source: https://docs.k3s.io/quick-start
---
## Symptoms
- `kubectl get nodes` on the server does not list the new node
- Agent logs show `failed to get CA certs`, `connection refused` or `401 Unauthorized`

## Cause
Usually one of: wrong server URL, wrong or expired token, or port 6443 blocked between the agent and the server.

## Fix
1. On the server, read the token: `sudo cat /var/lib/rancher/k3s/server/node-token`
2. On the agent, install with the server URL and token:
   `curl -sfL https://get.k3s.io | K3S_URL=https://<server-ip>:6443 K3S_TOKEN=<token> sh -`
3. From the agent, test the port: `nc -zv <server-ip> 6443`
4. Check agent logs: `sudo journalctl -u k3s-agent -f`
5. `401 Unauthorized` means the token is wrong. Re-run the install with the correct token.
