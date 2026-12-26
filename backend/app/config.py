from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "NODVEX"
    environment: str = "development"
    database_url: str = "sqlite:///./nodvex.db"
    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 60
    storage_root: str = "./storage"
    vm_root: str = "./virtualization"
    vm_image: str = "./virtualization/images/ubuntu.qcow2"
    vm_template: str = "./virtualization/images/ubuntu-template.qcow2"
    qemu_binary: str = "qemu-system-x86_64"
    vnc_bind: str = "127.0.0.1"
    vnc_port_min: int = 5900
    vnc_port_max: int = 5999
    cors_origins: str = "http://127.0.0.1:3000,http://localhost:3000"

    model_config = SettingsConfigDict(env_prefix="NODVEX_", env_file=".env")


@lru_cache
def get_settings() -> Settings:
    return Settings()
