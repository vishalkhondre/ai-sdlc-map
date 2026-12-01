---
id: cadence-and-demo
type: concept
band: enablement
map_box: "Planning-cycle cadence, integrated demo, Inspect & Adapt"
title: Cadence and the integrated demo
summary: What cadence and synchronisation mean in SAFe, how the Scrum Guide and the Kanban Guide treat the rhythm of work, how a team's Sprint Review differs from SAFe's System Demo, and what the sources leave to each organisation about how often a checkpoint above team level runs.
key_terms: [ai-sdlc, planning-interval, pi-planning, system-demo, inspect-and-adapt, definition-of-done]
sources: [safe-cadence-synchronize, safe-framework, safe-iterations, safe-pi-planning, safe-system-demo, safe-glossary, safe-inspect-and-adapt, safe-team-kanban, scrum-guide-2020, kanban-guide-2025, oasis-soa-rm]
related: [inspect-and-adapt, safe-reference-model, lifecycle-levels, release-readiness, definition-of-ready-and-done, scrum-and-kanban-teams]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Cadence is the regular rhythm on which delivery work is planned, shown and reviewed. The Scaled
Agile Framework (SAFe), published by Scaled Agile, Inc., defines it as "a rhythmic pattern of events
that provides the steady heartbeat of the development process", and pairs it with synchronisation,
which "allows multiple solution perspectives to be understood, resolved, and integrated at the same
time".[^safe-cadence-synchronize] Two kinds of review event sit on that rhythm. At team level, the
2020 Scrum Guide by Ken Schwaber and Jeff Sutherland names the Sprint Review, whose purpose "is to
inspect the outcome of the Sprint and determine future adaptations".[^scrum-guide-2020] Across
teams, SAFe names the System Demo, which "provides stakeholders an integrated view of new features
for the most recent iteration delivered by all the teams on the ART", the ART being SAFe's train of
Agile teams.[^safe-system-demo] This site's map uses "integrated demo" as the generic label for an
event of the second kind. Each event name here is credited to the framework that publishes it, and
the page uses those names in an AI SDLC (the software development lifecycle with AI agents doing
part of the work) without changing their meaning.

## Why it matters

SAFe states the case for cadence directly. "The combination of cadence and synchronization helps
Agile teams proceed confidently despite the inherent uncertainty", and cadence "makes routine
everything that can be routine".[^safe-cadence-synchronize] SAFe adds that cadence-based planning
"limits variability to a single interval". Its principle page opens with a line from Don Reinertsen's
*The Principles of Product Development Flow*, "Cadence and synchronization limit the accumulation of
variance", and credits Reinertsen's principles of product development flow with
explaining why cadence and synchronisation matter.[^safe-cadence-synchronize] This page credits Reinertsen as SAFe quotes him and does not
cite the book itself.

The Scrum Guide gives its own reason in one phrase: Sprints are "fixed length events of one month or
less to create consistency".[^scrum-guide-2020]

A review event on a fixed rhythm gives stakeholders a regular point at which to look at working
results and respond to them. SAFe says the System Demo "provides an objective measure of progress
toward PI Objectives" and is an opportunity for feedback.[^safe-system-demo]

None of the sources cited here addresses AI agents, and no public source found for this page states
how agents change cadence or review events. The page therefore reports each event as its publisher
describes it.

## How it works

### Cadence

SAFe sets out cadence as one of its Lean-Agile principles, titled "Apply cadence, synchronize with
cross-domain planning". Planning across domains at regular intervals, "for example, PI Planning in
SAFe", lets business and technical aspects be evaluated together.[^safe-cadence-synchronize][^safe-pi-planning]
Two timeboxes carry SAFe's rhythm. The Planning Interval (PI) is SAFe's cadence-based timebox in which a
train of teams delivers value to customers in line with PI Objectives.[^safe-framework] The iteration is "a standard,
fixed-duration timebox during which Agile Teams and ARTs individually and collectively deliver
incremental customer value while working towards the PI objectives", and "All teams on the ART
synchronize to the same iteration and PI cadence."[^safe-iterations]

