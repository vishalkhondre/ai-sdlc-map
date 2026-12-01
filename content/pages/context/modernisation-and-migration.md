---
id: modernisation-and-migration
type: context-variant
band: context
map_box: "Modernisation / migration"
title: Modernisation and migration
summary: The project type in which a whole system is replaced or moved a part at a time rather than in one cut-over, how the old and new systems run side by side meanwhile, what evidence shows the new behaves as the old did, and which kinds of gate move as a result.
key_terms: [ai-sdlc, strangler-fig-application, seam, anticorruption-layer, dark-launching, canary-release, rule-registry, risk-tier]
sources: [fowler-strangler-fig, cartwright-legacy-displacement, fowler-legacy-seam, cartwright-transitional-architecture, cartwright-legacy-mimic, evans-ddd-reference, cartwright-feature-parity, tw-parallel-run-reconciliation, fowler-dark-launching, fowler-canary-release, istqb-risk-level]
related: [full-feature-flow, brownfield, migration-and-rollback, greenfield, risk-tier, design, design-conformance, deploy, deploy-verification, release, operate, adapters, rule-registry]
review_record: content/reviews/1.9.0-context.md
---

## What it is

Modernisation and migration is the project type in which a whole system is replaced, or moved to a
new platform, a part at a time rather than in one cut-over. It is a kind of project, not a kind of
change: one change that moves data or alters a schema under a running system is the flow on
[Migration and rollback](migration-and-rollback.html), and changing a system that stays in place is
[Brownfield](brownfield.html). In an AI SDLC (the software development lifecycle with AI agents
doing part of the work), the project is recognised by two systems in service at once, the old one
still handling work while the new one takes it over piece by piece, and by an intended end at which
the old one is switched off. That framing is this site's own.

Martin Fowler calls the approach a strangler fig application, one that "gradually draws behavior out
of its host legacy application", starting with small additions built alongside the legacy code
base[^fowler-strangler-fig]. Of replacing a system in one go, he writes that he and his colleagues
have seen "this simple-sounding plan go down in flames most of the time". He adds that replacing a
serious IT system takes a long time while users still want new features, that much old behaviour
"isn't really wanted, so building it is a waste", and that smaller pieces carry less risk and deliver
value sooner[^fowler-strangler-fig].

Ian Cartwright, Rob Horn and James Lewis extend the idea in *Patterns of Legacy Displacement*. They
describe four broad activities: understanding the outcomes wanted; breaking the problem into smaller
parts, by finding "the right seams in the current business and technical architecture"; delivering
the parts; and changing the organisation so that this continues[^cartwright-legacy-displacement].
Fowler notes that seams, places where behaviour can be altered without editing there, also redirect
program flow to new modules during legacy displacement[^fowler-legacy-seam]. For delivery the
authors name parallel run, fork on ingress and diversion of flow as
strategies[^cartwright-legacy-displacement]. This page draws on their Feature Parity pattern and, from
their delivery patterns, Canary Release, Dark Launching, Legacy Mimic and Transitional Architecture.

## What changes

The [full feature flow](full-feature-flow.html) assumes one system that new behaviour is built
into. Here three things differ.

**Old and new run side by side.** During displacement the two systems "will have to operate
simultaneously", and the software that supports their interplay is transitional architecture:
"Software elements installed to ease the displacement of a legacy system that we intend to
remove"[^cartwright-transitional-architecture]. Fowler notes that people often balk at building
code that will go away once modernisation is complete, and argues that the reduced risk is worth
it[^fowler-strangler-fig]. [Design](design.html) work therefore includes components planned from
the start to be removed.

