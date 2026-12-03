---
title: 403 Forbidden, Unauthorized or permission denied with kubectl
tags: rbac, authentication, api-server, forbidden, kubeconfig
source: https://docs.k3s.io/cluster-access
---
## Symptoms
- `Error from server (Forbidden)` or `403 Forbidden`
- `You must be logged in to the server (Unauthorized)`
- `permission denied` reading `/etc/rancher/k3s/k3s.yaml`
- A service account can't access resources it needs

## Cause
Unauthorized means kubectl is using missing or wrong credentials. Forbidden means the user or service account is known but has no permission (RBAC). The K3s admin kubeconfig is readable only by root by default.

## Fix
1. Use the admin kubeconfig without changing its permissions:
   ```bash
   sudo k3s kubectl get nodes
   ```
   Or copy it for your user:
   ```bash
   mkdir -p ~/.kube
   sudo cp /etc/rancher/k3s/k3s.yaml ~/.kube/config
   sudo chown $(id -u):$(id -g) ~/.kube/config
   ```
2. Check what an account is allowed to do:
   ```bash
   kubectl auth can-i --list --as=system:serviceaccount:<namespace>:<serviceaccount>
   ```
3. Grant only what is needed, in one namespace:
   ```bash
   kubectl create role pod-reader --verb=get,list,watch --resource=pods -n <namespace>
   kubectl create rolebinding pod-reader --role=pod-reader \
     --serviceaccount=<namespace>:<serviceaccount> -n <namespace>
   ```
4. Note: `/var/lib/rancher/k3s/server/node-token` is for joining nodes, not for admin access. Keep it secret.
