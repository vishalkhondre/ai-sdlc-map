---
id: spike-and-research
type: context-variant
band: context
map_box: "Spike / research"
title: Spike and research
summary: The spike as Extreme Programming and SAFe each describe it, how what it learns reaches an estimate, the backlog or a recorded decision, and which gates it never reaches.
key_terms: [ai-sdlc, spike, architecture-decision-record, knowledge-base, risk-tier, sandbox]
sources: [fowler-xp-bliki, xp-rules, xp-rules-spike, safe-spikes, safe-glossary, safe-enablers, safe-team-backlog, fowler-adr-bliki, tw-radar-adr, tw-radar-genai-ui-prototyping, istqb-risk-level, nist-800-53, owasp-ai-agent-security-cs]
related: [full-feature-flow, risk-tier, idea, specification, design, intake-and-triage, spec-readiness, design-conformance, pull-request-verification, release-readiness, deploy-verification, work-tracking-and-knowledge-base, delivery-templates, tool-access-and-isolation, safe-reference-model]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A spike is a piece of work that answers a question before a team commits to building: whether a
technical approach works, what a requirement means, or how large an item is. In an AI SDLC (the software development lifecycle with AI agents
doing part of the work), this page treats the spike as a flow of its own and sets it against the
[full feature flow](full-feature-flow.html). Two public frameworks describe it, each in its own terms.

Extreme Programming (XP) is "a software development methodology developed primarily by Kent
Beck"[^fowler-xp-bliki], and its published rules include "Create spike solutions to reduce
risk"[^xp-rules]. Don Wells's XP rules site says: "A spike solution is a very simple program to explore
potential solutions." The program addresses only the problem under examination "and ignore[s] all
other concerns"; its goal is to lower the risk of a technical problem or to make a user story's
estimate more reliable; and "Most spikes are not good enough to keep, so expect to throw it
away"[^xp-rules-spike].

The Scaled Agile Framework (SAFe), published by Scaled Agile, Inc., says spikes were "Defined
initially in Extreme Programming (XP)" and that "Spikes are a type of SAFe Enabler Story", covering
"activities such as exploration, architecture, infrastructure, research, design, and
prototyping"[^safe-spikes]. SAFe defines enablers as backlog items that extend the architectural runway
of a solution or improve the performance of the development value stream[^safe-enablers], and its
glossary calls a spike "a type of exploration Enabler Story that gains the knowledge necessary to
reduce the risk of a technical approach"[^safe-glossary].

No public source compares the two. Read side by side, XP's spike is a program written to answer one
technical or estimating question and then discarded; SAFe's is a backlog item of a defined type,
"estimated, implemented and demonstrated" like other stories[^safe-spikes], whose work may be research
or design as well as code. This site recommends that a team using the word says which sense it means.

## What changes

The full feature flow carries a change through to release and operation. A spike stops before any
code is meant to be kept: XP expects the program to be thrown away[^xp-rules-spike], and SAFe states
the purpose as knowledge[^safe-spikes]. What changes is where that answer goes.

**To an estimate.** XP names a more reliable user-story estimate[^xp-rules-spike]. SAFe names
estimating new features and capabilities, with insight into splitting them into smaller pieces, and
its glossary adds clarifying a requirement[^safe-spikes][^safe-glossary]. The result lands on the
ordered, sized item that the [Idea](idea.html) phase produces.

**To the backlog.** In SAFe the spike is itself a story, held in the Team Backlog, "a Kanban system
that is used to capture and manage the user stories and enablers intended to enhance the
solution"[^safe-team-backlog]. Enablers are "treated and managed similarly to customer-facing backlog
items"[^safe-enablers]. Where a team's backlog and its written knowledge live is on
[Work tracking and knowledge base](work-tracking-and-knowledge-base.html).

**To a judgement on larger work.** SAFe also uses spikes for feasibility analysis that helps determine
the viability of epics, and for primary research into a new technology or domain[^safe-spikes].

