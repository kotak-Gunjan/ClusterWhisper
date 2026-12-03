---
title: DNS resolution fails for pod-to-pod communication
tags: dns, coredns, networking, edge-devices
source: https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/
---
## Symptoms
- Pods can't reach services by name (e.g., `curl myservice`)
- `nslookup` or `dig` fails inside pods
- Cross-node communication fails, same-node works
- Error: `Name or service not known`

## Cause
CoreDNS is not running, misconfigured, or the pod's DNS search domain is wrong. Common on edge clusters after incomplete installation.

## Fix
1. Check if CoreDNS is running:
   ```bash
   kubectl get pods -n kube-system
   kubectl logs -n kube-system -l k8s-app=kube-dns
   ```

2. If CoreDNS pod is pending, check node resources:
   ```bash
   kubectl describe node
   ```

3. Test DNS from a pod:
   ```bash
   kubectl run -it --rm debug --image=alpine --restart=Never -- sh
   # Inside the pod:
   nslookup kubernetes.default
   ```

4. Check the pod's /etc/resolv.conf:
   ```bash
   kubectl exec <pod> -- cat /etc/resolv.conf
   ```

5. If CoreDNS is broken, reinstall or restart it:
   ```bash
   kubectl rollout restart deployment coredns -n kube-system
   ```

6. For DNS to work across nodes, ensure network plugin (Flannel) is healthy and all nodes can reach each other.
