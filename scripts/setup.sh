#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -e ".[dev]"
mkdir -p virtualization/images virtualization/disks virtualization/pids storage
echo "NODVEX development environment is ready."