**To a recorded decision.** Martin Fowler describes an architecture decision record as "a short
document that captures and explains a single decision relevant to a product or ecosystem", which
should "explicitly list all the serious alternatives that were considered"[^fowler-adr-bliki];
Thoughtworks recommends keeping such records in source control alongside the code[^tw-radar-adr]. No
source says a spike must end in one. This site recommends that a spike which settles a design choice
leaves an [architecture decision record](glossary.html#architecture-decision-record) naming the options
it tried, in the shape set out on [Delivery templates](delivery-templates.html#architecture-decision-record).

Agents change how quickly options can be tried. The Thoughtworks Technology Radar describes product
managers using generative AI to "generate interactive, user-testable prototypes directly from text
prompts", calls them "'throwaway' prototypes" that "trade polish for rapid learning", and warns that
"teams should take care not to let these tools replace the research process
itself"[^tw-radar-genai-ui-prototyping]. That entry concerns interface prototypes, not technical spikes,
and no public source found describes coding agents running them. This site's recommended practice is
that an agent builds the throwaway program and a person records the decision.

## Gates that move

The gates of the default flow, by kind, are on [Full feature flow](full-feature-flow.html#gates-that-move).
A spike feeds two of them. [Specification readiness](spec-readiness.html) asks that every open question
on a specification is recorded and either settled or accepted as open, and a spike is one way to settle
such a question. [Design conformance](design-conformance.html) checks a planned approach against the
architecture decisions already on record, so a decision record that a spike leaves is one of the things
that gate reads. Using a spike's answer at these two gates is this site's recommended practice; no public
source ties spikes to them.

The spike's own work is checked when it is shown: in SAFe, spikes are "estimated, implemented and
demonstrated" like other stories[^safe-spikes]. This site recommends that the check on a spike is
whether it answered the question it was given.

If spike code would ship after all, no source says what then happens. This site's recommended practice
is to treat it as a new change that enters the full feature flow at its start and meets each of that
flow's gates, because the program was built to ignore all concerns but one[^xp-rules-spike].

## Risk tier

A risk's level is "the measure of a risk defined by risk impact and risk likelihood"[^istqb-risk-level].
How a team sets its own [risk tier](glossary.html#risk-tier) is on [Risk tier](risk-tier.html); what
follows is what moves likelihood or impact for spike work. No source cited here calls spikes low risk.

**Spike code reaching production raises it.** The program ignores every concern but the question, and
most spikes are not good enough to keep[^xp-rules-spike].

**A polished prototype raises it.** The Radar says "higher fidelity can lead to misplaced focus on small
details or unrealistic expectations about production effort"[^tw-radar-genai-ui-prototyping].

**Live data raises it.** NIST SP 800-53 control SA-3(2) asks organisations to "Approve, document, and
control the use of live data in preproduction environments" and to protect those environments "at the
same impact or classification level as any live data in use"[^nist-800-53]. On this site's reading, an
environment built for a spike is such a preproduction environment.

**An agent exploring without bounds raises it.** OWASP's agent guidance says not to let an agent
execute arbitrary code without sandboxing[^owasp-ai-agent-security-cs]. How a run is bounded is under
[sandboxes](tool-access-and-isolation.html#sandboxes), and why credentials arrive at run time rather
than being built in is under [secrets](tool-access-and-isolation.html#secrets).

**A bounded question lowers it.** A spike addresses only the problem under
examination[^xp-rules-spike], and both frameworks state its purpose as reducing
risk[^xp-rules-spike][^safe-spikes]. Treating a narrow, written question as lowering the tier is this
site's recommended practice.

## Workflows affected

The spike as a delivery workflow, with its decision, checks, people and evidence, is catalog row
[W07](workflow-catalog.html#W07); this page does not restate it. The [Specification](specification.html)
phase lists that row for whenever the phase needs it, and the
[Intake and triage](intake-and-triage.html) and [Specification readiness](spec-readiness.html) pages
link it too.

A spike's answer feeds specification readiness, as a settled question, and design conformance, as a
recorded decision. The workflows after them, from pull-request verification onward, run only if spike
code is promoted into a real change. How any workflow is defined is on [Workflows](workflows.html).

## Related

- [Full feature flow](full-feature-flow.html): the default this flow differs from.
- [Risk tier](risk-tier.html): how a team classifies a change by likelihood and impact.
- Phases: [Idea](idea.html), [Specification](specification.html) and [Design](design.html).
- Workflows: [Intake and triage](intake-and-triage.html),
  [Specification readiness](spec-readiness.html), [Design conformance](design-conformance.html) and
  catalog row [W07](workflow-catalog.html#W07).
- [Work tracking and knowledge base](work-tracking-and-knowledge-base.html): where backlog items and
  written knowledge are kept.
- [Delivery templates](delivery-templates.html): the shape of a decision record.
- [Tool access and isolation](tool-access-and-isolation.html): sandboxes, permissions and secrets for
  agent runs.
- [How SAFe's levels and events map onto this site](safe-reference-model.html), including continuous
  exploration.
- Terminology: [spike](glossary.html#spike),
  [architecture decision record](glossary.html#architecture-decision-record), [risk tier](glossary.html#risk-tier) and [sandbox](glossary.html#sandbox).

## Sources

- Extreme Programming and Kent Beck: Martin Fowler's bliki[^fowler-xp-bliki]. The spike rule, its
  definition, scope, goal and disposal: Don Wells, the XP rules site[^xp-rules][^xp-rules-spike].
- SAFe's spike, its purposes and its handling as a story: Scaled Agile, Inc., on spikes[^safe-spikes],
  enablers[^safe-enablers] and the Team Backlog[^safe-team-backlog], and the SAFe
  glossary[^safe-glossary].
- Architecture decision records: Martin Fowler[^fowler-adr-bliki] and the Thoughtworks Technology
  Radar[^tw-radar-adr]. Generative-AI prototypes: the Thoughtworks Technology
  Radar[^tw-radar-genai-ui-prototyping].
- Risk level: the ISTQB glossary[^istqb-risk-level]. Live data in preproduction: NIST SP 800-53
  Rev. 5[^nist-800-53]. Sandboxing agents: the OWASP AI Agent Security Cheat
  Sheet[^owasp-ai-agent-security-cs].
- This site's recommended practice, which no public source states: the comparison of the two senses
  and naming the sense in use; a decision record from a spike that settles a design choice; an agent
  building the throwaway program while a person records the decision; treating promoted spike code as
  a new change; reading spike environments as preproduction; a bounded question as lowering the tier;
  the two gates a spike's answer feeds; and checking a spike by whether it answered its question.
