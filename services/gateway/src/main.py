from __future__ import annotations

import os
from uuid import UUID

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from libs.core_models.python import IngestEvent, IngestMode


NATS_SUBJECT_INGEST_RECEIVED = "nexusflow.ingest.received"

app = FastAPI(
    title="NexusFlow Gateway",
    version="0.1.0",
    description="Public ingestion edge for cross-channel AI thread export events.",
)


class IngestRequest(BaseModel):
    tenant_id: UUID
    platform_source: str
    ingest_mode: IngestMode = IngestMode.realtime
    ingestion_source_id: str | None = None
    provider_metadata: dict = Field(default_factory=dict)
    payload: dict


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "nexusflow-gateway",
        "env": os.getenv("NEXUSFLOW_ENV", "local"),
    }


@app.post("/v1/ingest", response_model=IngestEvent)
def ingest(request: IngestRequest) -> IngestEvent:
    if not request.payload:
        raise HTTPException(status_code=400, detail="payload is required")

    event = IngestEvent(**request.model_dump())

    # TODO: publish to NATS JetStream subject:
    # nexusflow.ingest.received
    # This stub intentionally returns the canonical event so contract tests can stabilize first.
    return event
