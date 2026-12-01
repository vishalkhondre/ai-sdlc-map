---
id: full-feature-flow
type: context-variant
band: context
map_box: Full feature
title: Full feature flow
summary: The default flow of this site, in which new functionality is specified and designed before code, then built, verified, released and run, and the reference against which every other kind of change is described by what it changes.
key_terms: [ai-sdlc, lifecycle-levels, definition-of-ready, definition-of-done, traceability-spine, acceptance-criteria, invest, workflow, gate, release-toggle, risk-tier, export-example]
sources: [safe-features, safe-story, wake-invest, scrum-guide-2020, istqb-acceptance-criteria, agile-alliance-dor, fowler-feature-toggles, dora-continuous-delivery, istqb-risk-level, istqb-rbt, dora-small-batches, gotel-finkelstein-1994]
related: [lifecycle-levels, idea, specification, design, develop-build-qa, deploy, release, operate, definition-of-ready-and-done, traceability-spine, intake-and-triage, spec-readiness, design-conformance, pull-request-verification, release-readiness, deploy-verification, incident-feedback, workflows, bug-fix-and-hotfix, trivial-and-config-changes, spike-and-research, refactor-and-tech-debt, dependency-and-cve-fix, migration-and-rollback, risk-tier, web-and-cloud-apps]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A full feature is a change that adds new functionality and carries it through the whole delivery
lifecycle: it is specified and designed before any code is written, then built, verified, released
and run in production. In an AI SDLC (the software development lifecycle with AI agents doing part
of the work), this is the flow that the site's pages describe by default. Each phase page, from
[Idea](idea.html) and [Specification](specification.html) through [Design](design.html),
[Develop, Build and QA](develop-build-qa.html), [Deploy](deploy.html) and [Release](release.html) to
[Operate](operate.html), assumes a full feature unless it says otherwise. How the same work looks at
the portfolio, train and team altitudes is on [Lifecycle levels](lifecycle-levels.html). No public
source names a "default flow"; the term describes how this site is organised, and the other kinds of
change are each described by how they differ from it.

The nearest public definition comes from the Scaled Agile Framework (SAFe), published by Scaled
Agile, Inc., which defines a feature as "solution functionality that delivers business value,
fulfills a stakeholder need", sized for one train (a team of agile teams) to deliver within one planning
cycle. In SAFe, teams then split features into stories that are implemented, integrated, tested and
demonstrated[^safe-features], and a feature sits between larger items (epics and capabilities) and
smaller ones (stories)[^safe-story]. The flow is not limited to behaviour users see. SAFe has
product management define features and the system architect define enablers[^safe-features].

A change is recognisable as a full feature when it cannot go straight to code: it needs a
specification with acceptance criteria, the criteria a work product must satisfy to be accepted by
its stakeholders[^istqb-acceptance-criteria], and a design decision about how it is to be built.
The stories it is split into can be checked against INVEST, Bill Wake's checklist for a good
story: independent, negotiable, valuable, estimable, small and testable. Wake's test for "testable"
is that the need is understood well enough that a test could be written for it[^wake-invest].

