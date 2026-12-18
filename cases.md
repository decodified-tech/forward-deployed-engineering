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

## Healthcare · Who handles an unreadable image?

**Study** · A [prospective cohort study in Thailand](https://research.google/pubs/real-time-diabetic-retinopathy-screening-by-deep-learning-in-a-multisite-national-screening-programme-a-prospective-interventional-cohort-study/) evaluated retinal screening with deep learning at nine primary care sites. Eligibility required a photograph of at least one eye. That matters when interpreting results for an entire waiting room.

**Decision exercise** · A fictional clinic schedules 100 visits. Eight yield no usable photo and 90 of the remaining 92 receive a result. Report both 90/92 among usable visits and 90/100 across all scheduled visits. A workflow owner should account for the ten unresolved visits separately. Neither fraction measures diagnostic accuracy. See [denominators](05.md).

## Finance · When a single request multiplies

**Regulator finding** · The [US SEC account of Knight Capital](https://www.sec.gov/newsroom/press-releases/2013-222) describes a faulty software deployment in 2012. The router sent more than four million orders while attempting to fill 212 customer orders. The incident predates current AI agents.

**Decision exercise** · An assistant may retry a booking three times. A per-call price limit still allows three purchases. Test one durable operation ID across all attempts and enforce a cumulative spending limit at the service. If the result is unknown, reconcile before issuing another write. See [event replay](11.md).

## Retail · Which product does a claim describe?

**Company account** · [Amazon's introduction of Rufus](https://www.aboutamazon.com/news/retail/amazon-rufus) describes a shopping assistant trained on catalog and web information, initially tested with a subset of mobile customers. The launch announcement describes intended capabilities. It supplies no independent accuracy benchmark.

**Decision exercise** · Two fictional backpacks share a name. Only the 30 L version has a rain cover. Ask whether the 20 L version includes one. Check that the retrieved item ID matches the selected variant before grading the answer. Track wrong-variant claims separately from missing details. Try [the search lab](ai.md).

## Manufacturing · Where should automation stop?

**Company account** · [BMW's Regensburg report](https://www.press.bmwgroup.com/global/article/detail/T0411621EN/automated-surface-processing-at-bmw-group-plant-regensburg-%E2%80%93-trio-of-digital-paint-shop-processes) describes robots sanding and polishing vehicle surfaces under camera observation. Processing is adapted to the individual vehicle.

**Decision exercise** · A simulated inspection flags a mark near a panel edge. A second reading disagrees. Route uncertain locations to inspection and record the part ID, image revision and disposition. Compare both missed defects and unnecessary rework across panel types. A faster cycle can conceal increased rework. Practice a [stop rule](13.md).

[Course map](README.md)
