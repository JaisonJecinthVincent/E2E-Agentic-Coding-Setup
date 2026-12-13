---
description: Enforces the 6-phase spec-driven, TDD, and security-traced engineering workflow across all tasks.
---

# Engineering Workflow Rule

1. **Phase 1 (Define):** Before implementing any feature or architectural change, run `/grill-me` (one question at a time) to resolve ambiguities against project requirements, then author `docs/specs/<change>/proposal.md` and `docs/specs/<change>/spec.md` with `WHEN / THEN` scenarios and invariants.
2. **Phase 2 (Plan):** Break `spec.md` into vertical tracer-bullet slices (~100–300 LOC each) with initial steps in `docs/specs/<change>/tasks.md` (`passes: false`). Run a fresh-context/cross-model critique before coding.
3. **Phase 3 (Build — Slice & Step `/grill-me` Loop):**
   - **Before each slice:** Invoke `/grill-me` to stress-test edge cases, assumptions, and boundaries for that slice. Based on responses, add or refine steps in that slice—or add new slices/stages/phases in `tasks.md` (and update `spec.md` if contracts change).
   - **Before each step:** Invoke `/grill-me` again before executing the step to confirm exact design/implementation choices; if responses reveal missing work, add steps to the slice/stage/phase before proceeding.
   - Implement one step/slice at a time (in an isolated branch/worktree when parallel). Verify any new external package before adding it (registry/supply-chain check) and commit lockfiles.
4. **Phase 4 (Verify & End-of-Slice Audit):** Follow independent Spec-First Red-Green TDD. At the end of each slice, generate a **Slice Audit** (`docs/specs/<change>/audits/<slice-id>.md` from `docs/specs/_template/audit.md`) using the tools and skills mentioned in the plan **only when necessary** for what the slice changed (e.g., `domain-invariants`, `tdd-verification-loop`, `security-evidence-traceability`, PBT, mutation testing, runtime/Playwright QA, `gitleaks`, `Semgrep`, fresh-context review), recording each skipped tool/skill with a brief `not applicable` reason. Never mark a slice `passes: true` without fresh passing audit output. Immediately create an atomic `git commit` using Conventional Commits (`<type>(<scope>): <summary>` + descriptive body + `Slice:`/`Spec:`/`Vuln-Id:` trailers) after each passing slice so any regression is cleanly reversible via `git revert <sha>` or `git bisect`.
5. **Phase 5 (Audit & Trace):** When security-relevant code, dependencies, auth, inputs, or protected paths are touched (or at milestone end), run `gitleaks`, `Semgrep`, and fresh-context security review. Store sanitized vulnerability evidence in `docs/security/` (never raw secrets/exploits), trace every finding with `VULN-YYYY-NNNN` -> symbol/commit -> regression test -> `Vuln-Id:` trailer, and keep PRs <= 300–400 LOC.
6. **Phase 6 (Compound):** Record every escaped bug, confirmed vulnerability, or subtle failure mode in `docs/solutions/` and encode deterministic lint/`Semgrep` rules when possible.
