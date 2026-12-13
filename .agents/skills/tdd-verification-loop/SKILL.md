---
name: tdd-verification-loop
description: >-
  Executes Phase 3-4 step alignment, Red-Green TDD, and selective end-of-slice
  auditing (invoking PBT, mutation testing, runtime/E2E QA, and security/domain
  skills only when necessary for the slice). Use when implementing or verifying
  any vertical slice or bugfix.
---

# 5-Layer Verification Loop & Selective Slice Audit

## Rules
- Never write implementation and self-confirming unit tests in a single pass.
- Before executing any step in `tasks.md`, run `/grill-me` and update steps if responses uncover new requirements or edge cases.
- At the end of a slice, generate a **Slice Audit** (`docs/specs/<change-id>/audits/<slice-id>.md`), invoking tools and skills **only when necessary** for what the slice actually touched.

## Step Execution & TDD
1. **Pre-Step `/grill-me`:** Run `/grill-me` on the step about to execute; add any newly discovered steps to `tasks.md` before coding.
2. **Red (Spec-First Tests):** From `spec.md` `WHEN / THEN` scenarios, write failing tests first (or delegate test authoring to an isolated subagent) and verify they fail for the expected reason.
3. **Green (Implement):** Write the minimal implementation for the step/slice to turn the spec tests green.

## End-of-Slice Selective Audit (`docs/specs/<change-id>/audits/<slice-id>.md`)
Run only the checks and skills warranted by the slice's diff and risk profile, and log every skipped check with a brief `not applicable: <reason>` note:
- **Unit/Integration Tests & Lint/Typecheck:** Run for any slice that adds or modifies code/config.
- **`domain-invariants` skill:** Invoke when the slice touches core domain logic, state transitions, persistence, concurrency, or trust boundaries.
- **Property-Based Testing (`Hypothesis`, `fast-check`, `proptest`, `rapid`):** Run when the slice touches invariants, parsing/serialization, arithmetic, idempotency, or state conservation.
- **Mutation Testing (`Stryker`, `mutmut`, `cargo-mutants`, `go-mutesting`):** Run on critical business/security logic; skip for trivial wiring, docs, or UI layout.
- **Runtime / E2E QA (`Playwright` / live integration):** Run when the slice modifies UI flows, live APIs, workers, or deployment wiring.
- **`security-evidence-traceability` + `gitleaks` / `Semgrep` / fresh-context review:** Run when touching auth, external input, persistence, secrets/config, dependencies, or protected paths (skip heavy SAST for pure docs/comment-only slices, noting why).

## Evidence Stop Gate & Atomic Commit
4. Save the slice audit to `docs/specs/<change-id>/audits/<slice-id>.md` and link it in `tasks.md` (`"audit.report_path"` + `"evidence"`). Only then set `"passes": true`.
5. Stage only that slice's files (including `tasks.md` and `audits/<slice-id>.md`) and create an atomic Conventional Commit (`<type>(<scope>): <summary>`) with `Spec:`, `Slice:`, and (if applicable) `Vuln-Id:` / `Evidence-Ref:` trailers.
