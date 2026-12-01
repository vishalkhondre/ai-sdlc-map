---
id: architect-role
type: concept
band: enablement
map_box: "Architects"
title: Architects
summary: What architecture work is in the literature that describes it, how significant decisions are found, taken and recorded, how architectural characteristics become checks a machine can run, and what changes when coding agents write much of the code.
key_terms: [architecture-decision-record, fitness-function, rule-registry, consumer-driven-contract]
sources: [fowler-who-needs-architect, fowler-architecture-guide, nygard-adr, fowler-adr-bliki, tw-radar-adr, harmel-law-advice-process, hohpe-architect-elevator-2015, hohpe-architect-elevator-2017, ford-ea-fitness-ch2, thoughtworks-radar-fitness, fitness-function, safe-system-architect, safe-art, robinson-cdc, davidson-decision-records-agents, bockeler-context, anthropic-context-engineering, bockeler-harness, bockeler-sensors]
related: [rule-registry, validators, design, design-conformance, delivery-templates, harness-engineering, engineering-kit, workflows, qa-role, engineer-role]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Architecture work is the work of finding the decisions about a system that matter most, getting them
taken well, recording why, and keeping the system true to them as it changes. Martin Fowler, reporting
Ralph Johnson, describes architecture as the shared understanding that a system's expert developers
hold of its design, and sums it up as "the important stuff, whatever that is"; he also reports
another definition, the decisions a team wishes it could get right early in a project[^fowler-who-needs-architect].
His later guide describes architecture as the important aspects of a system's internal design,
including those that are hard to change[^fowler-architecture-guide]. An architect is whoever does
this work, whether or not the job title says so.

## Why it matters

Fowler argues that poor architecture contributes to cruft: code that is harder to understand and
harder to change, so that new features arrive more slowly and with more defects. He makes the
converse case too, that high internal quality leads to faster delivery of new
features[^fowler-architecture-guide]. Both are arguments from practice, not measured findings.

The reasoning behind a decision is lost more easily than the decision itself. Michael Nygard
observes that someone who meets a decision without knowing why it was made can only accept it
blindly or reverse it blindly, and either can damage the project[^nygard-adr]. Coding agents
read the same records. A practitioner reports that decision records give agents durable project
context, and that recorded intent makes an agent less likely to mistake an implementation detail for
a foundational rule[^davidson-decision-records-agents].

## How it works

### What makes a decision architectural

Nygard's proposal names the decisions worth recording: those that affect the structure of the system,
its non-functional characteristics, its dependencies, its interfaces or its construction
techniques[^nygard-adr]. Fowler gives a test of a different kind. What people perceive as hard to
change is architectural, and, crediting Enrico Zaninotto, he counts among an architect's most
important tasks removing architecture, by finding ways to make designs less
irreversible[^fowler-who-needs-architect].

### Recording the decision

Nygard's architecture decision record is a short document with a title, the context (the forces at
play), the decision, its status and its consequences. Records are numbered in sequence and numbers
are never reused; a decision that is reversed keeps its record, marked superseded[^nygard-adr].
Fowler describes a record as capturing and explaining a single decision with its context and
significant ramifications. He recommends keeping records in the source repository they apply to,
and says an accepted record is not edited when the decision changes but linked to the decision that
supersedes it[^fowler-adr-bliki]. The Thoughtworks Technology Radar makes the same recommendation
about source control: beside the code, not in a wiki[^tw-radar-adr].

