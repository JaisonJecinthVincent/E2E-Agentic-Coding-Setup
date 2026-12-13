# Change Specifications (`docs/specs/`)

For every Spec-Lane change (new feature, migration, cross-module/cross-service workflow), copy `_template/` into `docs/specs/<change-id>/` and complete:
1. `proposal.md` — motivation, architectural impact, scope, non-goals, rollout/migration plan
2. `spec.md` — formal `WHEN / THEN` behavioral scenarios, contracts, and invariants
3. `tasks.md` — atomic vertical tracer-bullet slices (~100–300 LOC each) with `"steps"`, `"grilled"` state, `"passes": false`, and `"audit"` tracking; expand steps/slices after each `/grill-me` gate
4. `audits/<slice-id>.md` — end-of-slice audit (from `_template/audit.md`) generated using only the tools and skills necessary for that slice
