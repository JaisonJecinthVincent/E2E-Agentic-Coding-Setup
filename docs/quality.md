# Quality & Verification Standards

Enforces Phase 4 (5-Layer Verification Loop):

1. **Independent Spec-First Red-Green TDD:** Generate failing tests directly from `docs/specs/<change>/spec.md` `WHEN / THEN` scenarios *before* implementation (ideally in an isolated subagent), confirm expected failure, then implement until green.
2. **Property-Based Testing:** Use property-based testing tools for your stack (e.g., `Hypothesis`, `fast-check`, `proptest`, `rapid`) to verify domain invariants, serialization round-trips, idempotency, and boundary conditions.
3. **Targeted Mutation Testing:** Run mutation testing (e.g., `Stryker`, `mutmut`, `cargo-mutants`, `go-mutesting`) on critical business logic and eliminate surviving mutants.
4. **Real Runtime / E2E QA:** Verify live stack health, logs, API contracts, background jobs, and UI flows via integration tests and browser/E2E automation (e.g., Playwright when applicable).
5. **Evidence Stop Gate:** No slice in `tasks.md` may transition to `passes: true` without fresh passing command output.