Fowler also notes a benefit for the writer. Setting a decision down clarifies thinking, especially
in a group, and brings different points of view to the surface[^fowler-adr-bliki]. The parts a
template for these records holds, and what a tool can check in them, are on
[Delivery templates](delivery-templates.html#architecture-decision-record).

### Who takes the decision

Fowler contrasts kinds of architect. Architectus Reloadus, in his naming, is the person who
makes all the important decisions. Architectus Oryzus, by contrast, collaborates intensely with
developers and requirements people and tackles issues before they become serious; for this kind,
Fowler names mentoring the development team as the most important
activity[^fowler-who-needs-architect]. Rebecca Parsons, as reported
in Fowler's guide, holds that enterprise architects can be more effective by joining development
teams[^fowler-architecture-guide].

Andrew Harmel-Law describes a further step, the advice process: anyone may take an architectural
decision, provided they first seek advice from everyone meaningfully affected by it and from people
with expertise in the area. He supports it with decision records, an architecture advisory forum,
team-sourced principles and a team-built technology radar, and casts the architect as the person
who starts conversations and holds the space for them rather than the one who
decides[^harmel-law-advice-process]. A framework can instead name a role responsible for the
architectural vision, as SAFe does (below). This page describes both arrangements and sets no
division of decisions between architects and others.

### Riding the elevator

Gregor Hohpe describes the architect as someone who rides an elevator between the board room and
the engine room. Architects translate company strategy into technical decisions that support it and
work closely with technical staff; their value is not measured by how high they
travel[^hohpe-architect-elevator-2015]. In his later account the top floor is the penthouse, where
strategy is defined, and it is the combination of technical acumen and organisational skill that
makes modern architects valuable[^hohpe-architect-elevator-2017].

### Making characteristics checkable

Neal Ford, Rebecca Parsons and Patrick Kua define an architectural fitness function as an objective
integrity assessment of some architectural characteristic or characteristics[^ford-ea-fitness-ch2].
The term comes from evolutionary computing, and the Thoughtworks Technology Radar notes that such
assessments can include existing verification such as unit tests, metrics and monitors. Automating
them, the Radar says, lets architects communicate, validate and preserve a characteristic
continually[^thoughtworks-radar-fitness]. Fitness function-driven development writes these goals as
executable tests first, in the manner of test-driven development[^fitness-function].

How an architecture rule becomes a check that runs with the build is set out under
[Fitness functions for architecture rules](validators.html#fitness-functions-for-architecture-rules).
How a decision, once recorded, becomes an entry with an identifier that checks and evidence can name,
and how that entry records whether a check or a person enforces it, is on
[Rule registry](rule-registry.html#what-an-entry-holds), under
[Deciding how each rule is enforced](rule-registry.html#deciding-how-each-rule-is-enforced).

Where a decision fixes an interface between services, Ian Robinson's consumer-driven contracts offer
a check of the same spirit: the contract is the set of a service's elements its consumers need,
stated as expectations the provider can check, for example with unit tests asserting each one, so
the service can change without breaking its consumers[^robinson-cdc].

### SAFe's System Architect

The Scaled Agile Framework (SAFe) names a System Architect, responsible for defining and
communicating a shared technical and architectural vision for the solutions an Agile Release Train
develops. Its description says the role does this by defining enablers, taking part in solution
definition and outlining non-functional requirements[^safe-system-architect]. An Agile Release Train
is SAFe's long-lived team of agile teams that incrementally develops and delivers
solutions[^safe-art]. The role, its name and its description belong to SAFe.

### When agents write the code

No published study of how architecture work changes when coding agents write much of the code was
found, so this part is a practitioner report and this site's recommendation, not a finding.

A practitioner, Duncan Davidson, reports from his own projects that decision records give coding
agents durable project context, and that an agent can go on applying an accepted decision that is
no longer right, so each record an agent is told to follow should describe the decision currently in
force[^davidson-decision-records-agents]. Writing on context engineering for coding agents bears on
how standing guidance is kept. Birgitta Böckeler describes the file an agent always loads as the place for
the most frequently repeated conventions that apply to the whole project, with other guidance loaded
only when a task needs it, and notes that an agent becomes less effective when it is given too much
context[^bockeler-context]. One model vendor's engineering team describes context as a finite
resource with diminishing returns, recommends the smallest set of high-signal content, and describes
agents that keep lightweight references, such as file paths, and load the material when they need
it[^anthropic-context-engineering].

## Where it sits on the map

The box "Architects" sits in the enablement band, which holds the tools, people and the operating
model that agent-assisted delivery relies on, in its "People & roles" column. The role's work
is used across the map. In the lifecycle band, it shapes the [Design](design.html) phase and the decision records that the
[Design conformance](design-conformance.html) workflow checks a plan against. In the core band, a
recorded decision that can be enforced becomes an entry in the [Rule registry](rule-registry.html)
and, where a program can test it, a [deterministic check](validators.html) in the
[Engineering Kit](engineering-kit.html). In the assurance band, the record's shape is fixed by the
[Delivery templates](delivery-templates.html).

## Pitfalls

- **Reasoning left unrecorded.** A decision survives but its context does not, so later readers
  accept or reverse it blindly[^nygard-adr]. Sign: a question about why the system is built a certain
  way can be answered only by one person.
- **A record edited in place.** A changed decision is rewritten instead of superseded, and the earlier
  reasoning disappears[^nygard-adr][^fowler-adr-bliki]. Sign: an accepted record whose decision text
  has changed, with no record superseding it.
- **The architect as sole decider.** Every significant decision waits for one person, Fowler's
  Architectus Reloadus[^fowler-who-needs-architect]. Sign: design questions queue for the architect
  while the people closest to the code have the information.
- **Shadow architecture.** Harmel-Law warns against architects quietly overriding decisions that
  others took through the advice process[^harmel-law-advice-process]. Sign: a decision recorded by a
  team is later found reversed in the code with no record of the change.
- **Characteristics stated but never assessed.** A characteristic is written down as important and
  nothing measures it, although a fitness function would give it an objective
  assessment[^ford-ea-fitness-ch2]. This pitfall is this site's recommended practice. Sign: an
  architecture principle that no check, metric or review ever refers to.
- **Obsolete decisions applied by agents.** An agent keeps following a record that no longer
  describes the decision in force[^davidson-decision-records-agents]. Sign: agent changes that
  reintroduce a pattern the team has already moved away from.

## Related

- [Design](design.html) and [Design conformance](design-conformance.html): where decision records
  are written and where a plan is checked against them.
- [Delivery templates](delivery-templates.html): the template for an architecture decision record.
- [Rule registry](rule-registry.html): how a recorded decision becomes an identified, enforced rule.
- [Validators](validators.html): the deterministic checks the kit runs, computational sensors in
  Böckeler's terms[^bockeler-sensors], including fitness functions for architecture rules.
- [Harness engineering](harness-engineering.html): the guidance and checks around a coding agent[^bockeler-harness].
- [Engineering Kit](engineering-kit.html): the package that carries the registry and those checks.
- [Workflows](workflows.html): how agent tasks are bounded and who decides at each step.
- [Testers and QA](qa-role.html) and [Engineers](engineer-role.html): the roles that build and test
  the system against the decisions recorded here.
- Terminology: [Architecture decision record](glossary.html#architecture-decision-record),
  [Fitness function](glossary.html#fitness-function) and
  [Consumer-driven contract](glossary.html#consumer-driven-contract).

## Sources

- What architecture is: Martin Fowler's "Who Needs an Architect?" and his Software Architecture
  Guide[^fowler-who-needs-architect][^fowler-architecture-guide].
- Decision records: Michael Nygard's proposal[^nygard-adr], Fowler's entry on the
  record[^fowler-adr-bliki] and the Thoughtworks Technology Radar[^tw-radar-adr].
- Who takes decisions: Fowler[^fowler-who-needs-architect] and Andrew Harmel-Law on the advice
  process[^harmel-law-advice-process].
- The architect between strategy and implementation: Gregor Hohpe's articles on the architect
  elevator[^hohpe-architect-elevator-2015][^hohpe-architect-elevator-2017].
- Fitness functions: Ford, Parsons and Kua[^ford-ea-fitness-ch2], the Thoughtworks Technology
  Radar[^thoughtworks-radar-fitness] and Thoughtworks on fitness function-driven
  development[^fitness-function]; contracts at service boundaries: Ian Robinson[^robinson-cdc].
- SAFe's System Architect and Agile Release Train: Scaled Agile, Inc.[^safe-system-architect][^safe-art].
- Agents and context: Duncan Davidson's practitioner report[^davidson-decision-records-agents],
  Birgitta Böckeler on context engineering for coding agents[^bockeler-context] and a model vendor's
  engineering guidance on context[^anthropic-context-engineering].
- This site's recommended practice, which no public source states: treating an unassessed
  characteristic as a pitfall.
