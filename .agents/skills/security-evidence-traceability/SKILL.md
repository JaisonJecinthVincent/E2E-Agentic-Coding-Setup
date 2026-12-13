---
name: security-evidence-traceability
description: >-
  Executes Phase 5-6 security auditing, two-tier vulnerability evidence storage
  in docs/security/, end-to-end VULN-YYYY-NNNN traceability, and docs/solutions/
  compounding. Use during pre-push security checks, milestone audits, or vulnerability fixes.
---

# Security Evidence & Traceability Playbook

## Two-Tier Evidence Storage
- **Tier 1 (`docs/security/`, Git-tracked & sanitized):**
  - `docs/security/findings-ledger.json` — canonical state (`open` -> `triaged` -> `in_progress` -> `verified_fixed` | `accepted_risk` | `false_positive` -> `closed`), `VULN-YYYY-NNNN` ID, CWE, `introduced_in_sha`, `fixed_in_sha`, symbol/fingerprint, regression test path, and Tier-2 artifact URI + SHA-256 digest.
  - `docs/security/VULN-YYYY-NNNN.md` — sanitized summary, `source -> sink` trace, and reproduction steps (**never** commit live secrets, PII, or weaponized exploit payloads).
  - `docs/security/waivers.json` — `CODEOWNERS`-approved, time-bound waivers/false-positives (`fp-check` rationale + `expires_at`).
- **Tier 2 (Immutable / Access-Controlled):** Full SARIF (`*.sarif.json`), raw scanner logs, captures, and unredacted PoCs stored in GitHub Code Scanning, restricted CI artifacts, or private GHSAs.

## Traceability Steps
1. Run `gitleaks`, `Semgrep`, and fresh-context review (`differential-review`, `insecure-defaults`, `supply-chain-risk-auditor`).
2. Assign `VULN-YYYY-NNNN`, locate symbol & `introduced_in_sha` via `git blame`/`git bisect`, and log in `docs/security/findings-ledger.json`.
3. Write a failing security regression test in `tests/security/` reproducing the flaw, fix it, verify green, and include `Vuln-Id: VULN-YYYY-NNNN` and `Evidence-Ref:` trailers in the commit/PR.
4. Add a custom `Semgrep` rule (with `VULN-YYYY-NNNN` metadata) and record the root cause and fix pattern in `docs/solutions/`.
