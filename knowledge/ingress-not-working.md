---
title: Ingress controller not routing traffic or stuck in Pending
tags: ingress, traefik, networking
source: https://docs.k3s.io/networking/ingress
---
## Symptoms
- Ingress shows `<pending>` or empty IP address
- Traffic to the ingress hostname/IP doesn't reach the backend service
- Backend service works fine when accessed directly

## Cause
Traefik (the default K3s ingress controller) is not running, misconfigured, or the host's load balancer IP is not assigned.

## Fix
1. Check Traefik is running:
   ```bash
   kubectl get pods -n kube-system | grep traefik
   kubectl logs -n kube-system -l app=traefik
   ```

2. Check the ingress definition:
   ```bash
   kubectl get ingress -A
   kubectl describe ingress <name> -n <namespace>
   ```

3. Verify the backend service and endpoints:
   ```bash
   kubectl get svc
   kubectl get endpoints
   ```

4. Test the service directly:
   ```bash
   kubectl port-forward svc/<service> 8080:80
   curl localhost:8080
   ```

5. For bare-metal K3s, Traefik needs a LoadBalancer IP. Install MetalLB or use `externalIPs`:
   ```bash
   kubectl patch svc traefik -n kube-system -p '{"spec":{"externalIPs":["<NODE_IP>"]}}'
   ```

6. Check DNS resolves to the ingress:
   ```bash
   nslookup myapp.example.com
   ```

7. Restart Traefik if misconfigured:
   ```bash
   kubectl rollout restart deployment traefik -n kube-system
   ```
