---
title: Pods on different nodes cannot reach each other (ports and firewall)
tags: networking, flannel, firewall, ports
source: https://docs.k3s.io/installation/requirements#inbound-rules-for-k3s-nodes
---
## Symptoms
- Pods on the same node talk fine, pods on different nodes time out
- DNS lookups fail from pods on agent nodes

## Cause
The default Flannel VXLAN network needs UDP 8472 open between all nodes. A firewall (ufw, firewalld or a cloud security group) often blocks it.

## Fix
Allow these between nodes:
- TCP 6443: Kubernetes API (agents to server)
- UDP 8472: Flannel VXLAN (all nodes)
- TCP 10250: kubelet metrics (all nodes)
- TCP 2379-2380: only for HA with embedded etcd (servers)

Example with ufw: `sudo ufw allow from <node-subnet> to any port 8472 proto udp`
