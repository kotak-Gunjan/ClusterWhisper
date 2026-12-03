---
title: Wi-Fi instability makes nodes flap between Ready and NotReady
tags: networking, edge-devices, raspberry-pi, wifi, eviction
source: https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/#taint-based-evictions
---
## Symptoms
- Nodes switch between `Ready` and `NotReady`
- Pods are evicted and rescheduled after short network drops
- Packet loss or high latency between nodes on Wi-Fi

## Cause
Wi-Fi drops briefly. If a node stops reporting for longer than the grace period, it is marked NotReady, and after a while its pods are evicted to other nodes.

## Fix
1. Prefer wired Ethernet, especially for the server node. Raspberry Pi B models have an Ethernet port. Pi Zero models need a USB adapter.
2. Check Wi-Fi power saving, which often causes drops on Raspberry Pi:
   ```bash
   iw wlan0 get power_save
   sudo iw wlan0 set power_save off
   ```
3. Give nodes more time before they are marked NotReady. On the server, in `/etc/rancher/k3s/config.yaml`:
   ```yaml
   kube-controller-manager-arg:
     - "node-monitor-grace-period=60s"
   ```
   Then `sudo systemctl restart k3s`.
4. Give important pods longer before eviction with a toleration in the pod spec:
   ```yaml
   tolerations:
     - key: node.kubernetes.io/not-ready
       operator: Exists
       effect: NoExecute
       tolerationSeconds: 600
   ```
5. Watch node status: `kubectl get nodes -w`
