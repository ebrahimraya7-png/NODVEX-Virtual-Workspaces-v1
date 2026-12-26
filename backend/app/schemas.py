from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from .models import TeamRole, VMStatus


class UserCreate(BaseModel):
    email: EmailStr
    display_name: str = Field(min_length=2, max_length=120)
    password: str = Field(min_length=8, max_length=128)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    email: str
    display_name: str
    created_at: datetime


class Login(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class TeamCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    slug: str = Field(min_length=2, max_length=120, pattern=r"^[a-z0-9-]+$")


class TeamOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    slug: str
    created_at: datetime


class TeamMemberOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    role: TeamRole
    user: UserOut


class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    os_image: str = "ubuntu-server"
    cpu_cores: int = Field(default=2, ge=1, le=16)
    memory_mb: int = Field(default=2048, ge=512, le=32768)
    disk_gb: int = Field(default=20, ge=5, le=1000)


class WorkspaceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    team_id: str
    name: str
    os_image: str
    status: VMStatus
    cpu_cores: int
    memory_mb: int
    disk_gb: int
    vnc_port: int | None
    created_at: datetime
    updated_at: datetime
