---
id: work-tracking-and-knowledge-base
type: concept
band: enablement
map_box: "Work tracking & knowledge base"
title: Work tracking and knowledge base
summary: What work tracking and a team knowledge base are for, as the Kanban Guide, the Scrum Guide and published documentation practice describe them, what a coding agent reads from each, and what goes wrong when either falls out of date.
key_terms: [ai-sdlc, knowledge-base, docs-as-code, rule-registry]
sources: [kanban-guide-2025, scrum-guide-2020, swe-book-documentation, wtd-docs-as-code, anthropic-context-engineering, bockeler-context, bockeler-harness]
related: [traceability-spine, harness-engineering, rule-registry, adapters, intake-and-triage, idea, evidence-schema, scrum-and-kanban-teams, coding-agents-and-models]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Work tracking is the practice of recording a team's units of work and showing where each one stands,
so that the people doing the work and the people waiting for it read the same picture. The Kanban
Guide, by John Coleman and Daniel Vacanti, describes Kanban as "a strategy for optimizing the flow of
value through a process" and makes defining and visualising a workflow its first practice, with a
Kanban board as the visualisation[^kanban-guide-2025]. The Scrum Guide, by Ken Schwaber and Jeff
Sutherland, keeps a Product Backlog, "an emergent, ordered list of what is needed to improve the
product"[^scrum-guide-2020]. A team knowledge base is the documentation an engineering team writes
and maintains for the people who build and use its software. The documentation chapter of *Software
Engineering at Google* names the kinds such a collection holds: reference documentation, design
documents, tutorials, conceptual documentation and landing pages[^swe-book-documentation]. No public
source defines "team knowledge base" as a term, so this description is the site's own plain wording.
In an AI SDLC (the software development lifecycle with AI agents doing part of the work), coding
agents read from both.

## Why it matters

Both team guides treat visibility as the purpose. The Scrum Guide says the process and the work "must
be visible to those performing the work as well as those receiving the work", that its artefacts are
designed to maximise transparency of key information, and that "artifacts that have low transparency
can lead to decisions that diminish value and increase risk"[^scrum-guide-2020]. The Kanban Guide
says that making at least the minimum elements of a team's Definition of Workflow transparent on the
board is essential to the knowledge that informs how the workflow runs, and to continuous
improvement[^kanban-guide-2025].

Documentation follows the same reasoning over a longer span. The *Software Engineering at Google*
chapter says quality documentation has tremendous benefits for an engineering organisation, that
onboarding takes much less effort when a process is clearly documented, and that the effort of
writing comes first while the benefit comes later, because a document written once is read many
times[^swe-book-documentation].

