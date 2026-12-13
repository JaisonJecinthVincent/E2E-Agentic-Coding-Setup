# Vertical Slices (`tasks.md`)

> Each slice cuts end-to-end (schema/state + logic/API + tests) in ~100–300 LOC.
> Mark `"passes": true` only after passing the Phase 4 Evidence Stop Gate.

```json
{
  "change_id": "<change-id>",
  "slices": [
    {
      "id": "slice-01",
      "title": "<Vertical tracer-bullet slice>",
      "status": "pending",
      "passes": false,
      "spec_scenarios": ["Scenario 1"],
      "evidence": ""
    }
  ]
}
```
