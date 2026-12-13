---
name: spec-and-slicing
description: >-
  Guides Phase 1, Phase 2, and dynamic re-slicing via interactive clarification
  (e.g., /grill-me): requirements interrogation, proposal.md and spec.md authoring,
  vertical tracer-bullet slicing and step breakdown in tasks.md, WIP=1 slice
  discipline, skipped-task reminders, and hand-off confirmation. Works across any
  model or IDE when starting a feature, entering a slice, resuming work, or
  refining steps before execution.
---

# Spec & Vertical Slicing Playbook

## Phase 1–2: Initial Spec & Slicing
1. Read project requirements, existing docs, and relevant code to identify ambiguities in invariants, failure modes, and boundaries.
2. Interrogate open decisions one question at a time (using `/grill-me` if your IDE supports it, or direct sequential questions) until non-goals and contracts are explicit.
3. Create `docs/specs/<change-id>/proposal.md` (motivation, architectural impact, scope, non-goals, rollout plan).
4. Create `docs/specs/<change-id>/spec.md` with formal `WHEN / THEN` scenarios, API/interface/schema contracts, and invariants.
5. Decompose `spec.md` into atomic vertical slices (~100–300 LOC cutting data/schema + logic + interface/API + tests) in `docs/specs/<change-id>/tasks.md`, each containing initial `"steps"`, `"passes": false`, `"blocked_reason": ""`, `"remaining_checks": []`, and an `"audit"` object. Flag any disjoint, non-overlapping slices and proactively suggest parallel execution (e.g., `/teamwork`, `/swarm`, or parallel subagents/worktrees) when helpful.
6. Run a fresh-context critique (via a subagent or a separate clean session/model pass) on `proposal.md`, `spec.md`, and `tasks.md` for race conditions, coupling, and missing edge cases before editing code.

## Phase 3: WIP=1, Reminders, Hand-Off Guard & Clarification Loop
7. **WIP=1 Check & Skipped-Task Reminder:** Before starting or switching slices—and whenever resuming a session—read `tasks.md` and explicitly remind the user of any `"blocked"`, `"in_progress"`, or skipped slices/steps (`passes: false`) and what remains to close them. Do not start a new slice while another is `"in_progress"` unless the user explicitly authorizes deferring the blocked slice (in which case transition it to `"blocked"` with `"blocked_reason"` and `"remaining_checks"`).
8. **Blanket Hand-Off Guard (`"ok continue"`, `"do it"`, `"proceed"`):** When the user delegates control broadly without specifying choices, never skip clarification or silently choose a path. Remind them of any open/skipped items, then run a clarification check (e.g., `/grill-me`) asking:
   - *"Are you sure you want to do `<recommended action>` instead of `<alternative>`?"*
   - Concrete alternatives (e.g., unblock/close `slice-01` now vs. defer with explicit `blocked` tracking).
   - Downstream consequences (*"Executing this will lead to..."*).
9. **Before each slice:** Run an interactive clarification gate (e.g., `/grill-me`) with the user on that slice's scope, edge cases, failure modes, and integration points. Based on the responses, add or refine `"steps"` in that slice—or add new slices, stages, or phases in `tasks.md` (and update `spec.md` if contracts changed). If multiple disjoint steps or slices are ready with no file/state overlap, suggest parallel execution (`/teamwork`, `/swarm`, or parallel worktrees).
10. **Before each step:** Run the clarification gate again before executing the step to confirm exact design/implementation choices. If responses reveal additional work or risks, append/insert the needed steps in `tasks.md` before executing.
