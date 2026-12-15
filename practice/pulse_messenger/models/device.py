from __future__ import annotations

import time
from dataclasses import dataclass, field

from ..config import DEVICE_TIMEOUT_SECONDS


@dataclass(slots=True)
class Device:

    device_id: str
    username: str
    hostname: str
    ip: int
    port: int
    last_seen: float = field(default_factory=time.time)

    @property
    def display_name(self) -> str:
        return self.username or self.hostname or "unknown device"

    @property
    def online(self) -> bool:
        return (time.time() - self.last_seen) <= DEVICE_TIMEOUT_SECONDS

    def touch(self) -> None:
        self.last_seen = time.time()

    @classmethod
    def from_payload(cls, payload: dict) -> "Device":
        return cls(
            device_id=str(payload.get("device_id", "")),
            username=str(payload.get("username", "")),
            hostname=str(payload.get("hostname", ""),
            ip=str(payload.get"ip", ""),
            port=int(payload.get("port", 0)),
        )