---
description: Enforces the 6-phase spec-driven, TDD, and security-traced engineering workflow across all tasks.
---

# Engineering Workflow Rule

1. **Phase 1 (Define):** Before implementing any feature or architectural change, run `/grill-me` (one question at a time) or resolve ambiguities against project requirements, then author `docs/specs/<change>/proposal.md` and `docs/specs/<change>/spec.md` with `WHEN / THEN` scenarios and invariants.
2. **Phase 2 (Plan):** Break `spec.md` into vertical tracer-bullet slices (~100–300 LOC each) in `docs/specs/<change>/tasks.md` with `passes: false`. Run a fresh-context/cross-model critique before coding.
3. **Phase 3 (Build):** Implement one slice at a time (in an isolated branch/worktree when parallel). Verify any new external package before adding it (registry/supply-chain check) and commit lockfiles.
4. **Phase 4 (Verify & Commit):** Follow independent Spec-First Red-Green TDD, property-based tests (e.g., `Hypothesis`, `fast-check`, `proptest`, `rapid`), mutation testing (e.g., `Stryker`, `mutmut`, `cargo-mutants`), and runtime/E2E QA (integration or browser/Playwright checks). Never mark a slice `passes: true` without fresh passing Evidence Stop Gate output. Immediately create an atomic `git commit` using Conventional Commits (`<type>(<scope>): <summary>` + descriptive body + `Slice:`/`Spec:`/`Vuln-Id:` trailers) after each passing slice so any regression is cleanly reversible via `git revert <sha>` or `git bisect`.
5. **Phase 5 (Audit & Trace):** Run `gitleaks`, `Semgrep`, and fresh-context security review. Store sanitized vulnerability evidence in `docs/security/` (never raw secrets/exploits), trace every finding with `VULN-YYYY-NNNN` -> symbol/commit -> regression test -> `Vuln-Id:` trailer, and keep PRs <= 300–400 LOC.
6. **Phase 6 (Compound):** Record every escaped bug, confirmed vulnerability, or subtle failure mode in `docs/solutions/` and encode deterministic lint/`Semgrep` rules when possible.
