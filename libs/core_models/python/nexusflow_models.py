from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Classification(str, Enum):
    public = "Public"
    internal = "Internal"
    confidential = "Confidential"
    restricted = "Restricted"
    critical = "Critical"


class ThreadStatus(str, Enum):
    active = "active"
    archived = "archived"
    quarantined = "quarantined"
    deleted = "deleted"


class MessageRole(str, Enum):
    user = "user"
    assistant = "assistant"
    system = "system"
    tool = "tool"


class IngestMode(str, Enum):
    realtime = "realtime"
    batch = "batch"


class InsightType(str, Enum):
    decision = "decision"
    feature_request = "feature_request"
    risk = "risk"
    finding = "finding"
    action_item = "action_item"
    knowledge_gap = "knowledge_gap"


class InsightStatus(str, Enum):
    new = "new"
    in_review = "in_review"
    verified = "verified"
    rejected = "rejected"
    implemented = "implemented"


class UserRole(str, Enum):
    admin = "admin"
    analyst = "analyst"
    user = "user"
    viewer = "viewer"


class PolicyDecision(str, Enum):
    allow = "ALLOW"
    allow_with_redaction = "ALLOW_WITH_REDACTION"
    hash_fields = "HASH_FIELDS"
    tokenize_fields = "TOKENIZE_FIELDS"
    quarantine = "QUARANTINE"
    block = "BLOCK"
    review_required = "REVIEW_REQUIRED"


class IngestEvent(BaseModel):
    event_id: UUID = Field(default_factory=uuid4)
    tenant_id: UUID
    platform_source: str
    ingest_mode: IngestMode = IngestMode.realtime
    received_at: datetime = Field(default_factory=datetime.utcnow)
    ingestion_source_id: str | None = None
    provider_metadata: dict[str, Any] = Field(default_factory=dict)
    payload: dict[str, Any]


class Thread(BaseModel):
    thread_id: UUID = Field(default_factory=uuid4)
    tenant_id: UUID
    platform_source: str
    model_id: str | None = None
    user_id: UUID | None = None
    project_id: UUID | None = None
    topic_tags: list[str] = Field(default_factory=list)
    classification: Classification = Classification.internal
    status: ThreadStatus = ThreadStatus.active
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_activity: datetime | None = None
    message_count: int = 0
    token_count: int = 0
    extracted_entities: dict[str, Any] = Field(default_factory=dict)
    confidence_score: float = 0.0
    risk_tags: list[str] = Field(default_factory=list)


class Message(BaseModel):
    message_id: UUID = Field(default_factory=uuid4)
    thread_id: UUID
    parent_id: UUID | None = None
    platform_message_id: str | None = None
    role: MessageRole
    content_raw: str
    content_sanitized: str | None = None
    content_structured: dict[str, Any] = Field(default_factory=dict)
    model_metadata: dict[str, Any] = Field(default_factory=dict)
    sentiment: dict[str, Any] = Field(default_factory=dict)
    intent: str | None = None
    attachments: list[dict[str, Any]] = Field(default_factory=list)
    tool_calls: list[dict[str, Any]] = Field(default_factory=list)
    citations: list[dict[str, Any]] = Field(default_factory=list)
    redaction_log: list[dict[str, Any]] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    edit_history: list[dict[str, Any]] = Field(default_factory=list)


class Insight(BaseModel):
    insight_id: UUID = Field(default_factory=uuid4)
    tenant_id: UUID
    source_thread_ids: list[UUID] = Field(default_factory=list)
    source_message_ids: list[UUID] = Field(default_factory=list)
    insight_type: InsightType
    content: str
    summary: str | None = None
    confidence: float = Field(ge=0.0, le=1.0)
    evidence_links: list[dict[str, Any]] = Field(default_factory=list)
    assigned_to: UUID | None = None
    due_date: datetime | None = None
    status: InsightStatus = InsightStatus.new
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime | None = None
    external_references: list[dict[str, Any]] = Field(default_factory=list)


class User(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    tenant_id: UUID
    email_hash: str | None = None
    role: UserRole = UserRole.user
    project_access: list[UUID] = Field(default_factory=list)
    platform_accounts: list[dict[str, Any]] = Field(default_factory=list)
    preferences: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login_at: datetime | None = None


class SanitizationResult(BaseModel):
    content_sanitized: str
    classification: Classification
    sanitization_status: str
    redaction_log: list[dict[str, Any]] = Field(default_factory=list)
    risk_tags: list[str] = Field(default_factory=list)
    policy_decision: PolicyDecision
