---
name: spec-and-slicing
description: >-
  Guides Phase 1, Phase 2, and dynamic re-slicing via /grill-me: requirements
  interrogation, proposal.md and spec.md authoring, vertical tracer-bullet slicing
  and step breakdown in tasks.md, and fresh-context critique. Use when starting a
  feature, entering a slice, or refining steps before execution.
---

# Spec & Vertical Slicing Playbook

## Phase 1–2: Initial Spec & Slicing
1. Read project requirements, existing docs, and relevant code to identify ambiguities in invariants, failure modes, and boundaries.
2. Interrogate open decisions using `/grill-me` (one question at a time) until non-goals and contracts are explicit.
3. Create `docs/specs/<change-id>/proposal.md` (motivation, architectural impact, scope, non-goals, rollout plan).
4. Create `docs/specs/<change-id>/spec.md` with formal `WHEN / THEN` scenarios, API/interface/schema contracts, and invariants.
5. Decompose `spec.md` into atomic vertical slices (~100–300 LOC cutting data/schema + logic + interface/API + tests) in `docs/specs/<change-id>/tasks.md`, each containing initial `"steps"`, `"passes": false`, and an `"audit"` object.
6. Launch a fresh `research`/`self` subagent to critique `proposal.md`, `spec.md`, and `tasks.md` for race conditions, coupling, and missing edge cases before editing code.

## Phase 3: Per-Slice & Per-Step `/grill-me` Re-Planning
7. **Before each slice:** Run `/grill-me` with the user on that slice's scope, edge cases, failure modes, and integration points. Based on the responses, add or refine `"steps"` in that slice—or add new slices, stages, or phases in `tasks.md` (and update `spec.md` if contracts changed).
8. **Before each step:** Run `/grill-me` again before executing the step to confirm exact design/implementation choices. If responses reveal additional work or risks, append/insert the needed steps in `tasks.md` before executing.
