from __future__ import annotations

import os
import json
import subprocess
import tempfile
import uuid
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import urlencode

import pytest


BASE_URL = os.getenv("NODVEX_INTEGRATION_URL", "").rstrip("/")
pytestmark = pytest.mark.skipif(
    not BASE_URL,
    reason="Set NODVEX_INTEGRATION_URL to run live integration tests",
)


class CurlResponse:
    def __init__(self, status_code: int, body: bytes) -> None:
        self.status_code = status_code
        self.content = body
        self.text = body.decode("utf-8", errors="replace")

    def json(self) -> object:
        return json.loads(self.text)


class CurlClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    def request(
        self,
        method: str,
        path: str,
        *,
        headers: dict[str, str] | None = None,
        json_body: object = None,
        files: dict[str, tuple[str, bytes]] | None = None,
        params: dict[str, str] | None = None,
    ) -> CurlResponse:
        url = self.base_url + path
        if params:
            url += "?" + urlencode(params)
        command = [
            "curl",
            "--path-as-is",
            "--silent",
            "--show-error",
            "--output",
            "-",
            "--write-out",
            "\n%{http_code}",
            "--request",
            method,
            "--max-time",
            "15",
        ]
        for name, value in (headers or {}).items():
            command.extend(["--header", f"{name}: {value}"])

        input_data = None
        temporary_file: Path | None = None
        if json_body is not None:
            command.extend(["--header", "Content-Type: application/json"])
            input_data = json.dumps(json_body).encode()
            command.extend(["--data-binary", "@-"])
        elif files:
            with tempfile.NamedTemporaryFile(delete=False) as upload:
                temporary_file = Path(upload.name)
                upload.write(next(iter(files.values()))[1])
            filename = next(iter(files.values()))[0]
            command.extend(["--form", f"file=@{temporary_file};filename={filename}"])

        command.append(url)
        try:
            result = subprocess.run(
                command,
                input=input_data,
                capture_output=True,
                check=False,
            )
        finally:
            if temporary_file:
                temporary_file.unlink(missing_ok=True)
        if result.returncode != 0:
            raise AssertionError(result.stderr.decode("utf-8", errors="replace"))
        output = result.stdout
        body, status = output.rsplit(b"\n", 1)
        return CurlResponse(int(status), body)

    def post(
        self,
        path: str,
        *,
        headers: dict[str, str] | None = None,
        json: object = None,
        files: dict[str, tuple[str, bytes]] | None = None,
        params: dict[str, str] | None = None,
    ) -> CurlResponse:
        return self.request(
            "POST",
            path,
            headers=headers,
            json_body=json,
            files=files,
            params=params,
        )

    def get(
        self,
        path: str,
        *,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
    ) -> CurlResponse:
        return self.request("GET", path, headers=headers, params=params)

    def delete(
        self,
        path: str,
        *,
        headers: dict[str, str] | None = None,
    ) -> CurlResponse:
        return self.request("DELETE", path, headers=headers)


@pytest.fixture(scope="module")
def live_account() -> Iterator[tuple[CurlClient, dict[str, str], str]]:
    suffix = uuid.uuid4().hex[:10]
    email = f"integration-{suffix}@example.com"
    password = "strong-integration-password"
    client = CurlClient(BASE_URL)
    register = client.post(
        "/auth/register",
        json={
            "email": email,
            "display_name": "Integration User",
            "password": password,
        },
    )
    assert register.status_code == 201, register.text
    login = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )
    assert login.status_code == 200, login.text
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    team = client.post(
        "/teams",
        json={"name": f"Integration {suffix}", "slug": f"integration-{suffix}"},
        headers=headers,
    )
    assert team.status_code == 201, team.text
    yield client, headers, team.json()["id"]


def test_live_authentication(live_account: tuple[CurlClient, dict[str, str], str]) -> None:
    client, headers, _ = live_account
    response = client.get("/auth/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"].startswith("integration-")

    invalid = client.get("/teams", headers={"Authorization": "Bearer invalid"})
    assert invalid.status_code == 401


