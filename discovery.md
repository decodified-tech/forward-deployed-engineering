# Week 1 · Turn a request into a testable pilot

Ask an operator to replay the last difficult refund using a redacted example. Mark each handoff and wait. Ask what happens when the policy is missing, who can approve exceptions and where corrections get recorded. Repeat with a different shift. A manager's estimate and a timed observation answer different questions.

## Worked brief

| Question | Illustrative agreement |
|---|---|
| Who decides? | Support lead owns the pilot. Agents retain refund authority under existing controls. |
| Where is the delay? | Hypothesis — switching between the ticket and policy portal. Time that step separately. |
| What ships? | A panel showing one approved excerpt, revision and source link, or a manual lookup button. |
| What's excluded? | No customer messages, payment actions or exception decisions. |
| What changes our mind? | If waiting for manager approval dominates elapsed time, investigate routing before building search. |

## Establish the denominator

Assume PostgreSQL and one row per ticket. Freeze eligibility at intake. Measure total active handling seconds including rework over seven days. Run after the last ticket has had seven days of follow-up. Use UTC boundaries and pass the cohort start as parameter $1.

```sql
SELECT queue, count(*) AS eligible,
       count(active_seconds_7d) AS timed,
       percentile_cont(0.5) WITHIN GROUP
         (ORDER BY active_seconds_7d) AS median_seconds,
       count(*) FILTER (WHERE reopened_7d IS TRUE) AS reopened,
       count(reopened_7d) AS known_outcomes
FROM tickets
WHERE eligible_at_intake
  AND opened_at >= $1::timestamptz
  AND opened_at < $1::timestamptz + interval '168 hours'
GROUP BY queue;
```

Check uniqueness of ticket IDs before aggregating. If joining events, aggregate them per ticket first. Report missing times and unknown outcomes separately. A faster median can reflect missing slow tickets. Compare like queues and languages, including tickets where the panel went unused.

**Exercise** · Of 200 eligible tickets, 150 have timings and 110 used the panel. Timing completeness is 75% and adoption is 55%. You cannot infer the fraction of timed tickets using the panel without the overlap. Add an event key to measure it.

[Next · Build the smallest useful system](engineering.md)

[Field guide](field-guide.md) · [Course map](README.md)
