---
title: 403 Forbidden or permission denied accessing Kubernetes API
tags: rbac, authentication, api-server
source: https://kubernetes.io/docs/reference/access-authn-authz/rbac/
---
## Symptoms
- Error: `error: You must be logged in to the server (Unauthorized)` or `Forbidden`
- `kubectl` commands return `403 Forbidden`
- ServiceAccount can't access resources it needs

## Cause
RBAC (role-based access control) is blocking the user or service account. The kubeconfig is missing or outdated, or the service account has no permissions.

## Fix
1. Check if kubeconfig is set up correctly:
   ```bash
   export KUBECONFIG=/etc/rancher/k3s/k3s.yaml
   chmod 600 $KUBECONFIG
   kubectl cluster-info
   ```

2. For a service account in a pod, check the role and rolebinding:
   ```bash
   kubectl get serviceaccount -A
   kubectl get roles,rolebindings -A
   ```

3. Create a role and binding for a service account (example):
   ```bash
   cat <<EOF | kubectl apply -f -
   apiVersion: rbac.authorization.k8s.io/v1
   kind: ClusterRoleBinding
   metadata:
     name: my-app-admin
   roleRef:
     apiGroup: rbac.authorization.k8s.io
     kind: ClusterRole
     name: view
   subjects:
   - kind: ServiceAccount
     name: default
     namespace: default
   EOF
   ```

4. For administrative access, use the cluster admin token (on the master node):
   ```bash
   cat /var/lib/rancher/k3s/server/node-token
   ```

5. Check RBAC logs on the API server:
   ```bash
   sudo journalctl -u k3s -n 50 | grep -i rbac
   ```
