from __future__ import annotations

import json
import os
from typing import Any

import nats


class NatsPublisher:
    def __init__(self, url: str | None = None) -> None:
        self.url = url or os.getenv("NATS_URL", "nats://localhost:4222")
        self._client = None

    async def connect(self) -> None:
        if self._client is None:
            self._client = await nats.connect(self.url)

    async def close(self) -> None:
        if self._client is not None:
            await self._client.close()
            self._client = None

    async def publish_json(self, subject: str, payload: dict[str, Any]) -> None:
        await self.connect()
        assert self._client is not None
        data = json.dumps(payload, default=str).encode("utf-8")
        await self._client.publish(subject, data)
        await self._client.flush()
