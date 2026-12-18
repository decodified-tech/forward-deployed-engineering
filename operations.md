# Week 4 · Decide whether to expand

The lab alone does not justify a live pilot. The following is a proposed plan after an independent review of permissions, data handling and representative cases.

## Release sequence

1. **Shadow** · Run on approved traffic without showing outputs. Verify that the manual path remains independent. Log request ID, version, outcome, timing and error class. Restrict log access and set a deletion date. Avoid raw ticket bodies.
2. **Limited pilot** · Assign a small eligible group to the panel and retain a comparable control. Randomize by operator if learning carries across tickets. Analyze at the assignment level and check queue mix. Define sample size and observation window with an analyst before launch.
3. **Expand or stop** · Compare active handling time, seven-day reopens, adoption and unsupported answers. Review uncertainty and missing data. Wait for complete follow-up. [Google's canary release chapter](https://sre.google/workbook/canarying-releases/) explains how limited exposure and comparison with a control help detect regressions.

## Illustrative decision memo

Suppose median handling falls from 240 to 204 seconds, a 15% reduction. Reopens rise from 20/500 to 30/500, or 4% to 6%. The pilot exceeds an agreed limit of one percentage point of observed increase. **Pause expansion.** Inspect reopened cases with operators. The difference triggers the operational rule but does not establish causation.

For budgeting, suppose 1,000 requests cost $20 in inference, $10 in infrastructure and 100 reviews at two minutes each at $30/hour. Total incremental cost is $130. At 650 verified resolutions that's $0.20 per resolution. Include retries and failed calls. To estimate labor savings, compare total minutes across comparable volumes. Multiplying the median improvement by volume can misstate savings.

## Rollback drill

**Trigger** · An operator sees a policy from another organization. Treat one confirmed event as an incident.

- On-call disables the panel and background processing, blocks affected cache reads and confirms manual lookup works.
- Security preserves restricted audit evidence, scopes affected requests and coordinates required notifications with the customer owner.
- Engineering reproduces with synthetic tenants, repairs the authorization path and tests source links, caches and revoked access.
- The service owner verifies that exposure has stopped and obtains security sign-off before a new shadow run.

Practice with a simulated event. Record detection time, time to disable and proof of recovery. Have a second engineer repeat the procedure unaided.

[Finish · Present your work](practice.md)

[Field guide](field-guide.md) · [Course map](README.md)
