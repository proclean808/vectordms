from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class PublishedEvent:
    subject: str
    payload: dict[str, Any]
    mode: str


class EventBusPublisher:
    def __init__(self, nats_url: str | None = None, dry_run: bool | None = None) -> None:
        self.nats_url = nats_url or os.getenv("NATS_URL", "nats://localhost:4222")
        self.dry_run = dry_run if dry_run is not None else os.getenv("NEXUSFLOW_EVENT_DRY_RUN", "1") == "1"
        self.published: list[PublishedEvent] = []

    async def publish(self, subject: str, payload: dict[str, Any]) -> PublishedEvent:
        if self.dry_run:
            event = PublishedEvent(subject=subject, payload=payload, mode="dry_run")
            self.published.append(event)
            return event

        try:
            import nats
        except ImportError as exc:
            raise RuntimeError("nats-py is required for live publishing") from exc

        nc = await nats.connect(self.nats_url)
        await nc.publish(subject, json.dumps(payload, default=str).encode("utf-8"))
        await nc.flush()
        await nc.close()
        event = PublishedEvent(subject=subject, payload=payload, mode="live")
        self.published.append(event)
        return event
