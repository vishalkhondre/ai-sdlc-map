---
id: measurement
type: concept
band: assurance
map_box: "Public frameworks: DORA, SRE, SPACE"
title: Measurement
summary: Three public frameworks for measuring software delivery in an AI SDLC (DORA's delivery metrics; Google's service levels and error budgets; and SPACE), what each defines, in what unit where it sets one, and how to use them without inviting gaming.
key_terms: [ai-sdlc, service-level-objective, error-budget, space-framework, export-example, evidence-record]
sources: [dora-metrics, deployverif-sre-book-slo, sre-book-embracing-risk, space-acm-queue, ai-sdlc-kpis-map]
related: [evidence-record, check-results-and-decisions, change-controls-and-standards, deploy, deploy-verification, release, release-readiness, operate, incident-feedback]
review_record: content/reviews/1.7.1-measurement.md
---

## Definition

Measurement, on this map, is the use of published frameworks to show how software delivery performs in
an AI SDLC (the software development lifecycle with AI agents doing part of the work). This page covers
three: DORA's software delivery performance metrics[^dora-metrics]; service levels and error budgets
from Google's site reliability engineering (SRE)[^deployverif-sre-book-slo][^sre-book-embracing-risk];
and the SPACE framework of developer productivity by Nicole Forsgren, Margaret-Anne Storey and
colleagues[^space-acm-queue]. Each framework keeps its own definitions, which the page gives as published.

## Why it matters

A figure means something only against a stated definition: a change fail rate cannot be read until it
is clear which deployments count, and an availability value cannot be read until it is clear which
requests count as successful. DORA, the SRE book and SPACE publish their definitions, so a reader can
check how a figure was produced and set it beside figures that follow the same
definition[^dora-metrics][^deployverif-sre-book-slo][^space-acm-queue].

## How it works

Each framework below is given with what it defines, the unit where it sets one, and its source.

### DORA software delivery performance

DORA (DevOps Research and Assessment) names five metrics in two groups: throughput, how many changes
move through the system over a period, and instability, how well deployments go[^dora-metrics]. DORA
defines them in words; the units are read from that wording.

- **Change lead time** (throughput): Time for a change to go from committed to version control to deployed in production. Unit: time.
- **Deployment frequency** (throughput): Number of deployments over a given period, or the time between deployments. Unit: deployments per period, or time.
- **Failed deployment recovery time** (throughput): Time to recover from a deployment that fails and requires immediate intervention. Unit: time.
- **Change fail rate** (instability): Ratio of deployments that require immediate intervention following a deployment. Unit: ratio.
- **Deployment rework rate** (instability): Ratio of deployments that are unplanned but happen as a result of an incident in production. Unit: ratio.

The site's running example is a feature that lets users export customer records. A deployment of the
export that needs immediate intervention, such as a rollback, counts toward change
fail rate, and the time taken to recover from it is a failed deployment recovery time. DORA advises
improving a team's own performance over time rather than competing with other teams, and applying the
metrics to an application or service[^dora-metrics].

### Google SRE service levels and error budgets

Google's SRE book defines a service level indicator (SLI) as "a carefully defined quantitative measure
of some aspect of the level of service that is provided", with a unit that follows what it measures: latency in
time, error rate as a fraction of requests, throughput in requests per second, availability as the
fraction of well-formed requests that succeed[^deployverif-sre-book-slo]. A service level objective
(SLO) is a target value or range for a service level measured by an SLI, in the SLI's unit; a service
level agreement is a contract with users that includes consequences of meeting or missing the
SLOs[^deployverif-sre-book-slo].

An error budget is what the objective leaves to spend: the difference between the SLO and measured
performance is the unreliability that remains in a period, such as a quarter, in the SLI's
unit[^sre-book-embracing-risk]. When missed objectives use it up, releases are temporarily halted. The
book presents the budget as a common incentive for product development and SRE to balance innovation
against reliability[^sre-book-embracing-risk]. For the export, one SLI could be the fraction of export
requests that complete; the objective is the service owner's to set.

### SPACE developer productivity

SPACE names five dimensions: satisfaction and well-being; performance; activity; communication and
collaboration; and efficiency and flow. It holds that productivity cannot be reduced to a single
dimension or metric, and recommends metrics across at least three dimensions, at least one of them
perceptual, such as survey data, with only anonymised, aggregate results reported at team or group
level[^space-acm-queue]. SPACE sets dimensions, not formulas, so each chosen metric keeps the definition
and unit of its own source.

