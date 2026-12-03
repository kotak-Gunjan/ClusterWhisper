"""Rule-based 'Is my device ready for K3s?' checklist. No AI needed."""

CHECKS = {
    "64-bit OS installed": "Install a 64-bit OS (for example Raspberry Pi OS Lite 64-bit). Most images are built for arm64.",
    "At least 1 GB RAM (2 GB+ for a server)": "Use the device as an agent only, or choose a model with more memory.",
    "Memory cgroup enabled": "Add `cgroup_memory=1 cgroup_enable=memory` to `/boot/firmware/cmdline.txt` and reboot.",
    "Static IP or DHCP reservation": "Reserve an IP on your router so nodes can always find the server.",
    "Unique hostname on each node": "Run `sudo hostnamectl set-hostname <name>`. Duplicate hostnames stop nodes joining.",
    "Ports 6443/tcp and 8472/udp open between nodes": "Allow them in ufw or your cloud security group.",
    "Swap disabled or accepted": "Kubernetes prefers no swap. Run `sudo dphys-swapfile swapoff` on Raspberry Pi OS.",
    "Using SSD or good SD card": "Cheap SD cards wear out quickly with etcd or database writes. Prefer an SSD over USB.",
}


def checklist(done: list[str]) -> str:
    done = set(done or [])
    missing = [k for k in CHECKS if k not in done]
    score = len(CHECKS) - len(missing)
    lines = [f"### Ready score: {score}/{len(CHECKS)}"]
    if not missing:
        lines.append("All set. Install with `curl -sfL https://get.k3s.io | sh -`")
    else:
        lines.append("**To do:**")
        lines += [f"- **{k}**: {CHECKS[k]}" for k in missing]
    return "\n".join(lines)
