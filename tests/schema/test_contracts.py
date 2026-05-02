from __future__ import annotations

import json
from pathlib import Path
from uuid import uuid4

from jsonschema import Draft202012Validator


SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schemas"


def load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text())


def test_ingest_event_schema_accepts_minimal_payload() -> None:
    schema = load_schema("ingest-event.schema.json")
    payload = {
        "event_id": str(uuid4()),
        "tenant_id": str(uuid4()),
        "platform_source": "openai_chatgpt",
        "ingest_mode": "realtime",
        "received_at": "2026-05-02T00:00:00Z",
        "payload": {"messages": []},
    }
    Draft202012Validator(schema).validate(payload)


def test_thread_schema_accepts_minimal_payload() -> None:
    schema = load_schema("thread.schema.json")
    payload = {
        "thread_id": str(uuid4()),
        "tenant_id": str(uuid4()),
        "platform_source": "custom_app",
        "classification": "Internal",
        "status": "active",
        "created_at": "2026-05-02T00:00:00Z",
    }
    Draft202012Validator(schema).validate(payload)