The running example of this site, the customer-record export, is a hypothetical feature that lets
users export customer records. Every phase and workflow page follows it through this flow, and the
walk from requirement to incident is on
[Traceability spine](traceability-spine.html#the-customer-record-export-left-to-right-and-back).

## What changes

Against itself, nothing changes: this page is the reference. Each other flow on the map is set out
by the kind of change it makes to this default.

- [Bug fix and hotfix](bug-fix-and-hotfix.html): a fault is reproduced first and the reproducing test
  becomes the independent basis for the fix; the [hotfix](bug-fix-and-hotfix.html#hotfix) is the same change on
  the expedited path.
- [Trivial and configuration changes](trivial-and-config-changes.html): how much a change needs is
  decided by analysing its impact.
- [Spike and research](spike-and-research.html): the output is learning that reaches the backlog,
  not a shipped capability.
- [Refactor and technical debt](refactor-and-tech-debt.html): the gate is that behaviour stays
  unchanged.
- [Dependency and CVE fix](dependency-and-cve-fix.html): a dependency is updated, routinely or for a
  published vulnerability.
- [Migration and rollback](migration-and-rollback.html): a change moves data or schema under a
  running system.

The flow is one axis of a change; the kind of product is another. The product type the site's pages
assume alongside this flow is described on [Web and cloud apps](web-and-cloud-apps.html).

## Gates that move

A gate is a check that runs on the output of a step and can stop it ([gate](glossary.html#gate)).
The default holds six kinds of gate, named here in the order the published pages place them along
the work, so that each other flow page can say which kind it moves, adds or relaxes:

1. readiness of the item, a [Definition of Ready](definition-of-ready-and-done.html#definition-of-ready),
   the criteria a user story must meet before it is accepted into the coming
   iteration[^agile-alliance-dor], settled at [specification readiness](spec-readiness.html);
2. conformance of the design with recorded decisions, before code
   ([design conformance](design-conformance.html));
3. required checks on one revision before it joins the mainline
   ([pull-request verification](pull-request-verification.html));
4. done, a [Definition of Done](definition-of-ready-and-done.html#definition-of-done) for the item
   and the increment; the Scrum Guide says that the moment a backlog item meets it, "an Increment is
   born"[^scrum-guide-2020];
5. readiness of a release candidate fixed at one revision ([release readiness](release-readiness.html));
6. verification after deployment, with a way back ([deploy verification](deploy-verification.html)).

Release is a decision of its own, apart from deployment. Pete Hodgson calls release toggles the most
common way to implement "the Continuous Delivery principle of separating [feature] release from
[code] deployment"[^fowler-feature-toggles], so a feature can be deployed before it is exposed and
the release gate read later for the same revision. None of these gates implies releasing rarely:
DORA defines continuous delivery as "the ability to release changes of all kinds on demand quickly,
safely, and sustainably"[^dora-continuous-delivery]. Treating these six kinds as the reference, and
describing the other flows only by how they move one of them, is this site's recommended practice;
which checks run inside each kind still follows the risk tier.

## Risk tier

The site fixes no number of tiers and no set of gates per tier. A risk's level is "the measure of a
risk defined by risk impact and risk likelihood"[^istqb-risk-level], and risk-based testing bases
the selection, prioritisation and use of test activities on the kinds and levels of risk
involved[^istqb-rbt]. How a team sets its tiers
is on [Risk tier](risk-tier.html).

What raises the risk of a feature is what it touches. The customer-record export reads customer data
under the access rule R-042 and can produce large result sets under the volume-limit rule R-017, so
its pull requests run the required access check for R-042 and the 50k-row load scenario for R-017
([traceability spine](traceability-spine.html), [evidence schema](evidence-schema.html)). What
lowers it is the absence of those things: a change to the export button's label touches no customer
data, no rule and no load, and runs only the checks every change runs
([Workflows](workflows.html#risk-tiers-same-definition-different-cost)). The R-042 access check earns its
place on the export's first pull request, where a background worker with a broader query than the
request path fails it before a reviewer has to spot it
([how a recurring review finding became a check](harness-engineering.html)).

## Workflows affected

A full feature normally passes through all seven workflow pages, given here in the catalog's order:
[intake and triage](intake-and-triage.html), [specification readiness](spec-readiness.html),
[design conformance](design-conformance.html),
[pull-request verification](pull-request-verification.html),
[release readiness](release-readiness.html), [deploy verification](deploy-verification.html) and
[incident feedback](incident-feedback.html). Each workflow's own decision, trigger and checks are
on its page and in the [workflow catalog](workflow-catalog.html); how any workflow is defined is on
[Workflows](workflows.html).

A large feature keeps moving through these workflows when it is cut small. DORA advises breaking
work down "into work units that can be completed independently and in short timeframes", and to
"decompose the work into small features that allow for rapid development, rather than developing
complex features on branches and releasing them infrequently". It adds: "This discipline is
especially important when using AI coding assistants."[^dora-small-batches] Release toggles let
the parts ship before the whole is ready: Hodgson says they "allow incomplete and un-tested
codepaths to be shipped to production as latent code" and "enable trunk-based development for teams
practicing Continuous Delivery", and he advises teams to treat toggles as inventory that carries a
cost[^fowler-feature-toggles].

Each workflow leaves a record, and together the records let a feature be followed in both
directions. Gotel and Finkelstein define requirements traceability as "the ability to describe and
follow the life of a requirement, in both a forwards and backwards
direction"[^gotel-finkelstein-1994]. The chain of records a full feature leaves is set out on
[Traceability spine](traceability-spine.html).

## Related

- [Lifecycle levels: portfolio, train and team](lifecycle-levels.html): the three altitudes of one
  lifecycle.
- Phases: [Idea](idea.html), [Specification](specification.html), [Design](design.html),
  [Develop, Build and QA](develop-build-qa.html), [Deploy](deploy.html), [Release](release.html)
  and [Operate](operate.html).
- [Definition of Ready and Definition of Done](definition-of-ready-and-done.html): what an item meets
  before work starts and when it is finished.
- [Traceability spine](traceability-spine.html): the records a feature leaves, linked in both
  directions.
- Workflows: [Intake and triage](intake-and-triage.html),
  [Specification readiness](spec-readiness.html), [Design conformance](design-conformance.html),
  [Pull-request verification](pull-request-verification.html),
  [Release readiness](release-readiness.html), [Deploy verification](deploy-verification.html),
  [Incident feedback](incident-feedback.html), and [Workflows](workflows.html) for how each is
  defined.
- Other flows: [Bug fix and hotfix](bug-fix-and-hotfix.html),
  [Trivial and configuration changes](trivial-and-config-changes.html),
  [Spike and research](spike-and-research.html),
  [Refactor and technical debt](refactor-and-tech-debt.html),
  [Dependency and CVE fix](dependency-and-cve-fix.html) and
  [Migration and rollback](migration-and-rollback.html).
- [Risk tier](risk-tier.html) and [Web and cloud apps](web-and-cloud-apps.html).
- Terminology: [INVEST](glossary.html#invest), [acceptance criteria](glossary.html#acceptance-criteria),
  [release toggle](glossary.html#release-toggle) and [the export example](glossary.html#export-example).

## Sources

- Features, enablers and the tiers of work items: Scaled Agile, Inc., on features and
  capabilities[^safe-features] and on stories[^safe-story].
- Story qualities: Bill Wake on INVEST[^wake-invest]; acceptance criteria: the ISTQB
  glossary[^istqb-acceptance-criteria].
- Readiness for selection, Done and the increment: the 2020 Scrum Guide by Ken Schwaber and Jeff
  Sutherland[^scrum-guide-2020]; the Definition of Ready: Agile Alliance[^agile-alliance-dor].
- Separating release from deployment, latent code and toggle inventory: Pete Hodgson on feature
  toggles[^fowler-feature-toggles].
- Continuous delivery and small batches: DORA[^dora-continuous-delivery][^dora-small-batches].
- Risk level and risk-based testing: the ISTQB glossary[^istqb-risk-level][^istqb-rbt].
- Requirements traceability: Gotel and Finkelstein (1994)[^gotel-finkelstein-1994].
- This site's organisation and recommended practice, which no public source states: the full feature
  as the default flow and the other flows described by difference; enablers taking the same path;
  the six gate kinds as one reference set; and describing other flows by the gate kind they move.
