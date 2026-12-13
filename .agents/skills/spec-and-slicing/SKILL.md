---
name: spec-and-slicing
description: >-
  Guides Phase 1 and Phase 2 of the engineering workflow: requirements interrogation,
  proposal.md and spec.md authoring, vertical tracer-bullet slicing in tasks.md,
  and fresh-context critique before coding. Use when starting any new feature or architectural change.
---

# Spec & Vertical Slicing Playbook

## Steps
1. Read project requirements, existing docs, and relevant code to identify ambiguities in invariants, failure modes, and boundaries.
2. Interrogate open decisions (using `/grill-me` style one-question-at-a-time alignment) until non-goals and contracts are explicit.
3. Create `docs/specs/<change-id>/proposal.md` (motivation, architectural impact, scope, non-goals, rollout plan).
4. Create `docs/specs/<change-id>/spec.md` with formal `WHEN / THEN` scenarios, API/interface/schema contracts, and invariants.
5. Decompose `spec.md` into atomic vertical slices (~100–300 LOC cutting data/schema + logic + interface/API + tests) in `docs/specs/<change-id>/tasks.md` using structured checklist items (`passes: false`).
6. Launch a fresh `research`/`self` subagent to critique `proposal.md`, `spec.md`, and `tasks.md` for race conditions, coupling, and missing edge cases before editing code.
