# NODVEX Architecture

NODVEX uses a thin management plane over QEMU/KVM. The server owns authentication,
teams, workspace metadata, storage authorization, audit events, and VM lifecycle.
QEMU owns the actual Linux guest and VNC display.

```text
Qt Desktop -> FastAPI REST / WebSocket -> PostgreSQL
                    |                         |
                    |-> QEMU/KVM manager      |
                    |-> Shared storage         |
                    `-> Audit and presence
```

## Trust boundaries

- The desktop never connects directly to QEMU process control.
- Only the server opens QEMU process and disk paths.
- VNC is bound to loopback by default and must be tunnelled by a reverse proxy.
- Team storage paths are resolved beneath the team's storage directory.
- Every state-changing API operation is authorized by team membership and role.

## Production topology

Run PostgreSQL and the API in containers. Run QEMU on a Linux host with KVM access.
The server process needs access to `/dev/kvm`, the VM disk directory, and QEMU
binary. Put TLS termination and authentication at a reverse proxy before exposing
the API or VNC tunnel.
