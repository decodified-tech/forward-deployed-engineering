# What happened in the field?

Each account below comes from a participant. The questions and exercises are our own. These reports describe specific systems and periods. They cannot establish what your deployment will achieve.

## Financial advice · Can staff find the right information?

**Reported** · [OpenAI's Morgan Stanley account](https://openai.com/index/morgan-stanley/) describes an internal assistant for financial advisors, evaluation of its responses and adoption by more than 98% of advisor teams at the time of the report. This is a vendor account. Teams and individual advisors are different units.

**Interpretation** · Adoption tells you how widely a tool is used. It cannot establish the accuracy of a particular answer or time saved.

**Try it** · In [lesson 09](09.md), design two independent checks. Did the correct policy appear among the top three results? Did the final answer respect its exceptions? If the first passes and the second fails, inspect the generated claims alongside the actual text supplied to the model.

## Cloud infrastructure · Can an authorized action still cause harm?

**Reported** · [AWS's February 2017 S3 report](https://aws.amazon.com/message/41926/) says an authorized operator following a playbook entered an incorrect command input. More servers than intended were removed in Northern Virginia, affecting other subsystems. AWS describes adding safeguards to the removal tool.

**Interpretation** · Permission to operate a tool and limits on the size of one operation solve different problems.

**Try it** · Adapt [lesson 10](10.md) to a batch of 500 proposed bookings. Set a server-side maximum, display the total and require approval tied to the precise selection. What prevents repeated small calls from exceeding the approved total? Track a cumulative budget across calls.

## Internet infrastructure · How much traffic sees a bad change?

**Reported** · [Cloudflare's July 2019 postmortem](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/) links a widespread outage to excessive CPU consumption from a regular expression in a web application firewall rule. The distribution path allowed a rapid global rollout.

**Interpretation** · Small configuration edits deserve performance checks. A rule can produce the expected result and consume too much computing time.

**Try it** · For [lesson 13](13.md), imagine a new ranking rule doubles CPU use but keeps returning correct documents. Compare the pilot with a control, pause expansion, restore the previous rule and verify CPU and response time recover. Record the evidence in [field notes](templates.md).

[Course map](README.md)
