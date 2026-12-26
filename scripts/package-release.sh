#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
VERSION="0.1.0"
DIST_DIR="dist"
STAGING="$(mktemp -d)"
trap 'rm -rf "$STAGING"' EXIT

mkdir -p "$DIST_DIR" "$STAGING/nodvex"
cmake -S client/desktop -B build/desktop
cmake --build build/desktop --parallel

cp -R backend client deployment docs scripts tests website \
  .env.example CHANGELOG.md CONTRIBUTING.md LICENSE README.md SECURITY.md pyproject.toml \
  "$STAGING/nodvex/"
mkdir -p "$STAGING/nodvex/virtualization/images"
cp -R virtualization/qemu "$STAGING/nodvex/virtualization/"
cp virtualization/images/.gitkeep "$STAGING/nodvex/virtualization/images/"
cp build/desktop/nodvex-desktop "$STAGING/nodvex/"

tar -C "$STAGING" \
  --exclude='*/__pycache__/*' \
  --exclude='*/__pycache__' \
  --exclude='*.pyc' \
  -czf "$DIST_DIR/nodvex-$VERSION-linux.tar.gz" nodvex
sha256sum "$DIST_DIR/nodvex-$VERSION-linux.tar.gz" \
  > "$DIST_DIR/nodvex-$VERSION-linux.tar.gz.sha256"

echo "Release artifacts:"
echo "  $DIST_DIR/nodvex-$VERSION-linux.tar.gz"
echo "  $DIST_DIR/nodvex-$VERSION-linux.tar.gz.sha256"
