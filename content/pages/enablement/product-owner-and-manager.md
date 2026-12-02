---
id: product-owner-and-manager
type: concept
band: enablement
map_box: "Product owner and product manager"
title: Product owner and product manager
summary: The Product Owner accountability as the 2020 Scrum Guide states it and product management as SAFe and product-management writers describe it, side by side and each credited, with where the two meet, where they differ, and where the role appears when agents write backlog items and specifications.
key_terms: [ai-sdlc, product-owner, agile-release-train, definition-of-done, specification-readiness, definition-of-ready, export-example]
sources: [scrum-guide-2020, safe-product-owner, safe-product-management, safe-art, safe5-product-owner, safe-cdp, istqb-acceptance-criteria, svpg-four-big-risks, svpg-pm-vs-po, scrumorg-po-vs-pm, safe-ai-native-teams, spec-kit, oasis-soa-rm, nist-800-53]
related: [specification, spec-readiness, idea, intake-and-triage, definition-of-ready-and-done, lifecycle-levels, safe-reference-model, rule-registry, workflows, software-factory, skills-and-evals, separation-of-duties-and-approval, sdd-frameworks, scrum-and-kanban-teams]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

The product owner and the product manager are two published descriptions of who is accountable for
what a product is for and what is built next. In Scrum, "The Product Owner is accountable for
maximizing the value of the product resulting from the work of the Scrum Team", and "The Product
Owner is one person, not a committee", in the words of the 2020 Scrum Guide by Ken Schwaber and Jeff
Sutherland[^scrum-guide-2020]. In the Scaled Agile Framework (SAFe), published by Scaled Agile, Inc.,
"Product Management is the function responsible for defining desirable, viable, feasible, and
sustainable solutions that meet customer needs and supporting development across the product life
cycle"[^safe-product-management]. SAFe keeps a Product Owner as well: "the Agile team member primarily
responsible for maximizing the value delivered by the team by ensuring that the team backlog is
aligned with customer and stakeholder needs"[^safe-product-owner]. Outside SAFe, Marty Cagan of the
Silicon Valley Product Group makes the product manager "overall accountable for the product's
outcomes"[^svpg-four-big-risks]. This page sets these descriptions side by side, each in its source's
terms, for teams working in an AI SDLC (the software development lifecycle with AI agents doing part
of the work) and for teams without agents alike. It neither merges them into one role nor chooses
between them.

## Why it matters

The Scrum Guide ties the role to authority over the backlog. "For Product Owners to succeed, the
entire organization must respect their decisions", and those decisions are "visible in the content
and ordering of the Product Backlog, and through the inspectable Increment at the Sprint Review".
Anyone else who wants the backlog changed "can do so by trying to convince the Product
Owner"[^scrum-guide-2020]. The authority reaches the Sprint itself: a Sprint may be cancelled when its
Sprint Goal becomes obsolete, and "Only the Product Owner has the authority to cancel the
Sprint"[^scrum-guide-2020].

SAFe places the role at the edge between a team and the people it serves, calling the Product Owner
the "voice of the customer" on the Agile Team, one who "acts as a bridge between an Agile Team and its
customers"[^safe-product-owner].

When the role is unclear, practitioners describe what goes wrong. Cagan, writing in 2011 about
companies that divide the product role between two people, warns that the division can leave no clear
owner, with neither person taking responsibility for the product[^svpg-pm-vs-po]. Mary Iqbal, writing
for Scrum.org, says such a split "risks disconnecting customer needs from execution if collaboration is
weak"[^scrumorg-po-vs-pm].

## How it works

The first four sub-sections follow the sources: the Scrum Guide, SAFe's page on the Product Owner,
SAFe's page on Product Management, and product-management writing outside SAFe. The rest compare them,
turn to work that agents draft, and follow the site's running example.

### The Product Owner in the Scrum Guide

