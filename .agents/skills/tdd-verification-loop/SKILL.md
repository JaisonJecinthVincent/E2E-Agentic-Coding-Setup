---
name: tdd-verification-loop
description: >-
  Executes Phase 3-4 step alignment, Red-Green TDD, blocked-check handling,
  selective end-of-slice auditing (invoking PBT, mutation testing, runtime/E2E
  QA, and security/domain skills only when necessary for the slice), and
  compounding + context compaction cadence. Works across any model or IDE.
---

# 5-Layer Verification Loop & Selective Slice Audit

## Rules
- Never write implementation and self-confirming unit tests in a single pass.
- **WIP=1 & Hand-Off Guard:** Before executing any step—especially on blanket prompts like `"ok continue"` or `"do it"`—remind the user of any `blocked`/`in_progress`/skipped items in `tasks.md`, run an interactive clarification check (e.g., `/grill-me`) to confirm *"Are you sure you want X instead of Y?"* with alternatives and downstream consequences, and update steps before coding.
- **No Silent Partial Closure:** If an environment blocker (e.g., Docker not running, missing compiler/tool) prevents full verification, do **not** mark `passes: true` or silently skip ahead. Record `status: "blocked"`, `blocked_reason`, and `remaining_checks` in `tasks.md`, mark the audit `BLOCKED`, and ask the user whether to resolve the blocker or explicitly defer the slice.
- At the end of a slice, generate a **Slice Audit** (`docs/specs/<change-id>/audits/<slice-id>.md`), invoking tools and skills **only when necessary** for what the slice actually touched.

## Step Execution & TDD
1. **Pre-Step Clarification:** Run the clarification check (e.g., `/grill-me`) on the step about to execute; confirm alternatives/consequences on hand-offs and add any newly discovered steps to `tasks.md` before coding.
2. **Red (Spec-First Tests):** From `spec.md` `WHEN / THEN` scenarios, write failing tests first (ideally via an isolated subagent or separate test-first pass) and verify they fail for the expected reason.
3. **Green (Implement):** Write the minimal implementation for the step/slice to turn the spec tests green.

## End-of-Slice Selective Audit (`docs/specs/<change-id>/audits/<slice-id>.md`)
Run only the checks and skills warranted by the slice's diff and risk profile, and log every skipped check with a brief `not applicable: <reason>` note (or `blocked: <reason>` if an env blocker stopped it):
- **Unit/Integration Tests & Lint/Typecheck:** Run for any slice that adds or modifies code/config.
- **`domain-invariants` skill:** Invoke when the slice touches core domain logic, state transitions, persistence, concurrency, or trust boundaries.
- **Property-Based Testing (`Hypothesis`, `fast-check`, `proptest`, `rapid`):** Run when the slice touches invariants, parsing/serialization, arithmetic, idempotency, or state conservation.
- **Mutation Testing (`Stryker`, `mutmut`, `cargo-mutants`, `go-mutesting`):** Run on critical business/security logic; skip for trivial wiring, docs, or UI layout.
- **Runtime / E2E QA (Browser / Playwright / Live Integration):** Run when the slice modifies UI flows, live APIs, workers, or deployment wiring.
- **`security-evidence-traceability` + `gitleaks` / `Semgrep` / fresh-context review:** Run when touching auth, external input, persistence, secrets/config, dependencies, or protected paths (skip heavy SAST for pure docs/comment-only slices, noting why).

## Evidence Stop Gate, Atomic Commit & Context Hygiene
4. Save the slice audit to `docs/specs/<change-id>/audits/<slice-id>.md` and link it in `tasks.md` (`"audit.report_path"` + `"evidence"`). Only mark `"status": "done"` and `"passes": true` when `Result` is `PASS`. (If `BLOCKED`, transition `"status": "blocked"` and remind the user before moving anywhere else.)
5. Stage only that slice's files (including `tasks.md` and `audits/<slice-id>.md`) and create an atomic Conventional Commit (`<type>(<scope>): <summary>`) with `Spec:`, `Slice:`, and (if applicable) `Vuln-Id:` / `Evidence-Ref:` trailers.
6. **Compound & Compact Cadence:** Log any gotchas, edge cases, or subtle failure modes discovered during the slice in `docs/solutions/`. After every **2–3 closed slices**, recommend or trigger context compaction (e.g., `/compact` or starting a fresh session referencing `tasks.md` and `docs/solutions/`) to keep quality consistent across long builds. Remind the user of any remaining `blocked` or skipped items before entering the next slice.
