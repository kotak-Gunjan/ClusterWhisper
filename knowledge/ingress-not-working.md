---
title: Ingress not routing traffic or Traefik EXTERNAL-IP stuck Pending
tags: ingress, traefik, servicelb, networking, pending
source: https://docs.k3s.io/networking/networking-services
---
## Symptoms
- Ingress stuck Pending or the Traefik service shows `EXTERNAL-IP <pending>`
- Requests to the hostname or IP don't reach the app
- The app works with `kubectl port-forward`

## Cause
K3s ships Traefik as the ingress controller and ServiceLB to give it the node's IP. EXTERNAL-IP stays pending if ServiceLB is disabled or ports 80/443 are already used on the node. Routing fails if the Ingress points to the wrong service, port or ingress class.

## Fix
1. Check Traefik and its ServiceLB pods:
   ```bash
   kubectl get svc -n kube-system traefik
   kubectl get pods -n kube-system | grep -E 'traefik|svclb'
   ```
2. If EXTERNAL-IP is pending, check nothing else uses ports 80/443 on the node:
   ```bash
   sudo ss -tlnp | grep -E ':80 |:443 '
   ```
   Also check `--disable servicelb` is not set in `/etc/rancher/k3s/config.yaml` (or install MetalLB if you disabled it on purpose).
3. Check the Ingress and its backend:
   ```bash
   kubectl describe ingress <name> -n <namespace>
   kubectl get endpoints <service> -n <namespace>
   ```
   Empty endpoints mean the service selector doesn't match your pods.
4. Test the app directly:
   ```bash
   kubectl port-forward svc/<service> 8080:<port> -n <namespace>
   curl localhost:8080
   ```
5. Check Traefik logs:
   ```bash
   kubectl logs -n kube-system -l app.kubernetes.io/name=traefik
   ```
