## Summary
- **Change Spec:** `docs/specs/<change-id>/spec.md`
- **Vertical Slice:** `slice-XX` (`<= 300-400 LOC`)
- **Slice Audit:** `docs/specs/<change-id>/audits/slice-XX.md`

## Verification Evidence (Phase 4)
- [ ] Pre-slice & pre-step clarification alignment completed
- [ ] Independent Red-Green TDD passing on `spec.md` `WHEN / THEN` scenarios
- [ ] Applicable property-based / mutation / runtime checks passing per slice audit
- [ ] Fresh terminal output verified

## Security & Traceability (Phase 5)
- [ ] Applicable `gitleaks`, `Semgrep`, and fresh-context security & code review completed (or documented as N/A in slice audit)
- [ ] Any vulnerability fix or waiver traced in `docs/security/findings-ledger.json`
- **Trailers (if addressing a finding):**
  - `Vuln-Id: VULN-YYYY-NNNN`
  - `Evidence-Ref: <Tier-2 URI / SHA-256>`
