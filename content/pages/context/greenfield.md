---
id: greenfield
type: context-variant
band: context
map_box: Greenfield
title: Greenfield
summary: Starting a new system with no existing code to read, what that removes and what still applies, and how decision records, a deployment pipeline from the first change, and rules added as the team learns alter delivery against the default flow.
key_terms: [ai-sdlc, architecture-decision-record, walking-skeleton, project-configuration, technology-profile, rule-registry, characterisation-test, risk-tier]
sources: [humble-farley-cd, fowler-ci, nist-ssdf, nygard-adr, fowler-adr-bliki, twelve-factor-config, shank-walking-skeleton, dora-continuous-integration, fowler-deployment-pipeline, fowler-yagni, fowler-sacrificial-architecture, dora-small-batches, feathers-characterization-testing, istqb-risk-level, team-topologies-key-concepts]
related: [full-feature-flow, brownfield, modernisation-and-migration, risk-tier, idea, specification, design, design-conformance, engineering-kit, rule-registry, validators, architect-role, platform-team, ci-runner-and-change-host]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A greenfield project builds a new system where no code base exists yet. There is no running software
whose behaviour must be kept, no tests or conventions left by earlier teams, and nobody who depends on
what the system does today. That definition is this site's own: no standard or research source read
for this page defines the term for software. Public practice does treat the case apart. Jez Humble and
David Farley, in *Continuous Delivery*, set "starting a new project from scratch" beside "trying to
create an automated pipeline for an existing system"[^humble-farley-cd], and Martin
Fowler writes that a new project can "begin with Continuous Integration from the beginning", while for
existing work the path depends on where the team starts[^fowler-ci].

No code does not mean no constraints. Organisational policy and the obligations of the product's domain
apply from the first change. NIST's Secure Software Development Framework, for example, asks an
organisation to identify and document all security requirements for the software it develops and to
maintain them over time[^nist-ssdf], whether or not any code exists yet.

In an AI SDLC (the software development lifecycle with AI agents doing part of the work), an agent
working in a new repository has no earlier code from which to infer how things are done there. This
site's reading, which no public source states, is that what the team writes down first, its decisions
and its configuration, is what the agent has to work from.

Changing a system that already exists is covered on [Brownfield](brownfield.html), and replacing one
step by step on [Modernisation and migration](modernisation-and-migration.html).

## What changes

Each feature still follows the [full feature flow](full-feature-flow.html), through
[Idea](idea.html), [Specification](specification.html), [Design](design.html) and the later phases.
What differs is that the project's first changes also lay down what every later change relies on.

### Decisions are recorded as they are made

Michael Nygard proposed architecture decision records because "one of the hardest things to track
during the life of a project is the motivation behind certain decisions", and a newcomer left without
it may be "perplexed, baffled, delighted, or infuriated by some past decision"[^nygard-adr]. Fowler
describes such a record as "a short document that captures and explains a single decision", kept in
the repository of the code it applies to; an accepted record is not edited but linked to the decision
that supersedes it[^fowler-adr-bliki]. On a new system every decision is a first one. Neither Nygard nor Fowler says records must begin on the first day; starting
them with the first decision, rather than reconstructing them later, is this site's recommended
practice.

### Configuration is chosen, not inherited

