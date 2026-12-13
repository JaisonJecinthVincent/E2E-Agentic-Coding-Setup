# Slice Audit: `<slice-id>` (`<change-id>`)

- **Date:** `<YYYY-MM-DD>`
- **Spec Scenarios Covered:** `<Scenario 1, ...>`
- **Diff Summary:** `<Files / modules changed and approximate LOC>`
- **Result:** `PASS` | `BLOCKED` | `FAIL`

## Applicability Assessment (Tools & Skills Run Only If Necessary)

| Tool / Skill | Necessary? | Outcome | Reason / Evidence |
| :--- | :--- | :--- | :--- |
| `spec-and-slicing` (pre-slice & pre-step clarification) | Yes / No | Passed / Skipped | `<Pre-slice & pre-step decisions logged>` |
| Unit / Integration Tests & Lint/Typecheck | Yes / No | Passed / Blocked / Skipped | `<Command + summary or blocked/not-applicable reason>` |
| `domain-invariants` | Yes / No | Passed / Blocked / Skipped | `<Invariants checked or not applicable reason>` |
| Property-Based Testing | Yes / No | Passed / Blocked / Skipped | `<Tool + properties verified or blocked/not-applicable reason>` |
| Mutation Testing | Yes / No | Passed / Blocked / Skipped | `<Tool + score/mutants or blocked/not-applicable reason>` |
| Runtime / E2E QA (Browser / Playwright / Live Stack) | Yes / No | Passed / Blocked / Skipped | `<Checks run or blocked/not-applicable reason>` |
| `security-evidence-traceability` (`gitleaks` / `Semgrep` / Review) | Yes / No | Passed / Blocked / Skipped | `<Scans/review run or blocked/not-applicable reason>` |

## Blocked / Deferred Checks & Pending Reminders
- **Remaining checks to close this slice:** `<None, or list exact blocked commands/tests and blocker>`
- **Other unclosed slices in `tasks.md`:** `<None, or list slice IDs and why they remain open>`

## Findings, Gotchas & Context Hygiene
- **Findings / `VULN-YYYY-NNNN`:** `<None, or IDs + links>`
- **Logged to `docs/solutions/`:** `<None, or link to entry>`
- **Compaction checkpoint (every 2–3 slices):** `<Not yet due | Recommended / Completed>`
