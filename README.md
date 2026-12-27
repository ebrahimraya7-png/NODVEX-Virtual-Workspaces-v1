# NODVEX
### Virtual Workspaces

**One platform. Multiple isolated workspaces. A more flexible way to work.**

NODVEX is an open-source virtual workspace platform designed to provide a unified environment for managing isolated workspaces through a desktop application and a backend service.

The project aims to bring workspace management, virtualization, and a modern desktop experience together in one platform.

> **Project status:** Under active development — `v0.1.0`

---

## Overview

NODVEX is being developed around a simple idea: make virtual workspaces easier to create, manage, and access.

The platform is designed around three main components:

- **Desktop Client:** A native desktop application for interacting with NODVEX.
- **Backend Service:** A Python-based service responsible for application APIs and workspace-related operations.
- **Virtualization Layer:** Infrastructure built around QEMU-based virtualization.

The long-term goal is to provide a consistent workspace experience through a single desktop interface.

## Vision

NODVEX aims to provide:

- Centralized virtual workspace management.
- A modern and intuitive desktop experience.
- Isolated computing environments.
- A modular architecture that can grow over time.
- An extensible foundation for developers and future integrations.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| API Framework | FastAPI |
| Desktop Client | C++20 |
| Desktop UI | Qt 6 |
| Virtualization | QEMU |
| Build System | CMake |
| Version Control | Git |

## Architecture

```text
NODVEX
│
├── backend/
│   └── FastAPI services
│
├── client/
│   └── desktop/
│       └── C++20 / Qt 6
│
├── virtualization/
│   └── Virtualization infrastructure
│
├── deployment/
│   └── Deployment resources
│
├── docs/
│   └── Project documentation
│
├── scripts/
│   └── Development scripts
│
├── tests/
│   └── Automated tests
│
└── website/
    └── Website resources
```

## Development Goals

The project is being developed incrementally, with the following areas as its main goals:

- [ ] Desktop application and interface development.
- [ ] Backend API development.
- [ ] Virtual workspace lifecycle management.
- [ ] Integration with the virtualization layer.
- [ ] Workspace monitoring and status information.
- [ ] User and team management.
- [ ] Documentation and automated testing.
- [ ] Packaging and deployment improvements.

These are development goals, not a claim that every feature is already available.

## Getting Started

NODVEX is currently under development. Installation and deployment instructions will be published as the development environment and release process become stable.

### Requirements

The development stack currently includes:

- Python
- C++20 compatible compiler
- Qt 6
- CMake
- QEMU
- Git

### Repository

Clone the project:

```bash
git clone https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1.git

cd NODVEX-Virtual-Workspaces-v1
```

Refer to the project documentation for development instructions as they become available.

## Project Philosophy

NODVEX is built with a focus on:

**Modularity** — Independent components with clear responsibilities.

**Extensibility** — An architecture designed to support future capabilities.

**Usability** — A desktop experience that makes complex operations easier to understand.

**Open Source** — Development in the open, with room for community contributions.

## Contributing

Contributions, ideas, and constructive feedback are welcome.

Before submitting significant changes, please open an issue to discuss the proposed work.

Contribution guidelines will be expanded as the project matures.

## Project Information

| | |
|---|---|
| Project | NODVEX |
| Release | v0.1.0 |
| License | See the repository license file |
| Development | Active |
| Repository | [NODVEX on GitHub](https://github.com/ebrahimraya7-png/NODVEX-Virtual-Workspaces-v1) |

## License

Please refer to the `LICENSE` file in this repository for the applicable license terms.

---

<p align="center">
  <strong>NODVEX — Virtual Workspaces</strong><br>
  Building a more flexible workspace experience.
</p>
