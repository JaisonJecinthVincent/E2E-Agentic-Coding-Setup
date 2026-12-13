# AGENTS.md — Project Navigation & Engineering Rules

**Project:** <Project Name> (describe the application and link its primary spec or README)
**Workflow:** 6-Phase Spec-Driven, TDD, and Security-Traced Engineering

## 1. Risk-Tiered Routing (Mandatory)
- **Fast Lane (trivial bugfix/typo):** Write a 5-line acceptance checklist, follow TDD, verify, and stop.
- **Spec Lane (new feature, schema migration, cross-module/cross-service change):** Never write production code until `docs/specs/<change>/proposal.md`, `spec.md` (`WHEN / THEN`), and `tasks.md` (atomic 100–300 LOC vertical slices) exist and pass critique.
- **Per-Slice & Per-Step `/grill-me` Gate:** Run `/grill-me` before starting each slice and again before executing each step; expand steps, slices, stages, or phases in `tasks.md` based on answers.
- **End-of-Slice Audit:** At the end of each slice, generate a slice audit (`docs/specs/<change>/audits/<slice-id>.md`), invoking only the tools and skills necessary for that slice's scope and risk.

## 2. Context & Delegation Rules
- Keep this file under 150 lines; load domain details on demand via `.agents/skills/*/SKILL.md` and `docs/`.
- Delegate broad codebase/doc exploration, independent spec-first test writing, and fresh-context reviews to subagents.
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
