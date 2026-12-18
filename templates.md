# Field notes to copy

Use one copy per pilot. Keep sensitive evidence in an approved system and reference it by ID.

## Pilot agreement

- Operator, sponsor, technical owner and stop authority —
- Observed bottleneck and evidence that would disprove it —
- Eligible unit, exclusions and baseline period —
- Primary metric, denominator and minimum worthwhile change —
- Harm metric, stop threshold and review date —
- Allowed data, retention, prohibited actions and manual fallback —

## Decision record

| Candidate | Failure it addresses | Evidence | Cost per verified outcome | Remaining risk |
|---|---|---|---|---|
| Current workflow | | | | |
| Simplest change | | | | |
| Model-assisted change | | | | |

Record the choice, rejected option, owner and condition for revisiting.

## Evaluation record

```csv
case_id,split,scope,question,expected_id,expected_revision,review_reason,actual_id,version,reviewer,verdict
001,dev,north,refund for subscription,,,unsupported category,N1,loose-v1,example,fail
```

## Handoff checklist

- [ ] Operator demonstrates the fallback on a missing result.
- [ ] Security owner verifies data scope, log access and deletion.
- [ ] On-call records the disable command or flag location and recovery check.
- [ ] Analyst reports sample sizes, incomplete observations and guardrail results.
- [ ] Sponsor records expand, pause or retire and the next review date.
- [ ] Product team receives a reproducible issue with customer-specific details removed.

[Back to the field guide](field-guide.md) · [Course map](README.md)
