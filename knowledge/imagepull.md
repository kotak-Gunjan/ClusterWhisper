---
title: ImagePullBackOff or ErrImagePull
tags: images, registry, crashloop
source: https://kubernetes.io/docs/concepts/containers/images/
---
## Symptoms
- Pod status `ImagePullBackOff` or `ErrImagePull`

## Cause
Typo in the image name or tag, a private registry without credentials, or the node has no internet access.

## Fix
1. See the exact error: `kubectl describe pod <pod>` (look at Events)
2. Check the name and tag exist in the registry
3. For a private registry, create a secret and reference it:
   `kubectl create secret docker-registry regcred --docker-server=<registry> --docker-username=<user> --docker-password=<password>`
   then add `imagePullSecrets: [{name: regcred}]` to the pod spec
4. For K3s you can also set registry credentials in `/etc/rancher/k3s/registries.yaml`
