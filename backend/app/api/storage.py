from datetime import datetime
from pathlib import Path
from shutil import copy2

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from ..config import get_settings
from ..database import get_db
from ..models import TeamMember, User
from ..security import current_user

router = APIRouter(prefix="/teams/{team_id}/storage", tags=["storage"])


def _safe_team_dir(team_id: str) -> Path:
    root = Path(get_settings().storage_root).resolve()
    target = (root / team_id).resolve()
    if target.parent != root:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid team")
    target.mkdir(parents=True, exist_ok=True)
    return target


def _member(db: Session, team_id: str, user_id: str) -> None:
    if db.query(TeamMember).filter_by(team_id=team_id, user_id=user_id).one_or_none() is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not a team member")


@router.post("/{path:path}")
async def upload(team_id: str, path: str, file: UploadFile, db: Session = Depends(get_db),
                 user: User = Depends(current_user)) -> dict[str, str]:
    _member(db, team_id, user.id)
    root = _safe_team_dir(team_id)
    target = (root / path).resolve()
    if target.parent != root and root not in target.parents:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid path")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        version_dir = root / ".versions" / path
        version_dir.parent.mkdir(parents=True, exist_ok=True)
        version = version_dir.with_name(f"{version_dir.name}.{datetime.utcnow().strftime('%Y%m%dT%H%M%S%f')}")
        copy2(target, version)
    with target.open("wb") as output:
        while chunk := await file.read(1024 * 1024):
            output.write(chunk)
    return {"path": path, "size": str(target.stat().st_size)}


@router.get("/{path:path}")
def download(team_id: str, path: str, db: Session = Depends(get_db),
             user: User = Depends(current_user)) -> FileResponse:
    _member(db, team_id, user.id)
    root = _safe_team_dir(team_id)
    target = (root / path).resolve()
    if target.parent != root and root not in target.parents:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid path")
    if not target.is_file():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="File not found")
    return FileResponse(target)
