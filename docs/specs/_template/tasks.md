# Vertical Slices (`tasks.md`)

> Each slice cuts end-to-end (schema/state + logic/API + tests) in ~100–300 LOC.
> **WIP=1 rule:** Finish and close one slice (`"status": "done"`, `"passes": true`, audit, atomic commit) before starting the next.
> If blocked by environment/tooling, transition `"status"` to `"blocked"` with `"blocked_reason"` and `"remaining_checks"`—never leave multiple slices dangling in `"in_progress"`.
> Run an interactive clarification gate (e.g., `/grill-me`) before each slice and before each step; add steps, slices, stages, or phases based on responses.
> Log gotchas in `docs/solutions/` and compact/reset context (e.g., `/compact` or a fresh session) every 2–3 slices.

```json
{
  "change_id": "<change-id>",
  "slices": [
    {
      "id": "slice-01",
      "title": "<Vertical tracer-bullet slice>",
      "status": "pending",
      "grilled": false,
      "passes": false,
      "blocked_reason": "",
      "remaining_checks": [],
      "spec_scenarios": ["Scenario 1"],
      "steps": [
        {
          "id": "step-01",
          "title": "<Step description>",
          "status": "pending",
          "grilled": false
        }
      ],
      "audit": {
        "report_path": "docs/specs/<change-id>/audits/slice-01.md",
        "status": "pending",
        "tools_run": [],
        "tools_skipped": {}
      },
      "evidence": ""
    }
  ]
}
```

> Valid `status` values: `"pending"` | `"in_progress"` | `"blocked"` | `"done"`.
