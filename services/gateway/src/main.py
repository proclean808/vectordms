from __future__ import annotations

import os
from uuid import UUID

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from libs.clients import EventBusPublisher
from libs.core_models.python import IngestEvent, IngestMode
from libs.events import NEXUSFLOW_INGEST_RECEIVED

app = FastAPI(
    title="NexusFlow Gateway",
    version="0.2.0",
    description="Public ingestion edge for cross-channel AI thread export events.",
)

publisher = EventBusPublisher()


class IngestRequest(BaseModel):
    tenant_id: UUID
    platform_source: str
    ingest_mode: IngestMode = IngestMode.realtime
    ingestion_source_id: str | None = None
    provider_metadata: dict = Field(default_factory=dict)
    payload: dict


class IngestResponse(BaseModel):
    event: IngestEvent
    published_subject: str
    publish_mode: str


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "nexusflow-gateway",
        "env": os.getenv("NEXUSFLOW_ENV", "local"),
    }


@app.post("/v1/ingest", response_model=IngestResponse)
async def ingest(
    request: IngestRequest,
    x_nexusflow_tenant: str | None = Header(default=None),
) -> IngestResponse:
    if not request.payload:
        raise HTTPException(status_code=400, detail="payload is required")

    if x_nexusflow_tenant and x_nexusflow_tenant != str(request.tenant_id):
        raise HTTPException(status_code=403, detail="tenant header does not match payload tenant_id")

    event = IngestEvent(**request.model_dump())
    published = await publisher.publish(NEXUSFLOW_INGEST_RECEIVED, event.model_dump(mode="json"))

    return IngestResponse(
        event=event,
        published_subject=published.subject,
        publish_mode=published.mode,
    )
