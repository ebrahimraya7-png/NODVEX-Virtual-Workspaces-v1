 <div align="center">

# NODVEX

### VIRTUAL WORKSPACE PLATFORM

**Manage. Connect. Virtualize.**

An open-source platform that brings desktop workspace management, team collaboration, backend services, and virtual machine infrastructure together.

<br/>

[![Version](https://img.shields.io/badge/Version-0.1.0-7957D5?style=flat-square)](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1)
[![Status](https://img.shields.io/badge/Status-Active%20Development-168AAD?style=flat-square)](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1)
[![License](https://img.shields.io/badge/License-AGPL--3.0--or--later-64748B?style=flat-square)](LICENSE)
[![Language](https://img.shields.io/badge/Backend-Python-3776AB?style=flat-square)](https://www.python.org/)
[![Desktop](https://img.shields.io/badge/Desktop-C%2B%2B20-00599C?style=flat-square)](https://isocpp.org/)

<br/>

[Overview](#overview) · [Features](#features) · [Architecture](#architecture) · [Technology](#technology-stack) · [Getting Started](#getting-started) · [Contributing](#contributing)

<br/>

**Created and developed by [Ibrahim Raya](https://github.com/ebrahimraya7-png)**

</div>

---

## Table of Contents

- [Overview](#overview)
- [Project Vision](#project-vision)
- [Features](#features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Running the Backend](#running-the-backend)
- [Building the Desktop Client](#building-the-desktop-client)
- [Testing](#testing)
- [Security](#security)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)
- [Project Information](#project-information)

---

## Overview

**NODVEX** is an open-source collaborative virtual workspace platform.

It is designed to connect three important areas of computing:

1. **Desktop Application** — A native graphical client for interacting with the platform.
2. **Backend Services** — An API-driven service responsible for authentication, teams, workspaces, and application operations.
3. **Virtualization Infrastructure** — A QEMU/KVM-based foundation for managing virtual computing environments.

NODVEX aims to make virtual workspace operations easier to organize and manage through one connected platform.

The project is currently under active development.

## Project Vision

The long-term vision of NODVEX is to provide a unified environment where users and teams can manage their workspaces and virtual computing resources through a consistent desktop experience.

The project is guided by five principles:

| Principle | Description |
|---|---|
| Unified Experience | Connect workspace operations through one platform. |
| Modularity | Keep desktop, backend, and infrastructure components separated. |
| Virtualization | Build on established virtual machine technologies. |
| Collaboration | Provide team-oriented workspace functionality. |
| Extensibility | Design components to support future development. |

## Features

The following capabilities are documented in the project's initial release.

### Desktop Application

- Native desktop client built with C++20.
- Qt 6 graphical interface.
- Backend connectivity.
- Live server health check.

### Backend Services

- FastAPI application.
- Authentication endpoints.
- Team and role management.
- Workspace APIs.
- Application service integration.

### Virtualization

- QEMU/KVM integration.
- Virtual machine provisioning.
- Start and stop operations.
- Persistent QCOW2 virtual disks.

### Collaboration and Storage

- WebSocket-based real-time events.
- Presence events.
- Chat events.
- Cursor activity events.
- Team storage.
- Version snapshots.

### Deployment and Development

- Docker Compose local deployment.
- SQLite and PostgreSQL support.
- Automated tests.
- CI configuration.
- Security and architecture documentation.

> Feature availability and maturity may vary. The initial release is not a declaration of production readiness.

## Architecture

NODVEX separates its desktop interface, backend services, data layer, and virtualization infrastructure.

```mermaid
flowchart TB
    USER["User"]

    subgraph DESKTOP["DESKTOP CLIENT"]
        UI["Qt 6 Interface"]
        CORE["C++20 Application"]
        NET["HTTP / WebSocket Client"]
        UI --> CORE
        CORE --> NET
    end

    subgraph SERVER["BACKEND SERVICES"]
        API["FastAPI"]
        AUTH["Authentication"]
        TEAMS["Teams & Roles"]
        WORKSPACES["Workspace APIs"]
        STORAGE["Storage Services"]
        REALTIME["Real-time Events"]

        API --> AUTH
        API --> TEAMS
        API --> WORKSPACES
        API --> STORAGE
        API --> REALTIME
    end

    subgraph DATA["DATA LAYER"]
        DB[("SQLite / PostgreSQL")]
        FILES["Persistent Storage"]
    end

    subgraph VIRTUAL["VIRTUALIZATION"]
        MANAGER["QEMU Manager"]
        HYPERVISOR["QEMU / KVM"]
        VM["Virtual Machines"]
        MANAGER --> HYPERVISOR
        HYPERVISOR --> VM
    end

    USER --> UI
    NET <-->|"HTTP / WebSocket"| API
    AUTH --> DB
    TEAMS --> DB
    WORKSPACES --> DB
    STORAGE --> FILES
    WORKSPACES --> MANAGER
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| Desktop Client | User interaction and platform access |
| FastAPI Backend | API endpoints and application services |
| Authentication | User authentication and access workflows |
| Team Services | Team and role operations |
| Workspace Services | Workspace-related API operations |
| Storage | Persistent application and team data |
| Real-time Services | WebSocket-based communication |
| Virtualization Manager | QEMU/KVM virtual machine operations |

## Technology Stack

NODVEX uses established technologies for native desktop development, backend engineering, and virtualization.

### Desktop Development

<p>
<a href="https://isocpp.org/"><img src="https://img.shields.io/badge/C%2B%2B-20-00599C?style=flat-square" alt="C++20"/></a>
<a href="https://www.qt.io/"><img src="https://img.shields.io/badge/Qt-6-41CD52?style=flat-square" alt="Qt 6"/></a>
<a href="https://cmake.org/"><img src="https://img.shields.io/badge/CMake-Build%20System-064F8C?style=flat-square" alt="CMake"/></a>
</p>

### Backend Development

<p>
<a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square" alt="Python"/></a>
<a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-REST%20API-009688?style=flat-square" alt="FastAPI"/></a>
<a href="https://www.uvicorn.org/"><img src="https://img.shields.io/badge/Uvicorn-ASGI-4051B5?style=flat-square" alt="Uvicorn"/></a>
<a href="https://www.sqlalchemy.org/"><img src="https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=flat-square" alt="SQLAlchemy"/></a>
</p>

### Databases and Infrastructure

<p>
<a href="https://www.postgresql.org/"><img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=flat-square" alt="PostgreSQL"/></a>
<a href="https://www.sqlite.org/"><img src="https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square" alt="SQLite"/></a>
<a href="https://www.qemu.org/"><img src="https://img.shields.io/badge/QEMU-Virtualization-FF6600?style=flat-square" alt="QEMU"/></a>
<a href="https://www.linux-kvm.org/"><img src="https://img.shields.io/badge/KVM-Hypervisor-6C3483?style=flat-square" alt="KVM"/></a>
<a href="https://www.docker.com/"><img src="https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square" alt="Docker Compose"/></a>
</p>

## Repository Structure

```text
NODVEX-Virtual-Workspaces-v1/
│
├── .github/
│   └── workflows/
│
├── backend/
│   └── app/
│       ├── api/
│       ├── config/
│       ├── database/
│       └── main.py
│
├── client/
│   └── desktop/
│       ├── CMakeLists.txt
│       └── src/
│           ├── main.cpp
│           ├── MainWindow.cpp
│           └── MainWindow.h
│
├── deployment/
├── docs/
├── scripts/
│   └── setup.sh
├── tests/
├── virtualization/
├── website/
│
├── .env.example
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
├── README.md
└── SECURITY.md
```

## Getting Started

### Requirements

| Requirement | Version |
|---|---|
| Python | 3.11 or later |
| C++ Compiler | C++20 compatible |
| Qt | Qt 6 |
| CMake | 3.16 or later |
| QEMU | Compatible installed version |
| KVM | Linux virtualization support |
| Git | Recent version |

### 1. Clone the Repository

```bash
git clone https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1.git

cd NODVEX-Virtual-Workspaces-v1
```

### 2. Prepare the Environment

The repository includes a setup script:

```bash
./scripts/setup.sh
```

This script creates the Python virtual environment, installs the project and development dependencies, and prepares the local storage directories.

### 3. Configure Environment Variables

```bash
cp .env.example .env
```

Review `.env` and configure the required values for your local environment. Do not commit secrets.

## Running the Backend

Start the development server:

```bash
.venv/bin/uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

Check the health endpoint:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "ok",
  "service": "nodvex"
}
```

## Building the Desktop Client

The desktop client is configured through CMake and requires Qt 6 components:

- Core
- Gui
- Widgets
- Network

Configure the build:

```bash
cmake -S client/desktop -B build/desktop -DCMAKE_BUILD_TYPE=Release
```

Build the application:

```bash
cmake --build build/desktop --parallel 2
```

The build configuration produces the `nodvex-desktop` executable.

## Testing

Run the project's automated tests:

```bash
.venv/bin/pytest
```

Development dependencies are installed by the setup script.

## Security

NODVEX interacts with host processes, virtual disks, and network resources. Secure configuration is essential.

Production deployments should follow the project's security policy, including:

- TLS for network communication.
- Strong secrets and secure configuration.
- Firewall restrictions.
- Non-root service accounts.
- Appropriate KVM isolation and resource quotas.
- Backups for persistent data.
- Loopback-only VNC access.

Never expose QEMU monitor interfaces or VNC ports directly to the public internet.

See [SECURITY.md](SECURITY.md).

## Roadmap

The following areas represent the project's ongoing development direction.

| Area | Objective |
|---|---|
| Desktop Experience | Refine the native Qt interface |
| Backend | Improve API reliability and service organization |
| Workspaces | Expand workspace lifecycle workflows |
| Virtualization | Improve VM management and isolation |
| Collaboration | Expand team and real-time capabilities |
| Storage | Improve storage workflows and reliability |
| Testing | Expand integration and automated coverage |
| Deployment | Improve installation and distribution |

## Contributing

Contributions, bug reports, technical discussions, and documentation improvements are welcome.

Before submitting changes:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md).
2. Create a focused development branch.
3. Keep changes scoped and testable.
4. Add tests for behavior changes.
5. Never commit secrets, VM images, database files, or host-specific paths.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the release history and documented changes.

## License

NODVEX is licensed under the **GNU Affero General Public License v3.0 or later (AGPL-3.0-or-later)**.

See the [LICENSE](LICENSE) file for the project's license declaration and the [official AGPL-3.0 text](https://www.gnu.org/licenses/agpl-3.0.txt).

## Project Information

| Field | Value |
|---|---|
| Project | NODVEX |
| Category | Collaborative Virtual Workspace Platform |
| Current Version | 0.1.0 |
| Development Status | Active Development |
| Desktop | C++20 / Qt 6 |
| Backend | Python / FastAPI |
| Virtualization | QEMU / KVM |
| License | AGPL-3.0-or-later |
| Creator | Ibrahim Raya |

## Project Links

- [Source Repository](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1)
- [Issues and Bug Reports](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1/issues)
- [GitHub Actions](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1/actions)
- [Changelog](CHANGELOG.md)
- [Contribution Guidelines](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [License](LICENSE)
- [Creator Profile](https://github.com/ebrahimraya7-png)

---

<div align="center">

# NODVEX

### VIRTUAL WORKSPACES. CONNECTED EXPERIENCES.

**Designed to connect people, teams, and virtual infrastructure.**

<br/>

Created by **[Ibrahim Raya](https://github.com/ebrahimraya7-png)**

<br/>

[Explore NODVEX on GitHub](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1)

<sub>© 2026 NODVEX Contributors · AGPL-3.0-or-later</sub>

</div>
