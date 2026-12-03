---
title: exec format error (wrong image architecture on ARM)
tags: raspberry-pi, arm64, images, docker, crashloop
source: https://docs.docker.com/build/building/multi-platform/
---
## Symptoms
- Pod in `CrashLoopBackOff`
- Logs show `exec /usr/local/bin/app: exec format error`

## Cause
The image was built only for amd64 (a laptop or CI runner) but the node is a Raspberry Pi (arm64).

## Fix
1. Check the node: `kubectl get nodes -L kubernetes.io/arch`
2. Build a multi-arch image:
   `docker buildx build --platform linux/amd64,linux/arm64 -t <registry>/<app>:<tag> --push .`
3. Check the image: `docker buildx imagetools inspect <registry>/<app>:<tag>`
