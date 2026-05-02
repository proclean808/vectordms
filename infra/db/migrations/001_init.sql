CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS threads (
    thread_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    platform_source TEXT NOT NULL,
    model_id TEXT,
    user_id UUID,
    project_id UUID,
    topic_tags TEXT[] DEFAULT '{}',
    classification TEXT NOT NULL DEFAULT 'Internal',
    status TEXT NOT NULL DEFAULT 'active',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    last_activity TIMESTAMPTZ,
    message_count INTEGER NOT NULL DEFAULT 0,
    token_count INTEGER NOT NULL DEFAULT 0,
    extracted_entities JSONB NOT NULL DEFAULT '{}',
    confidence_score DOUBLE PRECISION NOT NULL DEFAULT 0,
    risk_tags TEXT[] DEFAULT '{}'
);

CREATE TABLE IF NOT EXISTS messages (
    message_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    thread_id UUID NOT NULL REFERENCES threads(thread_id),
    parent_id UUID,
    platform_message_id TEXT,
    role TEXT NOT NULL,
    content_raw TEXT NOT NULL,
    content_sanitized TEXT,
    content_structured JSONB NOT NULL DEFAULT '{}',
    model_metadata JSONB NOT NULL DEFAULT '{}',
    sentiment JSONB NOT NULL DEFAULT '{}',
    intent TEXT,
    attachments JSONB NOT NULL DEFAULT '[]',
    tool_calls JSONB NOT NULL DEFAULT '[]',
    citations JSONB NOT NULL DEFAULT '[]',
    redaction_log JSONB NOT NULL DEFAULT '[]',
    timestamp TIMESTAMPTZ NOT NULL DEFAULT now(),
    edit_history JSONB NOT NULL DEFAULT '[]'
);

CREATE TABLE IF NOT EXISTS insights (
    insight_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL,
    source_thread_ids UUID[] DEFAULT '{}',
    source_message_ids UUID[] DEFAULT '{}',
    insight_type TEXT NOT NULL,
    content TEXT NOT NULL,
    summary TEXT,
    confidence DOUBLE PRECISION NOT NULL,
    evidence_links JSONB NOT NULL DEFAULT '[]',
    assigned_to UUID,
    due_date TIMESTAMPTZ,
    status TEXT NOT NULL DEFAULT 'new',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ,
    external_references JSONB NOT NULL DEFAULT '[]'
);

CREATE INDEX IF NOT EXISTS idx_messages_thread_id ON messages(thread_id);
CREATE INDEX IF NOT EXISTS idx_insights_tenant_id ON insights(tenant_id);
