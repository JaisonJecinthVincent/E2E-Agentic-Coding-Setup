# Sample Project Prompt Guide

> Because `AGENTS.md` and `.agents/` already enforce the 6-phase workflow (specs, vertical slicing, Red-Green TDD, atomic commits, and security traceability), your prompt does **not** need to repeat process instructions. Focus on **product intent, stack, invariants, trust boundaries, failure modes, and scope**.

---

## Reusable Template

```markdown
# Project: <Project Name>

## 1. Core Flows
- <Primary end-to-end user or system workflows>

## 2. Tech Stack & Commands (or ask the agent to propose)
- **Languages / Frameworks:** <e.g., TypeScript + Next.js, Python + FastAPI, Go, Rust>
- **Data / Infra:** <e.g., PostgreSQL, Redis, Kafka, SQLite, CLI only>
- **Commands:** <test, lint, typecheck, and local run commands to put in AGENTS.md>

## 3. Domain Invariants (Rules That Must NEVER Break)
- <Data integrity, precision, state transitions, idempotency, conservation laws, SLAs>

## 4. Architecture & Trust Boundaries
- <Entrypoints, auth/authorization boundaries, data ownership, external integrations>

## 5. Failure Modes & Edge Cases to Test
- <Concurrency races, retries/duplicates, partial failures, malformed input, restarts>

## 6. Scope & Non-Goals (Milestone 1)
- **In Scope:** <Minimum end-to-end capabilities for the first milestone>
- **Non-Goals:** <Explicitly deferred features>

## 7. First Step
- Start in Phase 1: ask clarifying questions one at a time, populate `AGENTS.md`, `docs/architecture.md`, and `.agents/skills/domain-invariants/SKILL.md`, and draft the first `docs/specs/<change-id>/` (`proposal.md`, `spec.md`, `tasks.md`) before writing code.
```

---

## Concrete Example (Trading Platform)

```markdown
# Project: Event-Driven Stock Trading Platform

## 1. Core Flows
- Users deposit/withdraw cash, view live prices, and place `MARKET`, `LIMIT`, and `STOP_LOSS` buy/sell orders.
- Orders are validated against available cash/shares, matched against an order book, settled into a ledger, and pushed to clients in real time over WebSocket.

## 2. Tech Stack & Commands
- **Services / Modules:** Go (API gateway, matching engine), Python (market replay, settlement worker)
- **Infra:** PostgreSQL (authoritative state), Kafka (event log), Redis (price cache)
- **Commands:** `go test -v ./...`, `pytest -v`, `ruff check .`

## 3. Domain Invariants (Rules That Must NEVER Break)
- **Exact math:** No floats for money/quantities (`Decimal` / `NUMERIC(20,6)`).
- **Pre-trade holds:** Freeze required cash/shares before accepting an order; release unused holds on fill/cancel.
- **Conservation:** `available + held == deposits - net_settled` must always hold.
- **Crash safety & idempotency:** Never double-fill or double-settle on message replay or crash recovery.

## 4. Architecture & Trust Boundaries
- Clients only talk to the Gateway; never trust client-supplied prices, balances, or user IDs.
- All state-changing events go through PostgreSQL transactions + outbox before publishing to Kafka.

## 5. Failure Modes & Edge Cases to Test
- Insufficient funds/shares, partial fills, concurrent cancel vs. fill, duplicate Kafka deliveries, out-of-order price ticks, service restart mid-order.

## 6. Scope & Non-Goals (Milestone 1)
- **In Scope:** Single-currency equities, simulated market replay, basic auth, API + minimal UI.
- **Non-Goals:** Real brokerage connectivity, margin/shorting, options, multi-currency FX.

## 7. First Step
- Start in Phase 1: ask me any open design questions first, populate `AGENTS.md` / `docs/architecture.md` / `.agents/skills/domain-invariants/SKILL.md`, and propose the first vertical spec + slices before writing code.
```

---

## How Each Section Feeds This Setup

| Prompt Section | Feeds Directly Into |
| :--- | :--- |
| **1. Core Flows** | `docs/specs/<change>/proposal.md` & `spec.md` (`WHEN / THEN` scenarios) |
| **2. Tech Stack & Commands** | `AGENTS.md` (Section 4) & `.github/workflows/ci.yml` |
| **3. Domain Invariants** | `.agents/skills/domain-invariants/SKILL.md`, `spec.md` invariants, & property-based tests |
| **4. Architecture & Trust Boundaries** | `docs/architecture.md` & Phase 5 security threat model |
| **5. Failure Modes** | Red-Green TDD edge cases & `tests/security/` regression tests |
| **6. Scope & Non-Goals** | Keeps `docs/specs/<change>/tasks.md` vertical slices small (100–300 LOC) under WIP=1 closure |
| **7. First Step** | Triggers Phase 1 clarification before specs, and enforces per-slice/per-step alignment (e.g., `/grill-me`), skipped-task reminders, hand-off confirmations, and selective end-of-slice audits |

> **Tips (Works Across Any AI IDE or Model):**
> - Short hand-offs like *"ok continue"* or *"do it"* will intentionally pause to remind you of any blocked/skipped slices and run an interactive clarification check (e.g., `/grill-me`) with alternatives and downstream consequences before executing.
> - When slices or tasks are disjoint (non-overlapping files/state), the agent will suggest parallel execution (e.g., `/teamwork`, `/swarm`, or parallel subagents/worktrees).
> - Gotchas are logged in `docs/solutions/` as slices close, and the agent will recommend compacting or resetting context (e.g., `/compact` or a fresh session referencing `tasks.md`) every **2–3 slices** to keep quality consistent on long builds.
