# Two AI projects you can run offline

[Set up Python](START-HERE.md), then run `python3 ai.py` and `python3 -m unittest test_ai -v`. Open [the implementation](ai.py) beside [the tests](test_ai.py). All examples are synthetic. Neither project sends data anywhere.

## 1 · Train a ticket router

A support desk has two queues. Count each word in examples from each queue. For a new message, ask which queue makes the observed words more likely. This is a multinomial naive Bayes classifier. It assumes the words are independent given the queue and uses equal starting odds.

**Trace one prediction.** Both queues contain seven training tokens. “Invoice” occurs twice in billing and zero times in shipping. Adding one to each count avoids a probability of zero. Since the denominators match, invoice alone favors billing by 3 to 1. The implementation adds logarithms to combine evidence without multiplying many tiny numbers.

**Break it.** “Not charged” routes to billing because the model ignores unfamiliar words and word order. Write six new messages before editing the training examples. Label them yourself, add a third queue and report correct, wrong and deferred counts on those six. Keep a second set for final evaluation.

## 2 · Search a catalog without mixing variants

The search function converts descriptions into vectors. Term frequency counts occurrences. Inverse document frequency gives rarer words more weight. “Pack” appears everywhere so its weight is log(3/3) = 0. Normalize vectors to length one and take their dot product to compare direction.

**Predict first.** “Rain cover” finds 30L. Restrict the same query to 20L and the result is empty. Absence of matching text means insufficient evidence. Never promise that a feature is present or absent based on an empty result.

**Break it.** Ask for “waterproof protection”. Record the miss. Add an approved synonym and retest the variant filter. Compare the top result for five unseen queries and include one ambiguous request. A relevance filter cannot enforce access control. Use [authorization checks](12.md) separately.

[Project briefs](projects.md) · [Course map](README.md)