### Using measures without gaming them

DORA lists setting metrics as a goal among its pitfalls and, citing Goodhart's law, warns that broad
goals, such as a deployment rate every application must reach, make it more likely that teams game the
metrics. It also warns against one metric to rule them all, advising several metrics in some tension
with each other, and against comparing very different applications[^dora-metrics]. SPACE adds that
activity metrics should never be used alone to reward or penalise developers[^space-acm-queue].

### Metric-level detail

Metric-level detail is in the
[AI SDLC Metrics & KPIs Map](https://vishalkhondre.github.io/ai-sdlc-kpis-map/), a separate public
reference by this site's author[^ai-sdlc-kpis-map]. Its matching pages:

- [Frameworks behind the metrics](https://vishalkhondre.github.io/ai-sdlc-kpis-map/frameworks.html),
  on [DORA](https://vishalkhondre.github.io/ai-sdlc-kpis-map/frameworks.html#dora) and
  [SPACE](https://vishalkhondre.github.io/ai-sdlc-kpis-map/frameworks.html#space).
- [Delivery flow](https://vishalkhondre.github.io/ai-sdlc-kpis-map/flow.html), and the pages on
  [change fail rate](https://vishalkhondre.github.io/ai-sdlc-kpis-map/change-failure-rate.html) and
  [failed deployment recovery time](https://vishalkhondre.github.io/ai-sdlc-kpis-map/failed-deployment-recovery-time.html).
- [Developer experience](https://vishalkhondre.github.io/ai-sdlc-kpis-map/dx.html).
- [How to show whether AI is making a difference](https://vishalkhondre.github.io/ai-sdlc-kpis-map/measuring-impact.html).

That map has no page on service level objectives or error budgets; the SRE chapters cited above cover
them.

## Where it sits on the map

The box "Public frameworks: DORA, SRE, SPACE" sits in the assurance band, which covers what
must be provable, in its Measurement column. Its measures read what other boxes produce: deployments
from [Deploy](deploy.html) and [Release](release.html), the running service from
[Operate](operate.html), and the [evidence record](evidence-record.html) each workflow run leaves, with
its [check results and decisions](check-results-and-decisions.html).
[Change controls and standards](change-controls-and-standards.html), in the same band, says what must
happen to a change; measurement shows how delivery performs while those controls hold. The column's
second box, "Metric detail: the Metrics & KPIs Map", opens [Metric-level detail](#metric-level-detail),
which hands off to that separate site.

## Pitfalls

- **A metric set as a goal.** Sign: a value every team must reach by a date[^dora-metrics].
- **One number.** Sign: a report led by a single metric, with no paired measure that would show what its
  improvement costs[^dora-metrics][^space-acm-queue].
- **Individual scores.** Sign: activity counts per person, such as commits, used to judge
  individuals[^space-acm-queue].

## Related

- [Evidence record](evidence-record.html) and
  [Check results and decisions](check-results-and-decisions.html): the records measures draw on.
- [Change controls and standards](change-controls-and-standards.html): the controls delivery runs under.
- [Deploy](deploy.html) and [Deploy verification](deploy-verification.html): deployments, and checks
  against service level objectives after each.
- [Release](release.html) and [Release readiness](release-readiness.html): where change fail rate and
  deployment rework rate inform a release.
- [Operate](operate.html) and [Incident feedback](incident-feedback.html): the running service and its
  incidents.
- Terminology: [Service level objective](glossary.html#service-level-objective),
  [Error budget](glossary.html#error-budget),
  [SPACE framework](glossary.html#space-framework).

## Sources

- Delivery metrics and their pitfalls: DORA's guide by Nathen Harvey[^dora-metrics].
- Service levels and error budgets: Google's *Site Reliability Engineering*, chapters "Service Level
  Objectives"[^deployverif-sre-book-slo] and "Embracing Risk"[^sre-book-embracing-risk].
- Developer productivity: Forsgren, Storey, Maddila, Zimmermann, Houck and Butler, "The SPACE of
  Developer Productivity"[^space-acm-queue].
- Metric-level detail: the AI SDLC Metrics & KPIs Map[^ai-sdlc-kpis-map].
