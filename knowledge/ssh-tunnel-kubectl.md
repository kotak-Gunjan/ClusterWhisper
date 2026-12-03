---
title: Access K3s cluster remotely through SSH tunnel
tags: remote-access, kubeconfig, networking
source: https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/
---
## Symptoms
- Need to manage K3s cluster from a remote machine
- Direct access to the server port is blocked by firewall
- Want to avoid exposing the API server to the internet

## Cause
K3s API server binds to port 6443 on the master node. For secure remote access without opening ports, use an SSH tunnel.

## Fix
1. On your local machine, copy the kubeconfig from the server:
   ```bash
   mkdir -p ~/.kube
   scp user@<SERVER_IP>:/etc/rancher/k3s/k3s.yaml ~/.kube/config-k3s
   ```

2. Update the server address in the config to localhost:
   ```bash
   sed -i 's/https:.*/https:\/\/127.0.0.1:6443/g' ~/.kube/config-k3s
   ```

3. Open an SSH tunnel (keeps running):
   ```bash
   ssh -nNT -L 6443:<SERVER_IP>:6443 user@<SERVER_IP>
   ```

4. In another terminal, use kubectl:
   ```bash
   export KUBECONFIG=~/.kube/config-k3s
   kubectl cluster-info
   ```

5. For persistent tunneling, add to `~/.ssh/config`:
   ```
   Host k3s-server
     HostName <SERVER_IP>
     User <USER>
     LocalForward 6443 <SERVER_IP>:6443
   ```

6. Then connect with:
   ```bash
   ssh -nNT k3s-server &
   export KUBECONFIG=~/.kube/config-k3s
   kubectl get nodes
   ```
