 <div align="center">

# N O D V E X

### COLLABORATIVE VIRTUAL WORKSPACES

**A unified platform for virtual workspaces, team collaboration, and isolated computing environments.**

Built to bring workspace management and virtualization into one connected experience.

<br/>

[![Version](https://img.shields.io/badge/version-0.1.0-8B5CF6?style=for-the-badge)](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1/releases)
[![License](https://img.shields.io/badge/license-AGPL--3.0-22D3EE?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/status-in%20development-64748B?style=for-the-badge)](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1)

<br/>

[**Explore the Project**](#-overview) · [**Architecture**](#-architecture) · [**Technology**](#-technology-stack) · [**Installation**](#-getting-started) · [**Contributing**](#-contributing)

<br/>

**Created by [Ibrahim Raya](https://github.com/ebrahimraya7-png)**

</div>

---

## 01 — Overview

**NODVEX** is an open-source collaborative virtual workspace platform designed to connect desktop workspace management, backend services, and virtualization infrastructure.

The project aims to make it possible for teams to organize workspaces, manage virtual environments, and interact through a unified desktop experience.

Rather than treating virtualization as an isolated technical operation, NODVEX approaches it as part of a broader workspace platform.

### The Core Idea

- **One Platform:** A unified interface for managing workspaces and teams.
- **Virtualization:** QEMU/KVM-based virtual machine infrastructure.
- **Collaboration:** Shared workspace concepts and real-time communication events.
- **Native Experience:** A desktop client developed with C++20 and Qt 6.
- **Extensible Architecture:** Separate components designed to evolve independently.

## 02 — Project Highlights

| Component | Description |
|---|---|
| Desktop Client | Native desktop application built with C++20 and Qt 6 |
| Backend API | Python-based service powered by FastAPI |
| Authentication | User registration and authentication workflows |
| Teams | Team and membership management |
| Workspaces | Workspace creation and management operations |
| Virtualization | QEMU-based virtual machine lifecycle management |
| Real-time Layer | WebSocket events for presence, chat, and cursor activity |
| Storage | Database-backed application data and team storage |

> NODVEX is an actively developed project. Its current implementation and release maturity should not be confused with the full long-term vision.

## 03 — Technology Stack

NODVEX combines native application development, backend engineering, databases, and virtualization.

### Desktop Engineering

[![C++](https://img.shields.io/badge/C++-20-00599C?style=flat-square&logo=cplusplus&logoColor=white)](https://isocpp.org/)
[![Qt](https://img.shields.io/badge/Qt-6-41CD52?style=flat-square&logo=qt&logoColor=white)](https://www.qt.io/)
[![CMake](https://img.shields.io/badge/CMake-Build_System-064F8C?style=flat-square&logo=cmake&logoColor=white)](https://cmake.org/)

### Backend Engineering

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=flat-square)](https://www.sqlalchemy.org/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-4051B5?style=flat-square)](https://www.uvicorn.org/)

### Data & Infrastructure

[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![QEMU](https://img.shields.io/badge/QEMU-Virtualization-FF6600?style=flat-square)](https://www.qemu.org/)
[![KVM](https://img.shields.io/badge/KVM-Hypervisor-6C3483?style=flat-square)](https://www.linux-kvm.org/)
[![Docker](https://img.shields.io/badge/Docker-Deployment-2496ED?style=flat-square&logo=docker&logoColor=white)](https://www.docker.com/)

## 04 — Architecture

NODVEX is organized into independent layers that communicate through defined interfaces.

```mermaid
flowchart TB
    USER["User / Team Member"]

    subgraph CLIENT["Desktop Application"]
        UI["Qt 6 Interface"]
        CORE["C++20 Application Core"]
        API_CLIENT["API & WebSocket Client"]
        UI --> CORE
        CORE --> API_CLIENT
    end

    subgraph BACKEND["Backend Services"]
        API["FastAPI REST API"]
        AUTH["Authentication & Teams"]
        WORKSPACE["Workspace Management"]
        REALTIME["WebSocket Services"]
        API --> AUTH
        API --> WORKSPACE
        API --> REALTIME
    end

    subgraph DATA["Data Layer"]
        DB[("SQLite / PostgreSQL")]
        STORAGE["Team Storage"]
    end

    subgraph VIRTUALIZATION["Virtualization Layer"]
        MANAGER["QEMU Manager"]
        VM["Virtual Machines"]
        MANAGER --> VM
    end

    USER --> UI
    API_CLIENT <--> API
    WORKSPACE --> MANAGER
    AUTH --> DB
    WORKSPACE --> DB
    REALTIME --> DB
    WORKSPACE --> STORAGE
```

### Architectural Principles

- Separation of desktop, backend, and virtualization responsibilities.
- API-based communication between application components.
- Database abstraction for development and deployment environments.
- Independent services with room for future expansion.
- Clear boundaries between workspace operations and infrastructure management.

## 05 — Repository Structure

```text
NODVEX/
│
├── backend/
│   └── FastAPI application and services
│
├── client/
│   └── desktop/
│       └── C++20 / Qt 6 application
│
├── virtualization/
│   └── QEMU virtualization infrastructure
│
├── deployment/
│   └── Deployment configuration
│
├── docs/
│   └── Architecture and technical documentation
│
├── scripts/
│   └── Development and setup automation
│
├── tests/
│   └── Automated tests
│
├── website/
│   └── Project website resources
│
├── .env.example
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

## 06 — Getting Started

NODVEX is under active development. The following information describes the current development foundation, not a promise of production-ready deployment.

### Prerequisites

| Requirement | Version / Technology |
|---|---|
| Operating System | Linux development environment |
| Python | 3.11 or later |
| C++ | C++20 |
| Qt | Qt 6 |
| CMake | 3.16 or later |
| Virtualization | QEMU / KVM |
| Database | SQLite or PostgreSQL |
| Git | Recent version |

### Clone the Repository

```bash
git clone https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1.git

cd NODVEX-Virtual-Workspaces-v1
```

### Prepare the Development Environment

```bash
./scripts/setup.sh
```

### Run the Tests

```bash
.venv/bin/pytest
```

### Build the Desktop Client

The desktop client uses CMake and Qt 6. Follow the project build configuration and documentation for the current build procedure.

## 07 — Development Roadmap

The following roadmap represents the project's development direction.

| Area | Direction |
|---|---|
| Desktop Experience | Modernize and refine the native interface |
| Backend | Expand API functionality and reliability |
| Virtualization | Improve VM lifecycle and resource management |
| Collaboration | Expand real-time team capabilities |
| Storage | Improve workspace and team storage workflows |
| Security | Strengthen authentication and isolation |
| Testing | Expand automated and integration coverage |
| Distribution | Improve packaging and deployment |

### Development Status

- [x] Initial project architecture
- [x] Backend foundation
- [x] Native desktop client foundation
- [x] Initial workspace and team functionality
- [x] QEMU management foundation
- [ ] Complete desktop user experience
- [ ] Expanded automated integration coverage
- [ ] Production deployment maturity

## 08 — Security

Security is an important part of the NODVEX architecture.

If you discover a security vulnerability, please follow the instructions in [SECURITY.md](SECURITY.md).

Please do not publish sensitive vulnerability details in public issues.

## 09 — Contributing

NODVEX is an open-source project, and constructive contributions are welcome.

You can contribute through:

- Bug reports and technical feedback.
- Feature proposals.
- Code improvements.
- Documentation.
- Testing and architecture discussions.

Before submitting changes, please read the [Contribution Guidelines](CONTRIBUTING.md).

## 10 — License

NODVEX is licensed under the **GNU Affero General Public License v3.0 or later (AGPL-3.0-or-later)**.

See the [LICENSE](LICENSE) file for details.

## 11 — Project Links

| Resource | Link |
|---|---|
| Source Code | [GitHub Repository](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1) |
| Releases | [GitHub Releases](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1/releases) |
| Issues | [Report an Issue](../../issues) |
| Contributions | [Contributing Guidelines](CONTRIBUTING.md) |
| Security | [Security Policy](SECURITY.md) |
| License | [AGPL-3.0-or-later](LICENSE) |
| Creator | [Ibrahim Raya](https://github.com/ebrahimraya7-png) |

---

<div align="center">

## NODVEX

### Collaborative Virtual Workspaces for Teams

**Designed to connect people, workspaces, and virtual infrastructure.**

<br/>

Created with dedication by **[Ibrahim Raya](https://github.com/ebrahimraya7-png)**

<br/>

[GitHub Repository](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1)

<sub>© 2026 NODVEX Contributors. Licensed under AGPL-3.0-or-later.</sub>

</div>