The Scrum Team "consists of one Scrum Master, one Product Owner, and Developers", and "Within a Scrum
Team, there are no sub-teams or hierarchies"[^scrum-guide-2020]. The Guide leaves the method open: how
the Product Owner maximizes value "may vary widely across organizations, Scrum Teams, and
individuals"[^scrum-guide-2020].

What the Guide does fix is accountability for effective Product Backlog management, which in its own
words and order includes[^scrum-guide-2020]:

- developing and explicitly communicating the Product Goal;
- creating and clearly communicating Product Backlog items;
- ordering Product Backlog items;
- ensuring that the Product Backlog is transparent, visible and understood.

The Product Goal "describes a future state of the product which can serve as a target for the Scrum
Team to plan against" and is "the long-term objective for the Scrum Team". The Product Backlog that
holds it is "an emergent, ordered list of what is needed to improve the product". "The Product Owner
may represent the needs of many stakeholders in the Product Backlog", yet remains one person. In Sprint
Planning the Product Owner "proposes how the product could increase its value and utility in the
current Sprint", and the Developers select items "through discussion with the Product
Owner"[^scrum-guide-2020]. Sizing stays with the Developers who will do the work[^scrum-guide-2020].

The Product Owner may carry out the backlog work or delegate it, and stays accountable either way; the
Guide's sentence is quoted under [Human decision](intake-and-triage.html#human-decision) on the Intake
and triage page.

### The Product Owner in SAFe

SAFe's description ties the team backlog to the organisation's aims. The Product Owner represents "the
needs of end-users and the business" and "aligns the Agile Team's efforts with the organization's
strategic goals". An effective Product Owner "manages relationships, synthesizes data, maintains
business alignment in the team backlog, and communicates with various stakeholders", and decides which
work matters most to reach business goals. SAFe adds: "For most organizations moving to Agile, this is
a new, full-time role for each Agile Team"[^safe-product-owner].

SAFe places the role inside a wider function. Product Owners "are part of the larger Product
Management function and maintain alignment with the Solution Vision", and "Together with Product
Management, they ensure that product strategy and implementation remain connected across
teams"[^safe-product-owner]. The page's sections on responsibilities and working partners sit behind a
login, and this page draws nothing from them.

