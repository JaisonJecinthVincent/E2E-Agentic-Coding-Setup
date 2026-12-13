# Security Evidence & Vulnerability Traceability (`docs/security/`)

## Two-Tier Storage Model
- **Tier 1 (This directory, Git-tracked & sanitized):**
  - `findings-ledger.json` — canonical finding lifecycle (`open` -> `triaged` -> `in_progress` -> `verified_fixed` | `accepted_risk` | `false_positive` -> `closed`), `VULN-YYYY-NNNN` ID, symbol/AST anchor, `introduced_in_sha` -> `fixed_in_sha`, regression test path (`tests/security/`), and immutable Tier-2 artifact URI + SHA-256 digest.
  - `baseline.json` — milestone security audit baseline.
  - `waivers.json` — `CODEOWNERS`-approved, time-bound waivers (`accepted_risk` / `false_positive` with `fp-check` rationale and `expires_at`).
  - `VULN-YYYY-NNNN.md` — sanitized summary, `source -> sink` trace, and reproduction steps (**never** commit raw secrets, customer PII, or weaponized exploit payloads).
- **Tier 2 (Access-Controlled / Immutable):** Full SARIF (`*.sarif.json`), raw scanner logs, captures, and unredacted PoCs stored in GitHub Code Scanning, restricted CI artifacts, or private GHSAs.
