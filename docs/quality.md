# Quality & Verification Standards

Enforces Phase 4 (5-Layer Verification Loop & Selective Slice Audit):

1. **Independent Spec-First Red-Green TDD:** Generate failing tests directly from `docs/specs/<change>/spec.md` `WHEN / THEN` scenarios *before* implementation (ideally in an isolated subagent or separate test-first session), confirm expected failure, then implement until green.
2. **Property-Based Testing (When Applicable):** Use property-based testing tools for your stack (e.g., `Hypothesis`, `fast-check`, `proptest`, `rapid`) when touching domain invariants, serialization round-trips, idempotency, arithmetic, or boundary conditions.
3. **Targeted Mutation Testing (When Applicable):** Run mutation testing (e.g., `Stryker`, `mutmut`, `cargo-mutants`, `go-mutesting`) when changing critical business or security logic, and eliminate surviving mutants.
4. **Real Runtime / E2E QA (When Applicable):** Verify live stack health, logs, API contracts, background jobs, and UI flows via integration tests and browser/E2E automation (e.g., Playwright) when runtime or UI behavior changes.
5. **Selective Slice Audit, Evidence Stop Gate & Context Hygiene:** At the end of each slice, generate `docs/specs/<change>/audits/<slice-id>.md` invoking only the tools and skills necessary for that slice (recording skipped ones with `not applicable` reasons). No slice in `tasks.md` may transition to `passes: true` without a passing audit and fresh terminal output. Log gotchas in `docs/solutions/` as slices close, and compact/reset context (e.g., `/compact` or a fresh session) every **2–3 slices** to keep quality consistent across long builds.
