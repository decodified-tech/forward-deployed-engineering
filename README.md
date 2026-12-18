# Forward Deployed Engineering
### A field guide for AI deployments

A support director asks for an AI agent to issue refunds. The operators spend most of their time finding the right policy. What should you ship first?

Work through that decision from the first customer meeting to a rollback drill. You'll build a read-only policy lookup, measure where it fails, and decide whether a language model earns its place.

**Who this is for** · Software engineers moving into customer-facing AI work. You'll need basic Python, SQL, Git and HTTP. The lab runs offline with Python 3.10+ and synthetic data.

## Start in two commands

```sh
python3 lab.py
python3 -m unittest -v
```

Two retrieval strategies see the same cases. One answers more questions and makes a dangerous mistake. Find it before reading the [walkthrough](lab.md).

## What does an FDE own?

A forward deployed engineer works alongside customers to understand a workflow, build software in their environment and help people adopt it. A second output is evidence the product team can reuse. [OpenAI's Dublin role](https://openai.com/careers/forward-deployed-engineer-dublin-dublin-ireland/) explicitly includes discovery, scoping, design, implementation, rollout and product feedback. That's one AI-focused example. Ask each employer who owns sales demos, production support, travel and long-term maintenance.

## Suggested four-week roadmap

| Week | Work with | Deliver | Ready to move on when |
|---|---|---|---|
| 1 · [Discover](discovery.md) | Operator and sponsor | Pilot brief and baseline query | Both can name a reason to stop |
| 2 · [Build](engineering.md) | Platform and security leads | Data contract and working lookup | A revoked policy disappears from results |
| 3 · [Evaluate](lab.md) | Domain reviewer | Error analysis and release decision | You can explain every wrong answer and abstention |
| 4 · [Deploy](operations.md) | On-call engineer and manager | Runbook and decision memo | Someone else can disable the feature and verify recovery |

Use the [copyable field notes](templates.md) throughout. Finish with the [portfolio and interview exercises](practice.md). Experienced engineers can start with the lab and use the table as a gap assessment.

## Evidence and scope

Linked sources support the specific practices beside them. The schedule, customer story, policies, prices and thresholds are teaching examples. No customer results or hiring guarantees are implied.

Inspired by [Amit Shekhar's Forward Deployed Engineer Roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap). This independent guide uses an original case and exercises.

**Contributing** · For a factual change, link a primary source and identify the claim it supports. For a lab change, include a synthetic regression case, rerun both commands and update the walkthrough. Keep customer records and credentials out of contributions.