SAFe is explicit that its lengths are a starting point. It says "a PI lasting between 8 and 12 weeks
is a good starting point", and that "This pattern is a suggestion rather than a strict rule, and
there isn't a set number of iterations for a PI."[^safe-framework] It describes the typical case as
"four two-week development iterations, followed by one Innovation and Planning
iteration".[^safe-iterations] The events SAFe holds within a PI, and the pages of this site that each
one lines up with, are set out in the table of
[how SAFe's events line up with this site](safe-reference-model.html#events-and-cadence).

In the Scrum Guide the rhythm is the Sprint. Sprints are "fixed length events of one month or less",
and "A new Sprint starts immediately after the conclusion of the previous Sprint."[^scrum-guide-2020]
The Guide sets an upper bound only. The Sprint is the container for the Guide's other events,
including the Sprint Review and the Sprint Retrospective.[^scrum-guide-2020]

The Kanban Guide by John Coleman and Daniel Vacanti fixes no cadence. It describes reviewing the
active items regularly as "a common practice" for Kanban system members, and says "This review can
occur continuously, at regular intervals, or through a combination of both." Reviewing the system's
Definition of Workflow, its members' explicit shared statement of how work flows, "from time to time"
is also a common practice, but "There is no requirement, however, to wait for a formal meeting at a
regular cadence to make these changes."[^kanban-guide-2025] SAFe takes a different line for its own
teams: SAFe Team Kanban teams "operate within the ART iteration cadence".[^safe-team-kanban] That is
SAFe's choice for teams on a train, not a requirement of the Kanban Guide.

### Demo

The Scrum Guide describes the Sprint Review in its own terms. "The Scrum Team presents the results of
their work to key stakeholders and progress toward the Product Goal is discussed." The event "is
timeboxed to a maximum of four hours for a one-month Sprint", and
"The Sprint Review is a working session and the Scrum Team should avoid limiting it to a
presentation."[^scrum-guide-2020] Two further statements in the Guide shape what the event is for.
Work that does not meet the Definition of Done cannot be released or even presented at the Sprint
Review, which ties the review to the team's quality bar (see
[Definition of Done](definition-of-ready-and-done.html#definition-of-done)). An Increment may be
delivered to stakeholders before the end of the Sprint, and the Sprint Review "should never be
considered a gate to releasing value".[^scrum-guide-2020]

SAFe's System Demo works across a whole train. "System Demos occur on a cadence at the end of each
Iteration." The event is led by SAFe's Release Train Engineer (the RTE) and "attended by business
owners, key stakeholders, and often customers", and the Agile Teams demonstrate features "from a
production-like environment".[^safe-system-demo] SAFe states the difference from a team's own review
in its own words: the System Demo "contrasts with team-specific Iteration Reviews by involving all
ART members and stakeholders".[^safe-system-demo] SAFe's glossary defines the Iteration Review as "a
regular SAFe Scrum event where the team inspects the iteration increment, assesses progress, and
adjusts the team backlog".[^safe-glossary] The Iteration Review is SAFe's term, and this page treats
it as the same event as the Scrum Guide's Sprint Review only as far as each source's own description
goes.

On this site the System Demo lines up only loosely with the release decision, which also brings the
results of several changes together; that decision and its evidence are described on
[Release readiness](release-readiness.html).

### How often the checkpoint runs

The site's page on the train-level checkpoint, [Inspect and Adapt](inspect-and-adapt.html), leaves
two questions to this page: how often the checkpoint runs, and how it fits team cadences. The
sources answer in part. SAFe holds Inspect and Adapt "at the end of each PI", and the first of its
parts is the PI System Demo.[^safe-inspect-and-adapt] SAFe gives the PI length as a starting point
and its pattern as a suggestion.[^safe-framework] The Scrum Guide's nearest event, the Sprint
Retrospective, works at team level, inside every Sprint, and exists "to plan ways to increase quality
and effectiveness".[^scrum-guide-2020] The Kanban Guide lets review run continuously, at regular
intervals or both.[^kanban-guide-2025] Read together, the three sources set no calendar for a
checkpoint above team level beyond SAFe's starting point, so the choice is the organisation's.

On fitting team cadences, SAFe's answer is synchronisation: every team on a train shares one
iteration and PI cadence,[^safe-iterations] SAFe Team Kanban teams included,[^safe-team-kanban] so the
end of a PI is also the end of every team's iteration. As recommended practice, this site places a
checkpoint above team level at the end of a planning cycle and directly after the integrated demo,
so that it reviews what the demo has just shown. SAFe orders its own Inspect and Adapt the same way,
with the PI System Demo as its first part;[^safe-inspect-and-adapt] no public source states the
placement as general practice beyond SAFe. What the checkpoint inspects, who decides and
what it may change are on the [checkpoint's own page](inspect-and-adapt.html).

## Where it sits on the map

The box "Planning-cycle cadence, integrated demo, Inspect & Adapt" sits in the enablement band, which
holds the tools, people and the operating model that agent-assisted delivery relies on, under its
operating model. The box opens this page, which covers [Cadence](#cadence) and [Demo](#demo);
Inspect & Adapt has its own page in the lifecycle band,
[Inspect and Adapt](inspect-and-adapt.html). The lifecycle band draws the same rhythm at the
train level, where a planning cycle and an integrated demo appear (see
[Train](lifecycle-levels.html#train)), and draws the Inspect & Adapt line beneath the phase spine. On
the other side, the release decision that the demo lines up with loosely is
[Release readiness](release-readiness.html), and the team's quality bar that decides what may be
shown is the [Definition of Done](definition-of-ready-and-done.html#definition-of-done).

## Pitfalls

- **SAFe's lengths treated as fixed.** SAFe calls a PI of 8 to 12 weeks a good starting point and its
  pattern of iterations a suggestion, and calls four two-week iterations typical.[^safe-framework][^safe-iterations]
  Sign: a planning-cycle or iteration length defended as "what SAFe requires".
- **The Sprint Review used as a release gate.** The Scrum Guide says the Sprint Review "should never
  be considered a gate to releasing value", and that an Increment may be delivered before the end of
  the Sprint.[^scrum-guide-2020] Sign: finished, releasable work waits for the next review before it
  ships, or the review is reduced to a presentation the Guide says it should not be.
- **An integrated demo that is not integrated.** SAFe defines the System Demo as an integrated view
  of new features delivered by all the teams on the train.[^safe-system-demo] Sign: the demo is a
  series of separate team showings, each from its own environment, with no view of the features
  working together.

## Related

- [Inspect and Adapt](inspect-and-adapt.html): the checkpoint this page's timing question serves,
  what it inspects and what it may change.
- [SAFe reference model](safe-reference-model.html#events-and-cadence): SAFe's
  events set against the pages of this site, a reference model in OASIS's sense[^oasis-soa-rm].
- [Lifecycle levels: portfolio, train and team](lifecycle-levels.html): the three levels at which planning cycles,
  iterations and demos sit.
- [Release readiness](release-readiness.html): the release decision the integrated demo lines up with
  loosely.
- [Definition of Ready and Definition of Done](definition-of-ready-and-done.html): the quality bar that decides what
  a review may show.
- [Scrum and Kanban teams on a train](scrum-and-kanban-teams.html): the teams whose iterations and
  flow of work the cadence spans.
- Terminology: [Planning Interval](glossary.html#planning-interval),
  [System Demo](glossary.html#system-demo) and [Inspect and Adapt](glossary.html#inspect-and-adapt).

## Sources

- Cadence and synchronisation, and Don Reinertsen's line as SAFe quotes it: SAFe's principle "Apply
  cadence, synchronize with cross-domain planning"[^safe-cadence-synchronize].
- SAFe's timeboxes and events: the Planning Interval[^safe-framework], Iterations[^safe-iterations],
  PI Planning[^safe-pi-planning], System Demo[^safe-system-demo], Inspect and
  Adapt[^safe-inspect-and-adapt], SAFe Team Kanban[^safe-team-kanban] and the SAFe
  Glossary[^safe-glossary], all from Scaled Agile, Inc.
- The Sprint, the Sprint Review, the Sprint Retrospective and the Definition of Done: the 2020 Scrum
  Guide by Ken Schwaber and Jeff Sutherland[^scrum-guide-2020].
- Cadence in a Kanban system: the Kanban Guide by John Coleman and Daniel Vacanti[^kanban-guide-2025].
- This site's recommended practice, which no public source states as general practice: holding a checkpoint above team
  level at the end of a planning cycle, directly after the integrated demo.
