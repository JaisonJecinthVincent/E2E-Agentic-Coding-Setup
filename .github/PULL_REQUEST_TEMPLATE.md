## Summary
- **Change Spec:** `docs/specs/<change-id>/spec.md`
- **Vertical Slice:** `slice-XX` (`<= 300-400 LOC`)

## Verification Evidence (Phase 4)
- [ ] Independent Red-Green TDD passing on `spec.md` `WHEN / THEN` scenarios
- [ ] Property-based / mutation checks passing on critical modules
- [ ] Fresh terminal output / runtime QA verified

## Security & Traceability (Phase 5)
- [ ] `gitleaks` & `Semgrep` clean
- [ ] Fresh-context security & code review completed
- [ ] Any vulnerability fix or waiver traced in `docs/security/findings-ledger.json`
- **Trailers (if addressing a finding):**
  - `Vuln-Id: VULN-YYYY-NNNN`
  - `Evidence-Ref: <Tier-2 URI / SHA-256>`
