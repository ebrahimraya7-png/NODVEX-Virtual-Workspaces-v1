# NODVEX

NODVEX is an open-source collaborative virtual workspace platform. It creates
isolated Ubuntu Linux environments with QEMU/KVM and exposes team management,
shared storage, real-time collaboration, and a Qt desktop client.

## Included

- FastAPI REST API with JWT authentication
- PostgreSQL production database and SQLite local development fallback
- Team roles, membership, workspace lifecycle, and audit-ready data model
- QEMU/KVM VM provisioning, start, stop, status, and persistent qcow2 disks
- Shared team storage with file version snapshots
- WebSocket presence, chat, and cursor events
- Qt 6 desktop client for login, teams, workspaces, and VNC launch
- Docker Compose deployment and Ubuntu cloud-image setup

## Quick start

```bash
./scripts/setup.sh
NODVEX_DATABASE_URL=sqlite:///./nodvex.db \
  .venv/bin/uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs`.

For PostgreSQL:

```bash
docker compose -f deployment/docker/docker-compose.yml up --build
```

Create an Ubuntu template:

```bash
./scripts/create-ubuntu-image.sh
```

Build the desktop client:

```bash
cmake -S client/desktop -B build/desktop
cmake --build build/desktop
```

Run tests:

```bash
.venv/bin/pytest
```

## Security

NODVEX is a host-management platform. Production deployments must use TLS,
strong secrets, host firewalling, a reverse proxy, KVM isolation, resource
quotas, backups, and a non-root server account. VNC is loopback-only by default.
