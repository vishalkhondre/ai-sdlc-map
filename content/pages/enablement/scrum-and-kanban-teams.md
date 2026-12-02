---
id: scrum-and-kanban-teams
type: concept
band: enablement
map_box: "Scrum / Kanban teams on a train"
title: Scrum and Kanban teams on a train
summary: What the Scrum Guide and the Kanban Guide each define for a team, how the two differ in how work enters, is limited and changes, how SAFe groups such teams into a train, and where agent-run work meets a team's backlog or board.
key_terms: [ai-sdlc, product-owner, definition-of-done, agile-release-train, lifecycle-levels]
sources: [scrum-guide-2020, kanban-guide-2025, safe-art, safe-glossary, safe-team-kanban, safe-iterations, safe-framework, oasis-soa-rm, safe-inspect-and-adapt, nist-800-53]
related: [lifecycle-levels, safe-reference-model, definition-of-ready-and-done, intake-and-triage, idea, workflows, inspect-and-adapt, product-owner-and-manager, cadence-and-demo, work-tracking-and-knowledge-base, separation-of-duties-and-approval]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Scrum and Kanban are two team-level frameworks for agile delivery, each defined by a short public
guide. The Scrum Guide, by Ken Schwaber and Jeff Sutherland, describes Scrum as a framework within
which "various processes, techniques and methods can be employed", and builds it from
accountabilities, events and artifacts[^scrum-guide-2020]. The Kanban Guide, by John Coleman and
Daniel Vacanti, defines Kanban as "a strategy for optimizing the flow of value through a process", and
flow as "the movement of potential value through a system"[^kanban-guide-2025]. Where several teams
work toward shared goals, the Scaled Agile Framework (SAFe), published by Scaled Agile, Inc., groups
them into an Agile Release Train (ART): "a long-lived team of Agile teams that incrementally develops,
delivers, and often operates one or more solutions in a development value stream"[^safe-art]. This
site uses "train" as the generic name for that level. In an AI SDLC (the software development
lifecycle with AI agents doing part of the work), the team's framework still organises its work; this
page sets out what each guide defines and where agent-run work meets it.

## Why it matters

