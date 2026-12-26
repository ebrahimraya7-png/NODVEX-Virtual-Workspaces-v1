# Contributing to NODVEX

1. Create a focused branch and keep changes scoped.
2. Run `./scripts/setup.sh`.
3. Run `.venv/bin/pytest`.
4. Build the Qt client with CMake.
5. Add tests for behavior changes.
6. Never commit secrets, VM images, database files, or host-specific paths.

The project favors explicit errors, type-safe interfaces, and narrow changes.
Security-sensitive changes require a threat-model note in the pull request.
