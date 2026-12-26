from __future__ import annotations

import os
import shutil
import signal
import subprocess
from pathlib import Path

from ..config import get_settings


class VMManager:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.root = Path(self.settings.vm_root)
        self.disks = self.root / "disks"
        self.pids = self.root / "pids"
        self.disks.mkdir(parents=True, exist_ok=True)
        self.pids.mkdir(parents=True, exist_ok=True)

    def disk_path(self, workspace_id: str) -> Path:
        return self.disks / f"{workspace_id}.qcow2"

    def pid_path(self, workspace_id: str) -> Path:
        return self.pids / f"{workspace_id}.pid"

    def provision(self, workspace_id: str, disk_gb: int) -> Path:
        disk = self.disk_path(workspace_id)
        if disk.exists():
            return disk
        template = Path(self.settings.vm_template)
        if template.exists():
            shutil.copy2(template, disk)
        else:
            subprocess.run(
                ["qemu-img", "create", "-f", "qcow2", str(disk), f"{disk_gb}G"],
                check=True,
            )
        return disk

    def start(self, workspace_id: str, cpu_cores: int, memory_mb: int, vnc_port: int,
              disk_gb: int = 20) -> int:
        disk = self.provision(workspace_id, disk_gb)
        pid_file = self.pid_path(workspace_id)
        display = vnc_port - self.settings.vnc_port_min
        command = [
            self.settings.qemu_binary,
            "-name", f"nodvex-{workspace_id}",
            "-machine", "accel=kvm:tcg",
            "-cpu", "max",
            "-smp", str(cpu_cores),
            "-m", str(memory_mb),
            "-drive", f"file={disk},if=virtio,format=qcow2",
            "-netdev", "user,id=net0",
            "-device", "virtio-net-pci,netdev=net0",
            "-vnc", f"{self.settings.vnc_bind}:{display}",
            "-daemonize",
            "-pidfile", str(pid_file),
            "-monitor", "none",
            "-serial", "none",
        ]
        subprocess.run(command, check=True)
        pid = int(pid_file.read_text().strip())
        return pid

    def stop(self, workspace_id: str) -> None:
        pid_file = self.pid_path(workspace_id)
        if not pid_file.exists():
            return
        pid = int(pid_file.read_text().strip())
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        pid_file.unlink(missing_ok=True)

    def status(self, workspace_id: str) -> str:
        pid_file = self.pid_path(workspace_id)
        if not pid_file.exists():
            return "stopped"
        try:
            os.kill(int(pid_file.read_text().strip()), 0)
        except (ProcessLookupError, ValueError):
            pid_file.unlink(missing_ok=True)
            return "stopped"
        return "running"

    def delete(self, workspace_id: str) -> None:
        self.stop(workspace_id)
        self.disk_path(workspace_id).unlink(missing_ok=True)
