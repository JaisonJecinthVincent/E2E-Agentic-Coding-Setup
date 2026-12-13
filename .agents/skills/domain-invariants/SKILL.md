---
name: domain-invariants
description: >-
  Template and checklist for enforcing project-specific domain invariants, state
  machine rules, data consistency, and architectural constraints defined in
  docs/architecture.md and docs/specs/. Use when designing or coding core logic,
  persistence, concurrency, or integration boundaries.
---

# Project Domain Invariants

> Customize this file with the concrete invariants of your software project (and keep `docs/architecture.md` in sync).

1. **Data Integrity & Precision:** Enforce explicit types and precision rules for critical values (e.g., fixed-point/decimal types for currency or quantities, UTC timestamps, explicit units, validated schemas at trust boundaries).
2. **State Machine & Transition Rules:** Document valid entity states and illegal transitions; reject or guard out-of-order updates atomically.
3. **Idempotency & Concurrency:** Protect mutating endpoints, background jobs, and message consumers against duplicate delivery, race conditions, and partial writes (e.g., idempotency keys, optimistic locking, transactional outbox).
4. **Crash Safety & Durability:** Persist critical state before acknowledging work or advancing queue/stream offsets; ensure startup/recovery restores consistent state.
5. **Security & Trust Boundaries:** Validate, authorize, and sanitize all external inputs at module/service boundaries; never trust client-supplied identities, prices, permissions, or state.
