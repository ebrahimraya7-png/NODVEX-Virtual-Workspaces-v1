import os
import shutil

os.environ["NODVEX_DATABASE_URL"] = "sqlite:///./test_nodvex.db"
os.environ["NODVEX_JWT_SECRET"] = "test-secret"
os.environ["NODVEX_STORAGE_ROOT"] = "./test_storage"

from fastapi.testclient import TestClient

from backend.app.database import Base, engine
from backend.app.main import app
from backend.app.services.qemu import VMManager


def setup_module() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def teardown_module() -> None:
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    os.unlink("test_nodvex.db")
    if os.path.isdir("test_storage"):
        shutil.rmtree("test_storage")


client = TestClient(app)


def test_registration_login_team_and_workspace(monkeypatch) -> None:
    monkeypatch.setattr(VMManager, "provision", lambda *_args, **_kwargs: "test-disk")
    response = client.post("/auth/register", json={
        "email": "owner@example.com",
        "display_name": "Owner",
        "password": "strong-password",
    })
    assert response.status_code == 201

    login = client.post("/auth/login", json={
        "email": "owner@example.com",
        "password": "strong-password",
    })
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    team = client.post("/teams", json={"name": "Pixel Studio", "slug": "pixel-studio"}, headers=headers)
    assert team.status_code == 201
    team_id = team.json()["id"]

    workspace = client.post(
        f"/teams/{team_id}/workspaces",
        json={"name": "Ubuntu", "os_image": "ubuntu-server", "cpu_cores": 2,
              "memory_mb": 2048, "disk_gb": 20},
        headers=headers,
    )
    assert workspace.status_code == 201
    assert workspace.json()["status"] == "stopped"

    upload = client.post(
        f"/teams/{team_id}/storage/projects/game.txt",
        files={"file": ("game.txt", b"hello nodvex")},
        headers=headers,
    )
    assert upload.status_code == 200
    download = client.get(
        f"/teams/{team_id}/storage/projects/game.txt",
        headers=headers,
    )
    assert download.status_code == 200
    assert download.content == b"hello nodvex"
