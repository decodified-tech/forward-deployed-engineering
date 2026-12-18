# Portfolio and interview practice

Build a small web panel around [the lab](lab.py). Keep it local and synthetic. Show the policy excerpt and revision, a review state and an unavailable state. Add a fixture for a delayed response. Prevent a late result from appearing after the operator switches tickets.

## Five-minute demo

| Minute | Show | Question to answer |
|---|---|---|
| 1 | Workflow sketch | Why start with policy lookup? |
| 2 | Same question in two organizations | Where is permission enforced? |
| 3 | Subscription failure | What did the aggregate metric hide? |
| 4 | Timeout and fallback | How does work continue? |
| 5 | Decision memo | What evidence would change the recommendation? |

Label simulated outcomes clearly. Include a reproducible command, a diagram, a failed experiment and a short video or transcript in your portfolio.

## Mock interviews

**Discovery** · The sponsor wants automatic refunds by Friday. Ask a partner to play the sponsor. Uncover approval limits, reversibility and exception frequency. Propose a Friday deliverable and name a decision that remains with the customer.

**Coding** · Implement the revision-aware importer from [engineering](engineering.md). Test a duplicate, a deletion followed by an older update and two organizations sharing an ID. Explain where the update must be atomic under concurrent delivery.

**System design** · The service receives 20 requests per second with an average service time of 1.5 seconds. Under steady conditions expect about 30 requests in flight on average. Explain why this doesn't size the system for bursts. Sketch bounded queues, deadlines, load shedding and manual fallback.

**Product feedback** · Three customers ask for custom prompts to exclude retired policies. Write a product issue describing a shared freshness requirement. Include a minimal reproduction, expected behavior, affected scope and an acceptance test.

## Self-review

Score each exercise 0 for missing, 1 for an explanation and 2 for a demonstrated result with evidence. Rework the weakest exercise. A high total cannot compensate for a permissions failure. This rubric is for practice and predicts no employer's hiring decision.

[Back to the field guide](field-guide.md) · [Course map](README.md)