def test_live_team_roles(live_account: tuple[CurlClient, dict[str, str], str]) -> None:
    client, headers, team_id = live_account
    members = client.get(f"/teams/{team_id}/members", headers=headers)
    assert members.status_code == 200
    assert members.json()[0]["role"] == "owner"

    suffix = uuid.uuid4().hex[:10]
    viewer_email = f"viewer-{suffix}@example.com"
    register = client.post("/auth/register", json={
        "email": viewer_email,
        "display_name": "Viewer",
        "password": "strong-integration-password",
    })
    assert register.status_code == 201, register.text
    invite = client.post(
        f"/teams/{team_id}/members",
        params={"email": viewer_email, "role": "viewer"},
        headers=headers,
    )
    assert invite.status_code == 201, invite.text

    login = client.post("/auth/login", json={
        "email": viewer_email,
        "password": "strong-integration-password",
    })
    viewer_headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
    forbidden = client.post(
        f"/teams/{team_id}/workspaces",
        json={"name": "Forbidden", "cpu_cores": 1, "memory_mb": 512, "disk_gb": 5},
        headers=viewer_headers,
    )
    assert forbidden.status_code == 403


def test_live_storage(live_account: tuple[CurlClient, dict[str, str], str]) -> None:
    client, headers, team_id = live_account
    path = f"/teams/{team_id}/storage/projects/integration.txt"
    upload = client.post(path, files={"file": ("integration.txt", b"nodvex integration")}, headers=headers)
    assert upload.status_code == 200, upload.text
    download = client.get(path, headers=headers)
    assert download.status_code == 200
    assert download.content == b"nodvex integration"

    traversal = client.get(
        f"/teams/{team_id}/storage/%2e%2e/%2e%2e/etc/passwd",
        headers=headers,
    )
    assert traversal.status_code == 400


def test_live_realtime(live_account: tuple[CurlClient, dict[str, str], str]) -> None:
    client, headers, team_id = live_account
    token = headers["Authorization"].removeprefix("Bearer ")
    ws_url = BASE_URL.replace("http://", "ws://", 1).replace("https://", "wss://", 1)
    node_script = """
const WebSocket = require('ws');
const ws = new WebSocket(process.env.NODVEX_WS_URL);
let chatReceived = false;
const timeout = setTimeout(() => process.exit(1), 5000);
ws.on('open', () => ws.send(JSON.stringify({type:'chat', text:'integration-chat'})));
ws.on('message', data => {
  const message = JSON.parse(data.toString());
  if (message.type === 'presence') return;
  if (message.type === 'chat' && message.text === 'integration-chat') {
    chatReceived = true;
    clearTimeout(timeout);
    ws.close();
  }
});
ws.on('close', () => process.exit(chatReceived ? 0 : 1));
ws.on('error', () => process.exit(1));
"""
    environment = os.environ | {
        "NODVEX_WS_URL": f"{ws_url}/ws/teams/{team_id}?token={token}",
    }
    subprocess.run(["node", "-e", node_script], env=environment, check=True, timeout=10)


@pytest.mark.skipif(
    os.getenv("NODVEX_RUN_QEMU") != "1",
    reason="Set NODVEX_RUN_QEMU=1 to run the live KVM test",
)
def test_live_qemu_workspace(live_account: tuple[CurlClient, dict[str, str], str]) -> None:
    client, headers, team_id = live_account
    workspace = client.post(
        f"/teams/{team_id}/workspaces",
        json={"name": "QEMU Integration", "cpu_cores": 1, "memory_mb": 512, "disk_gb": 5},
        headers=headers,
    )
    assert workspace.status_code == 201, workspace.text
    workspace_id = workspace.json()["id"]
    try:
        started = client.post(
            f"/teams/{team_id}/workspaces/{workspace_id}/start",
            headers=headers,
        )
        assert started.status_code == 200, started.text
        port = started.json()["vnc_port"]
        subprocess.run(
            ["curl", "--silent", "--max-time", "5", f"telnet://127.0.0.1:{port}"],
            check=True,
            capture_output=True,
        )
    finally:
        client.post(
            f"/teams/{team_id}/workspaces/{workspace_id}/stop",
            headers=headers,
        )
        client.delete(
            f"/teams/{team_id}/workspaces/{workspace_id}",
            headers=headers,
        )
