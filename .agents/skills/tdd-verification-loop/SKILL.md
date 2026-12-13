---
name: tdd-verification-loop
description: >-
  Executes the Phase 4 5-Layer Verification Loop (spec-first Red-Green TDD,
  property-based testing, mutation testing, runtime/E2E QA, and Evidence Stop Gate).
  Use when implementing or verifying any vertical slice or bugfix.
---

# 5-Layer Verification Loop

## Rules
- Never write implementation and self-confirming unit tests in a single pass.

## Steps
1. **Red (Spec-First Tests):** From `spec.md` `WHEN / THEN` scenarios, write failing tests first (or delegate test authoring to an isolated subagent) and verify they fail for the expected reason.
2. **Green (Implement):** Write the minimal slice implementation to turn the spec tests green.
3. **Property-Based Testing:** Add property-based tests (e.g., `Hypothesis`, `fast-check`, `proptest`, `rapid`) covering domain invariants, round-trip serialization, idempotency, boundary conditions, and state conservation.
4. **Mutation Testing:** Run mutation testing (e.g., `Stryker`, `mutmut`, `cargo-mutants`, `go-mutesting`) on changed critical modules and strengthen weak assertions for surviving mutants.
5. **Runtime / E2E QA & Evidence Stop Gate:** Run live integration, API, CLI, or browser/E2E checks (e.g., Playwright when UI is involved) and capture fresh terminal output proving build, types, unit/PBT/mutation, and runtime checks pass before setting `passes: true` in `tasks.md`.
6. **Atomic Checkpoint Commit:** Once the Evidence Stop Gate passes, stage only that slice's files and create an atomic Conventional Commit (`<type>(<scope>): <summary>`) with a body summarizing why and what changed, plus `Spec:`, `Slice:`, and (if applicable) `Vuln-Id:` / `Evidence-Ref:` trailers so `git revert` or `git bisect` isolates the exact slice cleanly.
