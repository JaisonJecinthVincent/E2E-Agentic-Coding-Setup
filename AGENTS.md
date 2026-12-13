# AGENTS.md — Project Navigation & Engineering Rules

**Project:** <Project Name> (describe the application and link its primary spec or README)
**Workflow:** 6-Phase Spec-Driven, TDD, and Security-Traced Engineering

## 1. Risk-Tiered Routing (Mandatory)
- **Fast Lane (trivial bugfix/typo):** Write a 5-line acceptance checklist, follow TDD, verify, and stop.
- **Spec Lane (new feature, schema migration, cross-module/cross-service change):** Never write production code until `docs/specs/<change>/proposal.md`, `spec.md` (`WHEN / THEN`), and `tasks.md` (atomic 100–300 LOC vertical slices) exist and pass critique.
- **Per-Slice & Per-Step Clarification Gate:** Run an interactive clarification gate (e.g., `/grill-me` or one-question-at-a-time alignment) before starting each slice and again before executing each step; expand steps, slices, stages, or phases in `tasks.md` based on answers.
- **WIP=1 & Skipped-Task Reminders:** Close each slice end-to-end (`passes: true`, audit, atomic commit) before starting the next. If blocked by tooling/env, mark `"blocked"` with `"blocked_reason"` and `"remaining_checks"` in `tasks.md`—never leave multiple slices dangling in `"in_progress"`. Always remind the user of any pending, blocked, or skipped items on resume, slice transition, or hand-off.
- **Blanket Hand-Off Guard (`"ok continue"`, `"do it"`):** Never bypass the clarification gate on vague hand-offs. Remind the user of open/skipped items, ask *"Are you sure you want X instead of Y?"* with concrete alternatives, state what executing will lead to, and confirm before proceeding.
- **End-of-Slice Audit:** At the end of each slice, generate a slice audit (`docs/specs/<change>/audits/<slice-id>.md`), invoking only the tools and skills necessary for that slice's scope and risk.

## 2. Context, Delegation & Hygiene Rules
- Keep this file under 150 lines and IDE/model-agnostic; load domain details on demand via `.agents/skills/*/SKILL.md` and `docs/`.
- Delegate broad codebase/doc exploration, independent spec-first test writing, and fresh-context reviews to isolated subagents or fresh review sessions.
- **Disjoint Tasks:** Whenever tasks, slices, or modules are disjoint (non-overlapping files/state), proactively suggest parallel execution (e.g., `/teamwork`, `/swarm`, or parallel subagents/worktrees) before proceeding sequentially.
- **Compounding & Context Compaction:** Log gotchas and subtle failure modes in `docs/solutions/` as slices close, and compact or reset context (e.g., `/compact` or a fresh session referencing `tasks.md`) every 2–3 slices to keep quality consistent across long builds.
- Never self-confirm implementation with tests written in the same pass without independent spec scenarios.

## 3. Git & Revert Hygiene (Mandatory)
- Commit **every passing vertical slice or fix atomically** immediately after verification passes—never bundle unrelated changes into one commit.
- Use **Conventional Commits** (`<type>(<scope>): <imperative summary>` where type is `feat|fix|test|refactor|chore|docs|ci|build|perf`), with a body explaining *what changed & why*, plus trailers (`Slice:`, `Spec:`, `Vuln-Id:`, `Evidence-Ref:`) so `git revert <sha>` and `git bisect` stay clean.

## 4. Commands (Customize for Your Stack & Verify Before Executing)
- **Build & Unit/Integration Tests:** `<your test command>` (e.g., `npm test`, `pytest -v`, `go test -v ./...`, `cargo test`)
- **Lint, Format & Typecheck:** `<your lint/format commands>` (e.g., `eslint .`, `ruff check .`, `gofmt -l .`, `tsc --noEmit`)
- **Property & Mutation Testing:** `<your PBT/mutation commands>` (e.g., `mutmut run`, `npx stryker run`)
- **Security Scans:** `gitleaks detect --source .`, `semgrep --config auto .`
- **Local Run / Deploy:** `<your dev/container command>` (e.g., `docker compose up`, `make dev`)

## 5. Protected Paths (Require Explicit Authorization)
- `.env*` (blocked), `db/migrations/`, `.github/workflows/`, `tests/`, `docs/security/`, `baseline.json`
- Never add inline suppressions (`nosemgrep`, `gitleaks:allow`, `trivy:ignore`) without a `VULN-YYYY-NNNN` ID and `docs/security/waivers.json` entry.

## 6. Knowledge & Playbook Pointers
- Architecture & Trust Boundaries: `docs/architecture.md`
- Quality, PBT & Mutation Gates: `docs/quality.md`
- Security Evidence & Traceability Ledger: `docs/security/findings-ledger.json`
- Compounding Post-Mortems & Gotchas: `docs/solutions/`
- Skills (`.agents/skills/`): `spec-and-slicing`, `tdd-verification-loop`, `security-evidence-traceability`, `domain-invariants`