Both guides make the state of the work visible so that decisions about it can be sound. The Scrum
Guide says the emergent process and work must be visible to those performing the work and to those
receiving it, and that low transparency can lead to decisions that diminish value and increase
risk[^scrum-guide-2020]. The Kanban Guide says that controlling WIP, the work items started but not finished, "should create a pull
system", in which a team member starts an item only "when there is a clear signal"[^kanban-guide-2025].
DORA's work on limiting work in process is summarised under
[how big an item should be at each level](lifecycle-levels.html#the-size-of-the-work-item-at-each-level).

Neither guide mentions AI agents, and no public source found describes how agent-run work changes
either framework. What the guides do settle is where decisions are taken from: the backlog the
Product Owner orders and the states the team has defined. An agent that opens items, moves them
between states or proposes changes acts on that same picture. Work it produces somewhere the team
cannot see is, by the guides' own terms, neither transparent in the Scrum sense nor counted against
the Kanban limit on WIP.

## How it works

### Scrum: accountabilities, events and artifacts

The Scrum Guide says the Scrum Team "consists of one Scrum Master, one Product Owner, and
Developers", and that "within a Scrum Team, there are no sub-teams or hierarchies"[^scrum-guide-2020].
It names three accountabilities:

- **Developers** are "the people in the Scrum Team that are committed to creating any aspect of a
  usable Increment each Sprint". Among the accountabilities the Guide lists for them are creating the
  Sprint Backlog and instilling quality by adhering to a Definition of Done.
- **The Product Owner** is "accountable for maximizing the value of the product resulting from the
  work of the Scrum Team", which includes ordering the Product Backlog and making it transparent.
- **The Scrum Master** is "accountable for establishing Scrum as defined in the Scrum Guide".

The events are the Sprint, which contains the other four: Sprint Planning, the Daily Scrum, the Sprint
Review and the Sprint Retrospective. The Sprint is a fixed-length event[^scrum-guide-2020].

The Guide pairs each artifact with a commitment: the Product Backlog with the Product Goal, the Sprint
Backlog with the Sprint Goal, and the Increment with the Definition of Done[^scrum-guide-2020]. The
Product Backlog is "an emergent, ordered list of what is needed to improve the product". What the
Definition of Done holds, and how a team adds checks to it, is on
[the page on ready and done](definition-of-ready-and-done.html).

Work enters a Sprint at Sprint Planning. The Product Owner proposes how the product could increase its
value and utility in the current Sprint, and the Developers select items from the Product Backlog
through discussion with the Product Owner; items that can be Done within one Sprint are deemed ready
for selection[^scrum-guide-2020].

For more than one team, the Guide says that Scrum Teams which become too large "should consider
reorganizing into multiple cohesive Scrum Teams, each focused on the same product", and that they
"should share the same Product Goal, Product Backlog, and Product Owner"[^scrum-guide-2020].

### Kanban: three practices

The Kanban Guide names three practices, given here in its order[^kanban-guide-2025].

**Defining and visualizing a workflow.** The members of the Kanban system set out a Definition of
Workflow. The Guide says it includes at minimum, in this order: a definition of the work items; the points where the workflow
starts and finishes; one or more states that items pass through; how WIP is controlled;
explicit policies for how items flow through each state; and a service level expectation, "a forecast
of how long it should take a work item to flow", based on historical cycle time.

**Actively managing items in a workflow.** "Items in the workflow must be managed actively", and members
"must explicitly control the number of work items" between the start and the finish of the workflow.

**Improving a workflow.** Members are responsible for continuously improving their workflow.
Reviewing the Definition of Workflow from time to time is a common practice, and changes are made just
in time as the context dictates.

The Guide requires four flow measures[^kanban-guide-2025]. WIP is "the number of work
items started but not finished", a count of items. Throughput is "the number of work items finished
per unit of time". Work Item Age is "the elapsed time between when a work item started and the
current date". Cycle Time is "the elapsed time between when a work item started and when a work item
finished". The Guide adds that, depending on the context, various approaches can complement Kanban.

### How the two differ

The guides differ in three places, each stated in the guides themselves.

Work enters a Scrum team at a planned event: the Developers select items into the Sprint at Sprint
Planning[^scrum-guide-2020]. Work enters a Kanban system by pull: a member starts an item when there is
a clear signal, and controlling WIP is what creates that pull[^kanban-guide-2025].

The amount of work is bounded differently. Scrum bounds it by the fixed-length Sprint and the Sprint
Goal the team commits to[^scrum-guide-2020]. Kanban bounds it by explicit control of the number of
items between start and finish[^kanban-guide-2025].

The process changes on a different rhythm. In Scrum, the Sprint Retrospective plans ways to increase
quality and effectiveness, and impactful improvements may be added to the Sprint Backlog for the next
Sprint[^scrum-guide-2020]. The Kanban Guide says there is "no requirement ... to wait for a formal
meeting at a regular cadence" to change the workflow[^kanban-guide-2025].

### Teams of teams: SAFe's train

SAFe, published by Scaled Agile, Inc., describes an Agile Release Train as "a team of Agile Teams
aligned to a set of shared business and technology goals", and says its teams "utilize SAFe Scrum and
SAFe Kanban methods"[^safe-art]. The same page names the train's key roles: Product Management, the
System Architect, the Release Train Engineer and Business Owners.

The two team methods are SAFe's own. SAFe's glossary defines SAFe Scrum as "an Agile method used by
teams within an ART to deliver customer value in a short time box", whose teams "use iterations,
Kanban systems, and Scrum events to plan, execute, demonstrate, and retrospect their
work"[^safe-glossary]. SAFe defines SAFe Team Kanban as "an Agile method used by teams within an ART to
continuously deliver value", whose teams "apply a flow-based process to their daily work and operate
within the ART iteration cadence"[^safe-team-kanban]. Neither is the Scrum Guide or the Kanban Guide.
SAFe Team Kanban, for instance, places the team inside an iteration cadence, which the Kanban Guide
does not define.

What joins the teams is a shared rhythm: "All teams on the ART synchronize to the same iteration and PI
cadence"[^safe-iterations], where the PI, or Planning Interval, is SAFe's planning cycle for a
train[^safe-framework]. How the train and team levels appear across this site is set out under
[the train altitude](lifecycle-levels.html#train) and [the team altitude](lifecycle-levels.html#team),
and how SAFe's levels map onto the site's lifecycle under
[SAFe's levels against this site](safe-reference-model.html#levels).

### Where agent-run work meets the backlog and board

The decision on whether an arriving request is taken on, and what an agent's first reading of it
contributes, is set out on [deciding what to take on](intake-and-triage.html), within
[the first lifecycle phase](idea.html). How an agent-run piece of work is defined end to end, with the
agent's task, the automated checks and the named person who decides, is on
[the Core page on delivery workflows](workflows.html).

This site's recommendation, which no public source states, is that an agent's step appears on the
team's board as states of its own governed by explicit policies, in the Kanban Guide's terms, and that
items an agent proposes wait for the Product Owner's ordering like any other request, since the Scrum
Guide makes the Product Owner accountable for that ordering[^scrum-guide-2020].

## Where it sits on the map

The box "Scrum / Kanban teams on a train" sits in the enablement band, which holds the tools,
people and the operating model that agent-assisted delivery relies on, in its "Operating model"
column. The column's other boxes are [Cadence and the integrated demo](cadence-and-demo.html),
[Work tracking and knowledge base](work-tracking-and-knowledge-base.html) and
[Separation of duties and change approval](separation-of-duties-and-approval.html), whose
separation-of-duties control comes from NIST SP 800-53[^nist-800-53]. On the lifecycle band, the box corresponds to the
train and team levels: a team's backlog and board are where team-level decisions are taken, and the
train is where several teams' work is planned together. Agent-run workflows from the core band act
on the items held there.

## Pitfalls

- **SAFe's methods taken for the guides.** A team running SAFe Scrum or SAFe Team Kanban cites the
  Scrum Guide or the Kanban Guide for rules that come from SAFe, or the reverse[^safe-glossary][^safe-team-kanban].
  Sign: a team says it follows the Kanban Guide while waiting for the next iteration boundary to change
  its policies.
- **Sub-teams inside a Scrum Team.** The Scrum Guide says there are none[^scrum-guide-2020]. Sign: a
  group within the team owns its own backlog or its own lead, such as a separate group that only
  reviews agent output.
- **One product, several backlogs.** Teams on one product keep separate Product Backlogs, Product
  Goals or Product Owners, where the Guide says they share one of each[^scrum-guide-2020]. Sign: two
  teams order the same kind of item differently and neither ordering is final.
- **A board that is not a Definition of Workflow.** States are drawn but nothing controls the number of
  items in progress and no policy says how an item moves on[^kanban-guide-2025]. Sign: items started by
  agents pile up in a state with no limit, and no one can say when they are expected to finish.

## Related

- [Lifecycle levels: portfolio, train and team](lifecycle-levels.html): the three altitudes of one
  lifecycle.
- [SAFe reference model](safe-reference-model.html): SAFe's levels and events against the
  site's lifecycle pages, a reference model in OASIS's sense[^oasis-soa-rm].
- [Definition of Ready and Definition of Done](definition-of-ready-and-done.html): what an item meets
  before work starts and when it is finished.
- [Intake and triage](intake-and-triage.html) and [Idea](idea.html): how a request
  becomes an item on the backlog.
- [Workflows](workflows.html): how an agent-run decision is defined and who decides in it.
- [Product owner and product manager](product-owner-and-manager.html): the Product Owner and product
  management roles.
- [Inspect and Adapt](inspect-and-adapt.html): the periodic evidence checkpoint, where delivery
  evidence is read and the way of working is adjusted[^safe-inspect-and-adapt].
- [Separation of duties and change approval](separation-of-duties-and-approval.html): what the
  public controls ask about who holds which duties and how changes are approved.
- [Cadence and the integrated demo](cadence-and-demo.html) and
  [Work tracking and knowledge base](work-tracking-and-knowledge-base.html): the rhythm a team's events
  keep, and where its backlog or board and its shared knowledge are held.
- Terminology: [Agile Release Train](glossary.html#agile-release-train),
  [Product Owner](glossary.html#product-owner) and
  [Definition of Done](glossary.html#definition-of-done).

## Sources

- Scrum's accountabilities, events, artifacts and commitments, how work enters a Sprint, and several
  teams on one product: Ken Schwaber and Jeff Sutherland, the 2020 Scrum Guide[^scrum-guide-2020].
- Kanban's definition, three practices, Definition of Workflow, pull, flow measures and changes outside
  a fixed cadence: John Coleman and Daniel Vacanti, the Kanban Guide, edition 2025.5[^kanban-guide-2025].
- The Agile Release Train, its teams' methods and roles: Scaled Agile, Inc.[^safe-art]; SAFe Scrum:
  the SAFe glossary[^safe-glossary]; SAFe Team Kanban: Scaled Agile, Inc.[^safe-team-kanban]; the shared
  cadence and the Planning Interval: Scaled Agile, Inc.[^safe-iterations][^safe-framework].
- This site's recommended practice, which no public source states: showing an agent's step as board
  states governed by explicit policies, and putting agent-proposed items through the Product Owner's
  ordering.