Coding agents add a further reader of both. What reaches a model shapes its output: Böckeler quotes
Bharani Subramaniam's definition of context engineering as "curating what the model sees so that you
get a better result"[^bockeler-context], and the page on
[designing an agent's context and controls](harness-engineering.html#what-the-harness-holds) sets out
the wider practice. No public source studies agents reading work items or documentation pages in
particular, so what this page says about that case rests on the general sources on context and on
the documentation sources above, and is labelled where it is the site's own reading.

## How it works

### Visualising and managing work

In the Kanban Guide, a team's Definition of Workflow states at minimum the units of value moving
through the workflow (work items), where work starts and finishes, the states in between, how WIP is
controlled, the explicit policies the team follows, and a service level expectation, which the Guide
describes as a forecast of how long a work item should take to flow[^kanban-guide-2025]. Items in the
workflow are managed actively. In the Guide's terms that means controlling WIP, the number of work
items started but not finished; preventing work items from ageing unnecessarily, with the service
level expectation as the reference; and unblocking work that is blocked[^kanban-guide-2025]. The
definition is not fixed once written: members review it from time to time and change it just in time
as the context dictates[^kanban-guide-2025].

A work-tracking tool holds the same items as records. Each record carries an identifier and a history
of its states, which is what lets other documents, changes and reports refer to one item without
copying it.

### The Product Backlog as a transparent artefact

Scrum gives the clarity of the backlog to one accountability: among the Product Owner's duties is
"ensuring that the Product Backlog is transparent, visible and understood"[^scrum-guide-2020].
Refinement, in the Guide's words, is the act of breaking down and further defining Product Backlog
items into smaller, more precise items, an ongoing activity that adds detail such as a description,
an order and a size[^scrum-guide-2020]. A refined item states more of what is wanted than an
unrefined one, and when an item is handed to an agent, that text is where the agent starts. How work
enters the backlog and is ordered is set out on [Idea](idea.html) and
[Intake and triage](intake-and-triage.html).

### Documentation treated like code

The *Software Engineering at Google* chapter reports that documentation efforts worked best when
"documentation is treated like code and incorporated into the traditional engineering
workflow"[^swe-book-documentation]. It asks that documentation have clear owners, that changes to it
go through review, and that problems in it be tracked as bugs in code are, and it warns that
"documents without owners become stale and difficult to maintain"[^swe-book-documentation]. It
describes documentation kept alongside the code it explains as easier to discover and to maintain,
and sums the point up as documentation changes leveraging the existing developer
workflow[^swe-book-documentation].

Write the Docs calls this approach docs as code: "a philosophy that you should be writing
documentation with the same tools as code", and it names issue trackers, version control, plain-text
markup, code reviews and automated tests among those tools[^wtd-docs-as-code]. One result it
describes is that a team can block the merging of a new feature that arrives without its
documentation[^wtd-docs-as-code].

### Keeping documentation fresh and focused

The same chapter says that "just like old code can cause problems, so can old documents", and that a
document which no longer serves a purpose is removed or marked obsolete[^swe-book-documentation]. It
describes freshness dates attached to documents as one way to keep a collection maintainable, and it
gives each document two rules: keep it focused on one purpose, and write for the audience, not for
oneself[^swe-book-documentation].

### What an agent reads

The general mechanics of an agent's context belong to the page on
[designing an agent's context and controls](harness-engineering.html); this section covers only what
bears on work items and documents. Böckeler names reading and searching files as the most basic
context interfaces of coding agents, with tool protocols giving an agent access to other systems
through their interfaces[^bockeler-context]. A model provider's engineering guide on context engineering describes "just in time"
agents that keep lightweight identifiers, such as file paths, stored queries and web links, and load
the data behind them at runtime, and it notes that metadata such as folder hierarchies, naming
conventions and timestamps gives an agent signals about how and when to use
information[^anthropic-context-engineering]. A work item's identifier and a document's path are
identifiers of that kind. Böckeler also notes that an agent's effectiveness goes down when it is given
too much context[^bockeler-context], so pointing an agent at a whole backlog or a whole documentation
set is not the same as giving it the item and the pages its task needs.

This site's recommendation, which no public source states: treat the work items and documents an
agent is pointed to as inputs to the change, each with an owner who keeps it current, because an
agent can act on an out-of-date entry as readily as on a current one.

### Links to specifications, changes and incidents

A work item's identifier is what other artefacts use to refer to it. How those identifiers tie a
work item to the specifications written for it, the changes made under it and the incidents later
traced back to it is set out on
[the page on linking work from requirement to incident](traceability-spine.html).

## Where it sits on the map

The box "Work tracking & knowledge base" sits in the enablement band, which holds the tools, people
and the operating model that agent-assisted delivery relies on, in its operating-model column. In the lifecycle band, the identifiers a tracker
issues are read along [the chain from requirement to incident](traceability-spine.html), and work
enters the tracker through [Intake and triage](intake-and-triage.html). In the core band, the
Engineering Kit reaches a team's tracker through one of
[the bindings a kit needs](adapters.html#the-bindings-a-kit-needs). A knowledge base is distinct from
the [Rule registry](rule-registry.html), which has its own page and its own entries, and from the
records each workflow run leaves, described under [Evidence schema](evidence-schema.html).

## Pitfalls

- **Low transparency.** The work or its state is not visible to those doing it or receiving it, and
  decisions taken on that picture lose value and add risk[^scrum-guide-2020]. Sign: the state of an
  item is learnt by asking someone rather than by reading the board.
- **Items left to age.** Work items sit in one state with no one acting on them, which active
  management is meant to prevent[^kanban-guide-2025]. Sign: items older than the service level
  expectation with no note of what they wait for.
- **Documents without owners.** They become stale and difficult to maintain[^swe-book-documentation].
  Sign: a page for which nobody can name an owner.
- **Obsolete documents left in place.** Old documents cause problems as old code
  does[^swe-book-documentation]. Sign: two pages that give different answers to the same question,
  neither marked obsolete.
- **Writing for oneself.** A document serves its author rather than its
  audience[^swe-book-documentation]. Sign: readers have to ask the author what a page means.
- **Too much context.** An agent given everything does worse than one given what its task
  needs[^bockeler-context]. Sign: an agent's instructions point at the whole backlog or the whole
  documentation set.
- **An out-of-date entry acted on.** This is the site's reading of the sources above, not a published
  finding: a work item or page that no longer matches what the team has agreed sends an agent toward
  the wrong change. Sign: a change that matches the work item as written but not the decision the team
  has since taken.

## Related

- [Traceability spine](traceability-spine.html): how work-item identifiers
  link specifications, changes and incidents.
- [Harness engineering](harness-engineering.html): the harness in Böckeler's sense[^bockeler-harness],
  what an agent reads and what checks its output.
- [Rule registry](rule-registry.html): where rules are kept, separately from the knowledge base.
- [Adapters](adapters.html): how the Engineering Kit connects to a team's tracker.
- [Idea](idea.html) and [Intake and triage](intake-and-triage.html): how work enters the backlog and
  is ordered.
- [Evidence schema](evidence-schema.html): the record each workflow run leaves.
- [Scrum and Kanban teams on a train](scrum-and-kanban-teams.html): how a team's backlog or board
  takes in work, including work an agent runs.
- [Coding agents and model providers](coding-agents-and-models.html): the agents that read from the
  tracker and the knowledge base.
- Terminology: [AI SDLC](glossary.html#ai-sdlc).

## Sources

- Work tracking: the Kanban Guide on the Definition of Workflow, active management and controlling
  WIP[^kanban-guide-2025], and the Scrum Guide on transparency, the Product Backlog and
  refinement[^scrum-guide-2020].
- Documentation practice: the documentation chapter of *Software Engineering at
  Google*[^swe-book-documentation] and Write the Docs on docs as code[^wtd-docs-as-code].
- What an agent reads: a model provider's engineering guide on context engineering and just-in-time
  retrieval[^anthropic-context-engineering] and Birgitta Böckeler on context for coding
  agents[^bockeler-context].
- This site's own wording and reading, which no public source states: the description of a team
  knowledge base; treating the items and documents an agent is pointed to as owned inputs to the
  change; and an out-of-date entry misdirecting an agent.
