# Week 3 · When more answers hurt

Run `python3 lab.py` at the repository root. The [fixture](lab.py) contains two fictional organizations, four policies and ten labeled questions. The function assumes a trusted organization supplied by the caller. It models filtering and ranking only. It has no authentication, model calls or live data.

Count distinct words shared with each active, permitted title. Return the unique highest-scoring ID if it meets the threshold. Otherwise defer. The labels assume the operator has confirmed that “refund” alone refers to standard goods. Challenge that assumption before using a similar label in practice.

| Minimum shared words | Returned / all | Correct / returned | Correct / six answerable | Wrong returns on four review cases |
|---|---|---|---|---|
| 2 | 3/10 | 3/3 | 3/6 | 0/4 |
| 1 | 6/10 | 5/6 | 5/6 | 1/4 |

Lowering the threshold recovers “gift” and “refund”. It also routes “refund for subscription” to N1. The word “refund” matches, but the policy only covers standard goods. Both strategies miss “money back”. Neither can establish whether an excerpt actually answers the question.

**Decision** · Keep the strict version as a shadow baseline. Reject the relaxed version for operator display under a zero observed unsupported-return rule. Three correct returns provide little evidence about future risk.

## Your change request

1. Add “cash reimbursement” and “subscription standard refund” as new cases. Agree on labels before running. The second question exposes a weakness even at threshold two.
2. Add a scope check for unsupported product categories before ranking. Try a domain-approved synonym for “money back”. Test “money back on subscriptions” too.
3. Add regression tests in [test_lab.py](test_lab.py). Report changes on the original ten separately. Once you've tuned against a case, move it into the development set.
4. Ask another reviewer for unseen cases across languages, stale revisions and ambiguous requests. Split by ticket family to avoid near duplicates. Resolve disagreements with the policy owner and record why.

[OpenAI's evaluation guide](https://platform.openai.com/docs/guides/evaluation-best-practices) describes task-specific tests and continuous evaluation. In a generative extension, first grade retrieval. Then give the model the correct passage directly. If it still fails, investigate interpretation or prompting. If it succeeds only with that passage, inspect ranking and context assembly.

[Next · Plan a release](operations.md)

[Field guide](field-guide.md) · [Course map](README.md)
