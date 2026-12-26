from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import TeamMember, TeamRole, User
from ..security import current_user


def require_team_role(
    team_id: str,
    roles: set[TeamRole],
    db: Session = Depends(get_db),
    user: User = Depends(current_user),
) -> TeamMember:
    membership = (
        db.query(TeamMember)
        .filter(TeamMember.team_id == team_id, TeamMember.user_id == user.id)
        .one_or_none()
    )
    if membership is None or membership.role not in roles:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient team role")
    return membership
