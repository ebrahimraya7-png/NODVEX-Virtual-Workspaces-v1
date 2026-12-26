#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
IMAGE_URL="${1:-https://cloud-images.ubuntu.com/releases/24.04/release/ubuntu-24.04-server-cloudimg-amd64.img}"
DEST="virtualization/images/ubuntu-template.qcow2"
mkdir -p virtualization/images

if [[ ! -f "$DEST" ]]; then
  curl --fail --location --retry 3 "$IMAGE_URL" -o virtualization/images/ubuntu-base.img
  qemu-img convert -f qcow2 -O qcow2 virtualization/images/ubuntu-base.img "$DEST"
  rm virtualization/images/ubuntu-base.img
fi

echo "Ubuntu template: $DEST"
