#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
NODVEX_DATABASE_URL="${NODVEX_DATABASE_URL:-sqlite:///./nodvex.db}" \
  .venv/bin/uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
