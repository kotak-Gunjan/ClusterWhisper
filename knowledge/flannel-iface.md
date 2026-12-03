---
title: Wrong network interface chosen (Wi-Fi, VPN or multiple NICs)
tags: networking, flannel, wireguard, vpn, edge
source: https://docs.k3s.io/networking/basic-network-options
---
## Symptoms
- Nodes join but pod traffic between nodes fails
- `kubectl get nodes -o wide` shows an unexpected INTERNAL-IP (for example the Wi-Fi or Docker address)

## Cause
On devices with more than one interface (Ethernet plus Wi-Fi, or a VPN such as WireGuard or Tailscale), K3s picks the interface of the default route. That may not be the network the nodes share.

## Fix
Tell K3s which IP and interface to use on every node:
- `--node-ip=<ip-on-shared-network>`
- `--flannel-iface=<interface>` (for example `eth0`, `wg0` or `tailscale0`)

Add them to `/etc/rancher/k3s/config.yaml`:
```
node-ip: 100.64.0.5
flannel-iface: tailscale0
```
Then restart: `sudo systemctl restart k3s` (or `k3s-agent`).
