---
title: Wi-Fi instability causes pod eviction and cluster flakiness
tags: networking, edge-devices, raspberry-pi, wifi
source: https://docs.k3s.io/advanced#flags-and-environment-variables
---
## Symptoms
- Nodes frequently show `NotReady` and recover
- Pods are evicted randomly: `The node had condition: NodeNotReady`
- Network latency or packet loss between nodes
- Cluster is unreliable on Raspberry Pi over Wi-Fi

## Cause
Wi-Fi is inherently unstable compared to wired Ethernet. Brief disconnections cause Kubernetes to think nodes are dead. On edge clusters with limited resources, recovery is slow.

## Fix
1. **Best practice:** Use Gigabit Ethernet cables instead of Wi-Fi:
   - Raspberry Pi 4 has Ethernet; older models need a USB adapter
   - Provides stable, low-latency networking for a reliable cluster

2. If Wi-Fi is unavoidable, adjust node eviction tolerances:
   ```bash
   cat <<EOF | sudo tee /etc/systemd/system/k3s.service.d/kube-controller.conf
   [Service]
   Environment="K3S_CONTROLLER_EXTRA_ARGS=--node-monitor-period=5s --node-monitor-grace-period=30s --pod-eviction-timeout=30s"
   EOF
   sudo systemctl daemon-reload
   sudo systemctl restart k3s
   ```

3. Enable node problem detector (optional):
   ```bash
   kubectl apply -f https://raw.githubusercontent.com/kubernetes/node-problem-detector/master/config/node-problem-detector.yaml
   ```

4. Monitor node status:
   ```bash
   watch kubectl get nodes -o wide
   ```

5. For multi-node clusters, run only critical services (control plane) on wired connections, and tolerate flakiness on Wi-Fi agent nodes.
