# System Architecture & Trust Boundaries

> **Status:** Template — populate with your project's components, data stores, and trust boundaries during Phase 1 (`proposal.md` -> `spec.md`).

## Component / Service Topology
- **Entrypoint / API / UI Layer:** `<e.g., Web UI, REST/GraphQL API, CLI>` — input validation, auth/session handling, request routing.
- **Core Domain / Business Logic:** `<e.g., Application services, domain modules, engines>` — invariant enforcement and core workflows.
- **Background Workers / Async Pipelines:** `<e.g., Queue consumers, schedulers, batch jobs>` — idempotent async processing and retries.

## Trust Boundaries & Data Ownership
- **Primary Persistence:** `<e.g., PostgreSQL / SQLite / MongoDB>` — authoritative relational/document state and migrations (`db/migrations/`).
- **Messaging / Event Streams (if applicable):** `<e.g., Kafka / RabbitMQ / SQS>` — async events, partitioning, and dead-letter handling.
- **Cache / Ephemeral State (if applicable):** `<e.g., Redis / in-memory cache>` — TTLs, invalidation rules, and fallback behavior.
- **External Integrations:** `<e.g., OAuth providers, payment/webhook APIs, object storage>` — timeouts, retries, signature verification.