An earlier edition of the framework, SAFe 5, lists accepting stories among the Product Owner's work on
the team backlog: "The PO works with the team to agree on accepted story completion", with reference to
acceptance criteria[^istqb-acceptance-criteria], acceptance tests and the Definition of Done[^safe5-product-owner]. The readable
part of the current SAFe page does not repeat it[^safe-product-owner]. The 2020 Scrum Guide has no
acceptance step at all: an item is done when it meets the
[Definition of Done](glossary.html#definition-of-done), and the Sprint Review exists "to inspect the
outcome of the Sprint and determine future adaptations"[^scrum-guide-2020]. Acceptance of stories by
the product owner is therefore a SAFe description, not a Scrum accountability.

### Product Management in SAFe

Product Management "is responsible for leading product strategy, vision, and roadmapping across the
ART"[^safe-product-management], the Agile Release Train, which SAFe defines as "a long-lived team of
Agile teams that incrementally develops, delivers, and often operates one or more solutions in a
development value stream"[^safe-art]. Product Managers "manage and prioritize the ART backlog,
collaborate with cross-functional teams, and leverage the continuous delivery pipeline to release value
in response to market needs"; SAFe describes that pipeline on a page of its own[^safe-cdp]. They "get insights from Agile Teams" to "make strategic decisions about
the product", and "bridge the gap between customer desires, market trends, and organizational
capabilities"[^safe-product-management].

SAFe treats it as a function rather than a single post: "Product Managers usually fulfill this
function", and "More than one Product Manager may be needed for a single ART". The readable text names
the System Architect, the Release Train Engineer and Business Owners as partners and does not mention
Product Owners; its section on responsibilities sits behind a login[^safe-product-management].

### Product management outside SAFe

In "The Four Big Risks", Cagan names value, usability, feasibility and business viability as the risks
a product effort has to address, and assigns them: value and viability to the product manager,
usability to the product designer, and feasibility to the product lead engineer[^svpg-four-big-risks].
The set of risks and their assignment are his, not a standard.

In a 2011 article, Cagan describes a common division in which one person, called the product manager,
works with customers and stakeholders, and another, called the product owner, works with the
development team and the backlog. He argues instead for product people who "can cover both aspects of
the role"[^svpg-pm-vs-po]. Iqbal, writing for Scrum.org in 2025, reports that many companies add a
Product Manager "alongside—or instead of—a Product Owner". In that arrangement the product manager
handles "market research, competitive analysis, and strategy" and the product owner "focuses on the
development team, refining the backlog"[^scrumorg-po-vs-pm]. Both are practitioner views, not framework
rules.

### Where the descriptions meet and where they differ

They differ in scope. The Scrum Guide's Product Owner is one person within one Scrum
Team[^scrum-guide-2020]. SAFe's Product Management is a function across an Agile Release Train that may
need more than one Product Manager[^safe-product-management].

They meet in SAFe's own account, which places Product Owners inside the Product Management function
and makes the two jointly responsible for keeping strategy and implementation connected across
teams[^safe-product-owner]. Each holds a backlog at its own level: the Product Owner the team
backlog[^safe-product-owner], Product Management the ART backlog[^safe-product-management]. The two
practitioner sources agree that dividing the product role is common and that the division carries a
risk, of no clear owner or of customer needs drifting apart from delivery[^svpg-pm-vs-po][^scrumorg-po-vs-pm].

None of the sources read for this page divides decision rights between the two titles or sets an
approval chain between them, and this site sets none. That is for each organisation to define, as the
controls on [Separation of duties and change approval](separation-of-duties-and-approval.html#what-the-controls-leave-to-the-organisation)[^nist-800-53]
ask of decision rights generally.

### Backlog items and specifications written by agents

Public guidance at the level of these roles is thin. SAFe's page on AI-native teams says such teams
"prioritize accountability for automated solutions and maintain rigorous quality control over all
outputs", and that team members keep control "through a human-in-the-loop approach, reviewing AI
outputs"[^safe-ai-native-teams]. The page speaks of the team and does not name the Product Owner or
Product Management. No source read for this page gives these roles a duty specific to agent-drafted
work.

### The customer-record export

The site's running example is a hypothetical feature that lets users export customer records. The
questions it leaves open are which records, which fields, how large exports behave, what happens on
failure and what is audited
([Lifecycle levels](lifecycle-levels.html#the-export-example-across-the-levels)). Its specification
does not yet say which roles may export which records. That question is recorded as open and settled
before planning, within the access rule R-042 ([Specification](specification.html#ai-assisted-practice)).
An agent handed the specification with the access rule still open stops and asks rather than choosing a
rule, one of the evaluation cases on [Skills with evals](skills-and-evals.html).

## Where it sits on the map

The box "Product owner and product manager" sits in the "People & roles" column of the enablement
band, band 4, which holds the tools, people and the operating model that agent-assisted delivery
relies on. The role appears in the flow in the lifecycle band: in the [Specification](specification.html#roles)
phase, whose Roles section names the product owner, and in the
[Specification readiness](spec-readiness.html) workflow, whose decider is named in catalog row
[W04](workflow-catalog.html#W04). Before that, the [Idea](idea.html) phase and the
[Intake and triage](intake-and-triage.html) workflow cover how work enters the backlog and is ordered,
and [Definition of Ready and Definition of Done](definition-of-ready-and-done.html) covers readiness
criteria. The team and train levels at which SAFe's two roles work are described on
[Lifecycle levels](lifecycle-levels.html) and the [page mapping SAFe to this site](safe-reference-model.html).
In the core band, the [Rule registry](rule-registry.html) keeps rules such as R-042 that a product
owner's answers must respect, with their owners, and [Workflows](workflows.html) describes the unit in
which an agent proposes and a named person decides.

## Pitfalls

- **A committee in the role.** The Scrum Guide says the Product Owner is one person, not a
  committee[^scrum-guide-2020]. Sign: the backlog order changes only after a group meets, and no one can
  say who decided it.
- **Delegation read as a transfer of accountability.** The Product Owner may delegate the backlog work
  and remains accountable for it[^scrum-guide-2020]. Sign: the product owner cannot explain why a
  delegated item is in the backlog or why it sits where it does.
- **A split with no owner.** Cagan warns that dividing the product role can leave neither person taking
  responsibility for the product[^svpg-pm-vs-po]. Sign: a question about what a feature is for passes
  between two people and comes back unanswered.
- **The product owner as backlog clerk.** Iqbal warns against treating the Product Owner "as a backlog
  administrator rather than an accountable leader", which slows decisions[^scrumorg-po-vs-pm]. Sign:
  the product owner records items that others decided, and questions wait for someone else.
- **One framework's terms read into another.** SAFe's Product Management works across a train, the
  Scrum Guide's Product Owner within one team[^safe-product-management][^scrum-guide-2020]. Sign: a
  Scrum Team expects its Product Owner to set strategy for several teams, or a train expects a team's
  Product Owner to hold the train's backlog.

## Related

- [Specification](specification.html) and [Specification readiness](spec-readiness.html): where the
  product owner's answers enter the specification and where readiness is decided.
- [Idea](idea.html) and [Intake and triage](intake-and-triage.html): how work enters and is ordered in
  the backlog, and the Scrum Guide's sentence on delegation.
- [Definition of Ready and Definition of Done](definition-of-ready-and-done.html): readiness and
  completion criteria.
- [Lifecycle levels: portfolio, train and team](lifecycle-levels.html) and [SAFe reference model](safe-reference-model.html): the
  team, train and portfolio levels, and SAFe set against this site as a reference model in OASIS's sense[^oasis-soa-rm].
- [Rule registry](rule-registry.html) and [Workflows](workflows.html): rule owners, and the unit in
  which an agent proposes and a person decides.
- [Software factory](software-factory.html) and [Skills with evals](skills-and-evals.html): the
  running example across workflows and the agent that stops on an open question.
- [Separation of duties and change approval](separation-of-duties-and-approval.html): why decision
  rights between titles are left to each organisation.
- [Spec-driven development frameworks](sdd-frameworks.html)[^spec-kit] and
  [Scrum and Kanban teams on a train](scrum-and-kanban-teams.html): toolkits that structure the
  specifications coding agents work from, and the teams and backlogs a product owner works with.
- Terminology: [Product owner](glossary.html#product-owner),
  [Agile Release Train](glossary.html#agile-release-train),
  [Definition of Done](glossary.html#definition-of-done),
  [Specification readiness](glossary.html#specification-readiness),
  [Definition of Ready](glossary.html#definition-of-ready) and
  [The export example](glossary.html#export-example).

## Sources

- The Product Owner accountability, the Scrum Team, the Product Goal and Product Backlog, Sprint
  Planning, Sprint cancellation, the Definition of Done and the Sprint Review: the 2020 Scrum Guide by
  Ken Schwaber and Jeff Sutherland[^scrum-guide-2020].
- The Product Owner and Product Management in SAFe, readable parts only: Scaled Agile, Inc.'s pages on
  the Product Owner[^safe-product-owner], Product Management[^safe-product-management] and the Agile
  Release Train[^safe-art]; story acceptance from the SAFe 5 edition of the Product Owner
  article[^safe5-product-owner]; the Continuous Delivery Pipeline: Scaled Agile, Inc.[^safe-cdp].
- Acceptance criteria: the ISTQB glossary[^istqb-acceptance-criteria].
- Agents and accountability at team level: SAFe's page on AI-native teams[^safe-ai-native-teams].
- Product management outside SAFe: Marty Cagan of the Silicon Valley Product Group on the four big
  risks[^svpg-four-big-risks] and on product manager and product owner[^svpg-pm-vs-po]; Mary Iqbal on
  Scrum.org on the same split[^scrumorg-po-vs-pm].
