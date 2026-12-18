# Ten projects you can build locally

[Run two complete examples · Ticket routing and catalog search](ai.md)

These are project briefs. Start with made-up data. Record your input, expected output, one failed test and the change that fixed it. Each checkpoint is an example acceptance test.

| Project | Build | Check before moving on |
|---|---|---|
| 1 · Expense report | Read a CSV with Python's csv module and sum integer cents by category | A 200-cent meal and a 50-cent credit total 150. Flag a blank amount. |
| 2 · Ticket database | Extend [the workshop](workshop.py) with a ticket that has zero events | A left join keeps that ticket. Count event IDs to show zero. |
| 3 · Weather page | Render three saved JSON responses from [03](03.md) in a local HTML page | A valid zero and an unavailable reading look different. |
| 4 · Ticket classifier | Label 20 fictional messages and implement keyword routing | Compare against always predicting the largest class. Report precision for billing. |
| 5 · Search | Add a synonym to [the lab](lab.md) | Measure changes on both answerable and unsupported questions. |
| 6 · Knowledge assistant | Show a source excerpt with revision and draft an answer manually as a stand-in for a model | A reviewer traces every claim to the right excerpt. |
| 7 · CRM sync | Replay invoice updates into SQLite | Duplicates, delayed updates and a restart preserve the latest revision. |
| 8 · Invoice intake | Draw three invoices. Transcribe each into JSON and check totals against line items | A mismatched currency or uncertain digit goes to review. |
| 9 · Support panel | Build [the portfolio demo](practice.md) with two fictional organizations | Changing tickets never displays the previous result. |
| 10 · Deployment rehearsal | Complete [the capstone](17.md) with a second person operating the system | They disable the feature, prove recovery and explain the decision. |

**Stretch project** · Replace a manual stand-in with a local model. Preserve the baseline, report hardware and latency and rerun identical cases. Keep simulated outputs labeled separately from model results.

[Course map](README.md)
