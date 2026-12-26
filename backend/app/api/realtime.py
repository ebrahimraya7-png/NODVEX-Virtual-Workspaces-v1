from __future__ import annotations

import json
from collections import defaultdict

import jwt
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session

from ..config import get_settings
from ..database import SessionLocal
from ..models import TeamMember, User

router = APIRouter(tags=["realtime"])


class ConnectionManager:
    def __init__(self) -> None:
        self.rooms: dict[str, set[WebSocket]] = defaultdict(set)

    async def connect(self, team_id: str, websocket: WebSocket) -> None:
        await websocket.accept()
        self.rooms[team_id].add(websocket)

    def disconnect(self, team_id: str, websocket: WebSocket) -> None:
        self.rooms[team_id].discard(websocket)

    async def broadcast(self, team_id: str, message: dict) -> None:
        dead: list[WebSocket] = []
        for websocket in self.rooms[team_id]:
            try:
                await websocket.send_json(message)
            except RuntimeError:
                dead.append(websocket)
        for websocket in dead:
            self.disconnect(team_id, websocket)


manager = ConnectionManager()


def _authenticate(token: str, team_id: str) -> User:
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        user_id = payload["sub"]
    except (jwt.PyJWTError, KeyError):
        raise ValueError("Invalid token")
    db: Session = SessionLocal()
    try:
        user = db.get(User, user_id)
        membership = db.query(TeamMember).filter_by(team_id=team_id, user_id=user_id).one_or_none()
        if user is None or membership is None:
            raise ValueError("Not authorized")
        return user
    finally:
        db.close()


@router.websocket("/ws/teams/{team_id}")
async def team_realtime(websocket: WebSocket, team_id: str, token: str) -> None:
    try:
        user = _authenticate(token, team_id)
    except ValueError:
        await websocket.close(code=4401)
        return
    await manager.connect(team_id, websocket)
    await manager.broadcast(team_id, {"type": "presence", "user": user.display_name, "online": True})
    try:
        while True:
            raw = await websocket.receive_text()
            message = json.loads(raw)
            if message.get("type") == "chat":
                await manager.broadcast(team_id, {
                    "type": "chat",
                    "user": user.display_name,
                    "text": str(message.get("text", ""))[:2000],
                })
            elif message.get("type") == "cursor":
                await manager.broadcast(team_id, {
                    "type": "cursor",
                    "user": user.display_name,
                    "x": message.get("x"),
                    "y": message.get("y"),
                })
    except (WebSocketDisconnect, json.JSONDecodeError):
        pass
    finally:
        manager.disconnect(team_id, websocket)
        await manager.broadcast(team_id, {"type": "presence", "user": user.display_name, "online": False})
