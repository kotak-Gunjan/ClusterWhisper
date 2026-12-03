---
title: Pods slow, hanging or crashing due to CPU throttling or overheating
tags: performance, cpu, throttling, resource-limits, edge-devices, raspberry-pi
source: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
---
## Symptoms
- Pods become slow or unresponsive, with timeouts in the logs
- `kubectl top pod` shows pods at their CPU limit
- Raspberry Pi feels slow and runs hot

## Cause
Two kinds of throttling: Kubernetes limits a container to its CPU limit, and a Raspberry Pi slows its CPU when it overheats or the power supply is too weak. Without requests and limits, one pod can starve others.

## Fix
1. Check Raspberry Pi throttling (`0x0` means no problem):
   ```bash
   vcgencmd get_throttled
   vcgencmd measure_temp
   ```
   Fix with a heatsink or fan and an official power supply.
2. Check pod usage (uses the metrics-server bundled with K3s):
   ```bash
   kubectl top pod -A
   kubectl top node
   ```
3. Set requests and limits on your pods:
   ```yaml
   resources:
     requests:
       cpu: "100m"
       memory: "64Mi"
     limits:
       cpu: "500m"
       memory: "256Mi"
   ```
4. On small devices, disable bundled components you don't use, in `/etc/rancher/k3s/config.yaml`:
   ```yaml
   disable:
     - traefik
     - servicelb
   ```
