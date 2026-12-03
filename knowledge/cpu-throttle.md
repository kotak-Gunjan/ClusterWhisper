---
title: Pods crashing or hanging due to CPU throttling
tags: performance, cpu, resource-limits, edge-devices
source: https://docs.k3s.io/advanced#flags-and-environment-variables
---
## Symptoms
- Pods become unresponsive or crash with no clear error
- `kubectl top pod` shows near 100% CPU usage
- Node temperature is high, especially on Raspberry Pi
- Logs show timeout errors or slow processing

## Cause
Edge devices have limited CPU. Without resource requests/limits, one pod can starve others. The kernel also throttles the CPU if the device overheats.

## Fix
1. Check if CPU throttling is happening:
   ```bash
   cat /sys/class/thermal/cooling_device0/cur_state
   ```
   (non-zero means throttling)

2. Cool down the device: check airflow, add a heatsink, or allow recovery time.

3. Set resource requests and limits on pods:
   ```yaml
   resources:
     requests:
       cpu: "100m"
       memory: "64Mi"
     limits:
       cpu: "500m"
       memory: "256Mi"
   ```

4. For the master node, reduce K3s overhead:
   ```bash
   sudo systemctl edit k3s
   # Add: Environment="K3S_NODE_NAME=master"
   # Disable unused components if needed
   ```

5. Run only essential workloads on small edge devices.
