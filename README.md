# NexusFlow

**Cross-Channel AI Thread Export & Intelligence Orchestration System**

NexusFlow is the runnable scaffold for a real-time cross-channel AI thread export, sanitization, classification, and intelligence-routing layer for PlatFormula.ONE / MemBRAIN / TALON.

It is designed to ingest conversations from fragmented AI-native apps, normalize them into canonical contracts, sanitize sensitive content, extract operational intelligence, and route verified outputs into memory, knowledge-base, CRM, analytics, workflow, and audit systems.

## Current Status

Status: initialized and scaffolded.

Included in this first cut:

- JSON Schema contracts for `IngestEvent`, `Thread`, `Message`, `Insight`, `User`, and `RoutingEvent`
- Python Pydantic models for core NexusFlow entities
- FastAPI gateway skeleton with `/health` and `/v1/ingest`
- TALON-style sanitizer policy gate
- Routing policy YAML
- PostgreSQL migration for core metadata tables
- Docker Compose stack for Postgres, NATS JetStream, Qdrant, MinIO, and gateway
- Minimal schema and sanitizer tests

## Architecture Flow

```text
Gateway -> Normalizer -> Sanitizer -> Intelligence -> Router -> Dashboard / Destinations
```

Initial NATS subjects:

```text
nexusflow.ingest.received
nexusflow.thread.created
nexusflow.thread.updated
nexusflow.message.created
nexusflow.message.normalized
nexusflow.message.sanitized
nexusflow.message.quarantined
nexusflow.insight.created
nexusflow.routing.requested
nexusflow.routing.completed
nexusflow.routing.failed
```

## Local Development

```bash
cp .env.example .env
make install
make test
make up
make run
```

The gateway will be available at:

```text
http://localhost:8000
```

Health check:

```bash
curl http://localhost:8000/health
```

Ingest example:

```bash
curl -X POST http://localhost:8000/v1/ingest \
  -H 'Content-Type: application/json' \
  -d '{
    "tenant_id": "00000000-0000-0000-0000-000000000000",
    "platform_source": "custom_app",
    "ingest_mode": "realtime",
    "payload": {"messages": []}
  }'
```

## Immediate Next Engineering Tasks

1. Wire gateway publish path to NATS JetStream.
2. Add normalizer service and `MessageCreated` event emission.
3. Persist threads/messages to PostgreSQL.
4. Expand TALON sanitizer with organization-specific policy packs.
5. Add Qdrant indexing for sanitized messages and insights.
6. Add router worker and destination adapter interface.
7. Add dashboard BFF API.

## Repository Note

This scaffold currently lives in `proclean808/vectordms` because the connected GitHub tool exposed write access to existing repositories but did not expose a native create-repository operation. The repo was empty/uninitialized before this scaffold was committed.
