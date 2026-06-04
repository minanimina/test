"""Tiny demo app with obvious auth, config, and database boundaries."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    database_url: str
    admin_token: str


def load_config() -> Config:
    """Read runtime configuration from environment variables."""
    return Config(
        database_url=os.getenv("DATABASE_URL", "sqlite:///:memory:"),
        admin_token=os.getenv("ADMIN_TOKEN", "demo-token"),
    )


class Database:
    def __init__(self, url: str) -> None:
        self.url = url
        self.connected = False

    def connect(self) -> None:
        """Initialize the database connection."""
        self.connected = True


def authenticate(token: str, config: Config) -> bool:
    """Return True only when the request token matches the configured admin token."""
    return bool(token) and token == config.admin_token


def handle_login(token: str) -> str:
    """Small login flow used by tests and demo queries."""
    config = load_config()
    db = Database(config.database_url)
    db.connect()
    return "ok" if authenticate(token, config) and db.connected else "denied"


if __name__ == "__main__":
    print(handle_login(os.getenv("ADMIN_TOKEN", "demo-token")))
