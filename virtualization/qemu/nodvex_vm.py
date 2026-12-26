#!/usr/bin/env python3
from __future__ import annotations

import argparse

from backend.app.services.qemu import VMManager


def main() -> None:
    parser = argparse.ArgumentParser(description="NODVEX QEMU workspace manager")
    parser.add_argument("action", choices=["create", "start", "stop", "status", "delete"])
    parser.add_argument("workspace_id")
    parser.add_argument("--cpu", type=int, default=2)
    parser.add_argument("--memory", type=int, default=2048)
    parser.add_argument("--disk", type=int, default=20)
    parser.add_argument("--vnc-port", type=int, default=5900)
    args = parser.parse_args()

    manager = VMManager()
    if args.action == "create":
        print(manager.provision(args.workspace_id, args.disk))
    elif args.action == "start":
        print(manager.start(args.workspace_id, args.cpu, args.memory, args.vnc_port, args.disk))
    elif args.action == "stop":
        manager.stop(args.workspace_id)
    elif args.action == "status":
        print(manager.status(args.workspace_id))
    elif args.action == "delete":
        manager.delete(args.workspace_id)


if __name__ == "__main__":
    main()
