import subprocess

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Team, TeamMember, TeamRole, User, VMStatus, Workspace
from ..schemas import WorkspaceCreate, WorkspaceOut
from ..security import current_user
from ..services.qemu import VMManager

router = APIRouter(prefix="/teams/{team_id}/workspaces", tags=["workspaces"])


def _member(db: Session, team_id: str, user_id: str) -> TeamMember:
    member = db.query(TeamMember).filter_by(team_id=team_id, user_id=user_id).one_or_none()
    if member is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not a team member")
    return member


@router.get("", response_model=list[WorkspaceOut])
def list_workspaces(team_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)) -> list[WorkspaceOut]:
    _member(db, team_id, user.id)
    return db.query(Workspace).filter(Workspace.team_id == team_id).order_by(Workspace.created_at).all()


@router.post("", response_model=WorkspaceOut, status_code=status.HTTP_201_CREATED)
def create_workspace(team_id: str, payload: WorkspaceCreate, db: Session = Depends(get_db),
                     user: User = Depends(current_user)) -> WorkspaceOut:
    member = _member(db, team_id, user.id)
    if member.role not in {TeamRole.OWNER, TeamRole.ADMIN, TeamRole.MEMBER}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot create workspace")
    if db.query(Team).filter(Team.id == team_id).one_or_none() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")
    workspace = Workspace(team_id=team_id, **payload.model_dump())
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    try:
        VMManager().provision(workspace.id, workspace.disk_gb)
    except (OSError, subprocess.CalledProcessError) as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc))
    return workspace


@router.post("/{workspace_id}/start", response_model=WorkspaceOut)
def start_workspace(team_id: str, workspace_id: str, db: Session = Depends(get_db),
                    user: User = Depends(current_user)) -> WorkspaceOut:
    _member(db, team_id, user.id)
    workspace = db.query(Workspace).filter_by(id=workspace_id, team_id=team_id).one_or_none()
    if workspace is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
    if workspace.vnc_port is None:
        workspace.vnc_port = 5900 + int(workspace.id.replace("-", "")[:8], 16) % 100
    try:
        pid = VMManager().start(
            workspace.id,
            workspace.cpu_cores,
            workspace.memory_mb,
            workspace.vnc_port,
            workspace.disk_gb,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        workspace.status = VMStatus.ERROR
        db.commit()
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc))
    workspace.pid = pid
    workspace.status = VMStatus.RUNNING
    db.commit()
    db.refresh(workspace)
    return workspace


@router.post("/{workspace_id}/stop", response_model=WorkspaceOut)
def stop_workspace(team_id: str, workspace_id: str, db: Session = Depends(get_db),
                   user: User = Depends(current_user)) -> WorkspaceOut:
    _member(db, team_id, user.id)
    workspace = db.query(Workspace).filter_by(id=workspace_id, team_id=team_id).one_or_none()
    if workspace is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
    VMManager().stop(workspace.id)
    workspace.status = VMStatus.STOPPED
    workspace.pid = None
    db.commit()
    db.refresh(workspace)
    return workspace


@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workspace(team_id: str, workspace_id: str, db: Session = Depends(get_db),
                     user: User = Depends(current_user)) -> None:
    member = _member(db, team_id, user.id)
    if member.role not in {TeamRole.OWNER, TeamRole.ADMIN}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient team role")
    workspace = db.query(Workspace).filter_by(id=workspace_id, team_id=team_id).one_or_none()
    if workspace is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
    VMManager().delete(workspace.id)
    db.delete(workspace)
    db.commit()
