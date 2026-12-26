from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Team, TeamMember, TeamRole, User
from ..schemas import TeamCreate, TeamMemberOut, TeamOut
from ..security import current_user

router = APIRouter(prefix="/teams", tags=["teams"])


@router.post("", response_model=TeamOut, status_code=status.HTTP_201_CREATED)
def create_team(payload: TeamCreate, db: Session = Depends(get_db), user: User = Depends(current_user)) -> TeamOut:
    if db.query(Team).filter(Team.slug == payload.slug).one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Team slug already exists")
    team = Team(name=payload.name, slug=payload.slug)
    db.add(team)
    db.flush()
    db.add(TeamMember(team_id=team.id, user_id=user.id, role=TeamRole.OWNER))
    db.commit()
    db.refresh(team)
    return team


@router.get("", response_model=list[TeamOut])
def list_teams(db: Session = Depends(get_db), user: User = Depends(current_user)) -> list[TeamOut]:
    return (
        db.query(Team)
        .join(TeamMember)
        .filter(TeamMember.user_id == user.id)
        .order_by(Team.created_at)
        .all()
    )


@router.get("/{team_id}/members", response_model=list[TeamMemberOut])
def list_members(team_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)) -> list[TeamMemberOut]:
    membership = db.query(TeamMember).filter_by(team_id=team_id, user_id=user.id).one_or_none()
    if membership is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not a team member")
    return db.query(TeamMember).filter(TeamMember.team_id == team_id).all()


@router.post("/{team_id}/members", response_model=TeamMemberOut, status_code=status.HTTP_201_CREATED)
def invite_member(team_id: str, email: str, role: TeamRole = TeamRole.MEMBER,
                  db: Session = Depends(get_db), user: User = Depends(current_user)) -> TeamMemberOut:
    membership = db.query(TeamMember).filter_by(team_id=team_id, user_id=user.id).one_or_none()
    if membership is None or membership.role not in {TeamRole.OWNER, TeamRole.ADMIN}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient team role")
    invited = db.query(User).filter(User.email == email.lower()).one_or_none()
    if invited is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    existing = db.query(TeamMember).filter_by(team_id=team_id, user_id=invited.id).one_or_none()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Already a member")
    member = TeamMember(team_id=team_id, user_id=invited.id, role=role)
    db.add(member)
    db.commit()
    db.refresh(member)
    return member
