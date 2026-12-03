---
title: kubectl certificate error when using a public IP or hostname
tags: certificates, tls, kubeconfig, remote-access
source: https://docs.k3s.io/cli/server
---
## Symptoms
- `x509: certificate is valid for 127.0.0.1, 10.0.0.5, not 203.0.113.10`
- Remote `kubectl` works only from inside the network

## Cause
The API server certificate only lists the addresses K3s knew at install time. A public IP, DNS name or load balancer address is missing.

## Fix
1. Add the extra names in `/etc/rancher/k3s/config.yaml` on the server:
```
tls-san:
  - 203.0.113.10
  - k3s.example.com
```
2. Restart: `sudo systemctl restart k3s`
3. Copy `/etc/rancher/k3s/k3s.yaml` to your machine and change `server:` to the new address.