The project picks its own [technology profile](engineering-kit.html#technology-profiles) and writes
its own [project configuration](engineering-kit.html#project-configuration) instead of finding them
in place. The Twelve-Factor App's principle of "strict separation of config from code" applies from
the start[^twelve-factor-config].

### The pipeline comes before the features

Humble and Farley advise an incremental approach to building a deployment pipeline, in this order:
model the value stream and create a walking skeleton, automate the build and deployment, automate unit
tests and code analysis, automate acceptance tests, and automate releases. On a new project they place
the skeleton, "the smallest possible amount of work to get all the key elements in place", before
development starts, as part of "iteration zero" where the process is iterative, with each stage first
running "the simplest possible 'Hello world' example"[^humble-farley-cd]. Clint
Shank credits the term to Alistair Cockburn and describes it as "a minimal, end-to-end implementation
of the system" that links the main architectural components[^shank-walking-skeleton].

DORA names "an automated script that creates packages that can be deployed to any environment" as the
first step in continuous integration, and advises a team with no tests to start with a handful of unit
and acceptance tests, so that each commit gets feedback in a few minutes[^dora-continuous-integration].
Early pipeline stages find most problems and give the fastest feedback[^fowler-deployment-pipeline];
where the pipeline runs is on [CI runner and change host](ci-runner-and-change-host.html). This is not
work done ahead of need: Fowler says YAGNI does not apply to effort that makes software easier to
modify, naming self-testing code and continuous delivery among his examples[^fowler-yagni].

### Rules enter as the team learns

The [rule registry](rule-registry.html) has no entries on the first day. A rule enters when someone
writes its entry and its owner accepts it, and a check that enforces it starts report-only, as
[Entering, changing and retiring rules](rule-registry.html#entering-changing-and-retiring-rules)
describes; what a first useful setup holds is under
[the smallest useful first release](engineering-kit.html#the-smallest-useful-first-release). This site
names no starter set of rules for a new project.

### Learning what the system must do

Early in a system's life, Fowler writes, "you're less sure of what it really needs to do", and the
best code written now may be code discarded in a couple of years; knowing that does not mean
abandoning internal quality[^fowler-sacrificial-architecture]. DORA describes small batches as a way
to test hypotheses quickly, at the product level as well as the feature level, and adds that the
discipline "is especially important when using AI coding assistants"[^dora-small-batches].

## Gates that move

Each item names a kind of gate and where it moves against the
[full feature flow, the default](full-feature-flow.html#gates-that-move). None is a fixed set that every
greenfield project must pass.

- **Recording existing behaviour drops out.** Characterisation tests record what existing code
  actually does before it changes[^feathers-characterization-testing]; with no existing code, there is
  nothing to record. The [Brownfield](brownfield.html) page covers that gate.
- **Decision records move earlier.** They are written with or before the first code, so that
  [design conformance](design-conformance.html) has recorded decisions to compare a plan with when
  later features arrive. "Earlier" is this site's reading.
- **Pipeline checks are present from the first change,** in Humble and Farley's order of build and
  deployment, then unit tests and code analysis, then acceptance
  tests[^humble-farley-cd], rather than added to a running system.
- **Rule-enforcing checks arrive with their rules,** running report-only before they
  [become required](validators.html#from-report-only-to-required).

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change by the
likelihood and impact of its failing, set out on [Risk tier](risk-tier.html); the ISTQB glossary
measures a risk by "risk impact and risk likelihood"[^istqb-risk-level]. This page names no tier. A
greenfield project shifts what drives both:

- **Uncertain requirements raise likelihood.** The doubt sits in what the system must do rather than
  in the code[^fowler-sacrificial-architecture].
- **Features built ahead of need raise likelihood.** Fowler counts the cost of building a
  presumptive feature, one not yet in use, and the chance that it is not needed in the form
  built[^fowler-yagni].
- **A small code base lowers the cost of correcting mistakes.** Fowler advises making restructurings
  "before the code base gets so big that it becomes a major pain"[^fowler-ci], and Shank says an
  architecture becomes harder and more expensive to change as it ages and
  grows[^shank-walking-skeleton].
- **No existing users lower impact, until the first release.** This is this site's reasoning, not a
  published finding. What the system will handle still sets impact from the start: a new product that
  will hold personal data carries that impact before its first user.

## Workflows affected

- [Catalog row W05](workflow-catalog.html#W05) does not run; its trigger excludes greenfield work.
- [Catalog row W02](workflow-catalog.html#W02) lists a new product among its triggers.
- [Design conformance](design-conformance.html) ([row W08](workflow-catalog.html#W08)) later compares
  plans with the decision records written at the start.
- [Catalog row W07](workflow-catalog.html#W07) applies where a technology choice is still open.

## Related

- [Full feature flow](full-feature-flow.html): the default flow.
- [Brownfield](brownfield.html) and [Modernisation and migration](modernisation-and-migration.html):
  work on systems that already exist.
- [Risk tier](risk-tier.html): likelihood and impact of a change.
- [Idea](idea.html), [Specification](specification.html) and [Design](design.html): the first phases
  of every feature.
- [Engineering Kit](engineering-kit.html), [Rule registry](rule-registry.html) and
  [checks from report-only to required](validators.html): what a project sets up and how checks are
  added.
- [Architects](architect-role.html) and [CI runner and change host](ci-runner-and-change-host.html).
- [Platform teams](platform-team.html), the team type described by Team
  Topologies[^team-topologies-key-concepts], and
  [the supported way to build a kind of system](glossary.html#golden-path) that such a team may offer.
- Terminology: [architecture decision record](glossary.html#architecture-decision-record), after
  Michael Nygard[^nygard-adr]; [walking skeleton](glossary.html#walking-skeleton), after Alistair
  Cockburn as Shank reports[^shank-walking-skeleton].

## Sources

- Starting a new project against an existing one, the incremental pipeline, the walking skeleton and
  iteration zero: Humble and Farley, *Continuous Delivery*, sample chapter
  5[^humble-farley-cd]; continuous integration from the beginning and restructuring
  early: Martin Fowler[^fowler-ci].
- Security requirements from the start: NIST SP 800-218[^nist-ssdf].
- Architecture decision records: Michael Nygard[^nygard-adr]; Martin Fowler[^fowler-adr-bliki].
- Configuration apart from code: The Twelve-Factor App[^twelve-factor-config].
- The walking skeleton and the cost of late architectural change: Clint Shank[^shank-walking-skeleton].
- The first step in continuous integration and early feedback: DORA[^dora-continuous-integration];
  Martin Fowler on the deployment pipeline[^fowler-deployment-pipeline].
- Presumptive features and YAGNI[^fowler-yagni]; uncertainty early in a system's
  life[^fowler-sacrificial-architecture]: Martin Fowler. Small batches: DORA[^dora-small-batches].
- Characterisation tests: Michael Feathers[^feathers-characterization-testing]; risk impact and
  likelihood: the ISTQB glossary[^istqb-risk-level].
- Platform teams: Matthew Skelton and Manuel Pais, Team Topologies[^team-topologies-key-concepts].
- This site's recommended practice, which no public source states: the definition of greenfield in
  these words; what an agent works from in a new repository; starting decision records with the first
  decision; naming no starter set of rules; and no existing users lowering impact until the first
  release.
