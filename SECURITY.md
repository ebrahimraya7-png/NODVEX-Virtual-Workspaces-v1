# Security Policy

Report vulnerabilities privately to the project maintainers. Do not open a public
issue for an unpatched vulnerability. Include affected component, reproduction
steps, impact, and suggested mitigation.

NODVEX manages host processes, disks, and network access. Production deployments
must use TLS, strong secrets, firewall rules, a non-root service account, KVM
isolation, resource quotas, backups, and loopback-only VNC. Never expose QEMU
monitors or VNC ports directly to the internet.
