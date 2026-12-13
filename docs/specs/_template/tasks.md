# Vertical Slices (`tasks.md`)

> Each slice cuts end-to-end (schema/state + logic/API + tests) in ~100–300 LOC.
> Run `/grill-me` before each slice and before each step; add steps, slices, stages, or phases based on responses.
> Mark `"passes": true` only after generating `audits/<slice-id>.md` and passing the Evidence Stop Gate.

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