**The boundary between them is designed.** In the Legacy Mimic pattern the new system interacts
with the legacy one so that the old system "is not aware of any changes": a service-providing mimic
puts a new implementation behind a legacy interface, and a service-consuming mimic lets new code use
existing interfaces of systems not yet replaced[^cartwright-legacy-mimic]. Eric Evans's
[anticorruption layer](glossary.html#anticorruption-layer) keeps the new model apart from the old by
talking to the other system through its existing interface and translating between the two
models[^evans-ddd-reference]. The difference, in the Legacy Mimic page's terms, is lifespan: a mimic
is removed, while an anticorruption layer kept for an external partner system
endures[^cartwright-legacy-mimic].

**"Do what the old system does" is a choice.** Replicating existing functionality on a new stack is
the Feature Parity pattern, and its authors write: "In general this is a pattern that we don't
recommend." Their exceptions are highly optimised interfaces for power users and behaviour based on
well-known specifications, such as engineering or scientific models[^cartwright-feature-parity]. As
recommended practice, the specification decides part by part which old behaviours stay, and each one
kept becomes an entry in the [rule registry](rule-registry.html).

No public source read for this page describes AI agents in legacy displacement. As recommended
practice, an agent drafts transitional components and the comparisons of new against old, and a
named person decides when a part takes live traffic and when an old part is switched off.

## Gates that move

No source read for this page gives a sequence of gates for this project type. The two kinds below
move against the [full feature flow](full-feature-flow.html), each supported separately; treating
them as gates is this site's recommended practice, and the checks inside each are a team's choice.

**Evidence that a new part behaves like the old one moves in, before the part takes live
traffic.** Public sources describe four ways to gather it, from comparison alone to exposure for
some users:

- *Parallel run with reconciliation*, placed in the Thoughtworks Technology Radar's Trial ring in
  October 2020 for replacing legacy code at scale: the same production flow runs through old and new
  code, the legacy response is returned, and the results, including response time, are
  compared[^tw-parallel-run-reconciliation].
- *Dark launching*: Fowler describes a re-implemented feature where "The old and new code can both
  be called and their results checked", with one answer shown to the user[^fowler-dark-launching].
- *Recording and replay*: a proxy in the communication path records interactions with the old
  system, which are replayed to check the new system's responses[^cartwright-feature-parity].
- *Canary release*: Danilo Sato describes rolling a new version out to a subset of users while
  monitoring its effect on production, with rollback by rerouting users to the old
  version[^fowler-canary-release].

Halting a part after deployment stays with [Deploy verification](deploy-verification.html), and
exposing it to all users is a [Release](release.html) decision.

**Retiring the old system and its data moves in, per part and at the end.** Using a transitional
architecture includes "removing it when it's no longer needed", since leftover components complicate
later maintenance[^cartwright-transitional-architecture]. The overview article warns that in many
cases retirement "doesn't actually happen"[^cartwright-legacy-displacement]. Retirement is decided in
the catalog row for [decommission and data disposal](workflow-catalog.html#W31) (see
[Operate](operate.html)).

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change by the
impact and likelihood of its failing, after the ISTQB glossary's measure of a
risk[^istqb-risk-level]; [Risk tier](risk-tier.html) explains how a team defines its tiers. In this
project type, these factors move likelihood or impact:

- **Undocumented behaviour raises likelihood.** In the Feature Parity page's words, "Archeology is
  often needed to fully understand what a system does"; workarounds for past bugs have become "must have" requirements, and people greatly
  underestimate the effort[^cartwright-feature-parity]. Recording current behaviour first is covered
  on [Brownfield](brownfield.html).
- **A long overlap raises likelihood.** Replacement takes a long time[^fowler-strangler-fig] and needs
  transitional software that must later be removed[^cartwright-transitional-architecture]; the
  Feature Parity page describes an effort that, several years later, was still doing the "as is"
  requirements process[^cartwright-feature-parity]. That a longer overlap leaves more to keep
  consistent and to remove is this site's reading.
- **Moving data raises impact.** A mimic may replicate data into legacy stores in the form they
  expect[^cartwright-legacy-mimic], and the Revert to Source pattern integrates with the originating
  source of data[^cartwright-legacy-displacement]. No source read names data movement as a risk
  factor; grading such a part higher is recommended practice, and each data change follows
  [Migration and rollback](migration-and-rollback.html).
- **Smaller parts lower impact.** Smaller pieces carry less risk[^fowler-strangler-fig]. The opposite is
  the pattern the authors call Stop the World cutover: "Suspend normal business activities while
  cutting over to new system"[^cartwright-legacy-displacement].
- **A route back lowers impact.** While the old system runs, a canary's rollback is to reroute users
  back to it[^fowler-canary-release].

## Workflows affected

Each catalog row holds the workflow's own definition; this page links them only.

- [Data model and migration plan](workflow-catalog.html#W10) (see [Design](design.html)): the data
  changes a part needs.
- [Data change execution](workflow-catalog.html#W16) (see [Deploy](deploy.html)): running them.
- [Decommission and data disposal](workflow-catalog.html#W31) (see [Operate](operate.html)):
  retiring each old part and its data.

[Design conformance](design-conformance.html) checks a plan against the decisions on record; as
recommended practice, the target architecture and each transitional component, with its planned
removal, are recorded there. [Deploy verification](deploy-verification.html) is where a canary of a
new part is judged.

## Related

- [Full feature flow](full-feature-flow.html): the default this project type differs from.
- [Brownfield](brownfield.html), [Migration and rollback](migration-and-rollback.html) and
  [Greenfield](greenfield.html): neighbouring kinds of work.
- [Risk tier](risk-tier.html): likelihood and impact of a change.
- Phases: [Design](design.html), [Deploy](deploy.html), [Release](release.html) and
  [Operate](operate.html).
- Workflows: [Design conformance](design-conformance.html) and
  [Deploy verification](deploy-verification.html).
- Core: [Adapters](adapters.html), which apply the same translating role to tools, and the
  [Rule registry](rule-registry.html).
- Terminology: [strangler fig application](glossary.html#strangler-fig-application), after Martin
  Fowler[^fowler-strangler-fig]; [anticorruption layer](glossary.html#anticorruption-layer), after
  Eric Evans[^evans-ddd-reference]; [seam](glossary.html#seam)[^fowler-legacy-seam];
  [dark launching](glossary.html#dark-launching)[^fowler-dark-launching];
  [canary release](glossary.html#canary-release)[^fowler-canary-release].

## Sources

- Strangler fig application and the case for gradual replacement: Martin Fowler, "Strangler
  Fig"[^fowler-strangler-fig].
- Activities, delivery strategies, retirement, Revert to Source and Stop the World cutover: Ian
  Cartwright, Rob Horn and James Lewis, "Patterns of Legacy Displacement"[^cartwright-legacy-displacement],
  and their pages on Transitional Architecture[^cartwright-transitional-architecture], Legacy
  Mimic[^cartwright-legacy-mimic] and Feature Parity[^cartwright-feature-parity].
- Seams: Martin Fowler[^fowler-legacy-seam]. Anticorruption layer: Eric Evans[^evans-ddd-reference].
- Comparing old and new: the Thoughtworks Technology Radar[^tw-parallel-run-reconciliation]; Martin
  Fowler on dark launching[^fowler-dark-launching]; Danilo Sato on canary
  release[^fowler-canary-release]. Measure of a risk: the ISTQB glossary[^istqb-risk-level].
- This site's framing and recommended practice, which no public source states: how the project type
  is recognised; kept behaviour as registered rules; the agent's and the person's parts; equivalence
  evidence and retirement as gates; long overlap and data movement as risk factors; and recording
  transitional components with their planned removal.
