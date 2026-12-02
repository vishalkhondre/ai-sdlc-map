---
id: web-and-cloud-apps
type: context-variant
band: context
map_box: "Web / cloud app"
title: Web and cloud applications
summary: Software a team deploys to an environment it runs itself and can change at will, which makes continuous deployment, staged exposure to users and rollback ordinary, and is the product type the site's phase and workflow pages assume.
key_terms: [ai-sdlc, deploy-versus-release, canary-release, release-toggle, dark-launching, service-level-objective, error-budget, risk-tier, export-example]
sources: [nist-800-145, dora-continuous-delivery, fowler-continuous-delivery, humble-farley-cd, fowler-feature-toggles, governor-progressive-delivery, fowler-canary-release, sre-book-reliable-launches, fowler-dark-launching, fowler-blue-green, twelve-factor-build-release-run, sre-workbook-canarying, fowler-parallel-change, deployverif-sre-book-slo, istqb-risk-level, sre-book-release-engineering]
related: [full-feature-flow, risk-tier, deploy, deploy-verification, release, release-readiness, operate, incident-feedback, develop-build-qa, ci-runner-and-change-host, measurement, migration-and-rollback, embedded-and-connected-products, data-and-ml-models, platforms-and-shared-libraries]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A web or cloud application, on this site, is software that a team deploys to an environment it
operates itself and can change whenever it chooses, and that its users reach over a network. NIST's
definition of cloud computing counts broad network access, capabilities "available over the network
and accessed through standard mechanisms", among its essential characteristics[^nist-800-145]. The
product type is recognised by what the team can do once a change has shipped: deploy again, watch the
running service and return to the previous version, without waiting for anyone else to install
anything.

This site's pages on the AI SDLC (the software development lifecycle with AI agents doing part of the
work) assume this product type. [Deploy](deploy.html) and
[Deploy verification](deploy-verification.html) describe a running service that is redeployed,
observed against its objectives and rolled back; [Release](release.html) and [Operate](operate.html)
describe exposing it to users and keeping it in service. The site's running example, the
customer-record export, a hypothetical feature that lets users export customer records, is followed
through those pages as a feature of a product the team deploys and operates itself. Because this is
the default, the other product-type pages,
[Embedded and connected products](embedded-and-connected-products.html),
[Data and ML models](data-and-ml-models.html) and
[Platforms and shared libraries](platforms-and-shared-libraries.html), each describe how delivery
differs from it.

## What changes

The [full feature flow](full-feature-flow.html) is the default sequence of work; this is the default
kind of product it delivers. What follows is what this product type makes possible and the other
product types lose or constrain.

**Deploying whenever the change is ready.** DORA defines continuous delivery as "the ability to
release changes of all kinds on demand quickly, safely, and sustainably", so that teams can release
"at any time—including during normal business hours"[^dora-continuous-delivery]. DORA adds that
continuous delivery "is commonly conflated with continuous deployment, but they are separate
practices"[^dora-continuous-delivery]. In Martin Fowler's words, continuous deployment "means that every change goes through the pipeline and automatically
gets put into production", while continuous delivery means a team is able to deploy frequently "but
may choose not to do it"[^fowler-continuous-delivery]. Jez Humble and David Farley's *Continuous
Delivery* (2010) is a book-length account of the practice[^humble-farley-cd]. How deployment runs in
this lifecycle is on [Deploy](deploy.html).

**Deploying apart from releasing.** A service the team runs can carry new code that users do not yet
see. Pete Hodgson calls release toggles the most common way to implement "the Continuous Delivery
principle of 'separating [feature] release from [code] deployment.'"[^fowler-feature-toggles] The
glossary entry [deploy versus release](glossary.html#deploy-versus-release) states the distinction in
brief, and [Release](release.html) holds the decision to expose a change.

**Exposing a change a part at a time.** A 2018 RedMonk analyst post put forward "progressive
delivery" as a name for "a new basket of skills and technologies concerned with modern software
development, testing and deployment", grouping canarying, feature flags and A/B testing at scale
under it, with observability alongside[^governor-progressive-delivery]. The grouping is the post's own,
not a fixed definition. Public sources describe these ways of exposing a change to users in parts:

- *Canary release*: a technique "to reduce the risk of introducing a new software version in
  production", rolled out to a small subset of users first[^fowler-canary-release].
- *Staged rollout*: Google's SRE book says almost all updates to Google's services "proceed gradually,
  according to a defined process", and that "The first stages of a rollout are usually called
  'canaries'"[^sre-book-reliable-launches]. In a separate example in the same chapter, the upgraded share
  rises in stages "until it reaches 100%"[^sre-book-reliable-launches].
- *Feature toggles*: the same chapter describes frameworks built to "roll out new features gradually
  from 0% to 100% of users" and to revert each change on its own, immediately[^sre-book-reliable-launches];
  Hodgson's operations toggles, kill switches among them, let operators "gracefully degrade non-vital
  system functionality"[^fowler-feature-toggles].

Dark launching tests a change before any user is exposed to it: existing users' actions call the new
or changed back-end behaviour "without the users being able to tell", so the team can "assess the
additional load and performance impacts"[^fowler-dark-launching]. How each is run and judged in this lifecycle is on [Deploy verification](deploy-verification.html)
and [Release](release.html).

**Going back as an ordinary step.** The Twelve-Factor App keeps build, release and run as separate
stages and treats releases as "an append-only ledger": a release "cannot be mutated once it is
created", any change creates a new one, and deployment tools offer a way "to quickly roll back to a
previous release"[^twelve-factor-build-release-run]. Blue-green deployment keeps "two production
environments, as identical as possible", and moves all traffic at once by switching the router to the
new one; this gives "a rapid way to rollback", since the team can "switch the router
back"[^fowler-blue-green]. In a canary release the rollback strategy "is simply to reroute
users back to the old version until you have fixed the problem"[^fowler-canary-release]. The SRE book
describes a change that does not pass its validation period being "automatically rolled
back"[^sre-book-reliable-launches], and the SRE workbook says smaller releases make it "cheaper and
easier to roll back any given release artifact"[^sre-workbook-canarying].

**Where going back stops: data.** Fowler advises that "The trick is to separate the deployment of
schema changes from application upgrades"[^fowler-blue-green], because the previous version may not
run on a schema changed for the new one. Danilo Sato notes that database changes need attention in
canary releases too, and recommends parallel change so that the database supports both
versions[^fowler-canary-release]. Parallel change splits a backward-incompatible change into expand,
migrate and contract steps, and most database refactorings follow it[^fowler-parallel-change]. That
flow has its own page, [Migration and rollback](migration-and-rollback.html).

**What other product types give up.** Sato also notes that canary releases are harder "when you
distribute software" that runs on users' devices, where "you have less control over when the upgrade
to the new version happens"[^fowler-canary-release]. What that changes for software shipped on
hardware is on [Embedded and connected products](embedded-and-connected-products.html).

## Gates that move

Because the software keeps running under the team's eye after deployment, some checks can sit there
as well as before it. Each move below rests on a public source or a published page; which checks a
team runs is its own choice.

**Verification after deployment carries more weight.** The SRE workbook advises using "absolute
measures, such as defined SLOs" alongside the comparison of canary with
control[^sre-workbook-canarying], where a service level objective is a target value or range for a
measured level of service[^deployverif-sre-book-slo]. The check therefore runs on live traffic once
the revision is deployed; [Deploy verification](deploy-verification.html) sets out how. It judges only
the traffic that reached it. In the customer-record export, the hypothetical production incident on
the [Deploy](deploy.html) page, a scheduled full export far larger than the 50k-row load scenario
timing out, is one that no deployment check could have caught.

**The error budget feeds the rollout decision.** The SRE book says the SLO violation rate "can be
compared against the error budget, with the gap used as an input to the process that decides when to
roll out new releases"[^deployverif-sre-book-slo], and the workbook says a canary "risks only a small
fragment of our error budget"[^sre-workbook-canarying]. Service levels and error budgets as measures
are on [Measurement](measurement.html).

**Exposure is decided in stages.** Where a canary, a staged rollout or a toggle keeps deployment and
exposure apart, each stage is judged before the next one begins, as
[Deploy verification](deploy-verification.html) recommends, and exposing the change to users is a
decision of its own, taken in [Release](release.html).

**The exposure decision can follow deployment.** Behind a release toggle, code reaches production as
latent code that may never be turned on[^fowler-feature-toggles], so the decision to expose it can
come after the deployment. What moves is the exposure decision, not the checks before it: release
readiness reads a revision's evidence before its deployment begins, as [Deploy](deploy.html) and
[Release readiness](release-readiness.html) describe.

## Risk tier

A risk tier is an organisation's own classification of a change, after the ISTQB glossary's risk level, the
measure of a risk defined by its impact and likelihood[^istqb-risk-level]; the
[Risk tier](risk-tier.html) page and the glossary entry [risk tier](glossary.html#risk-tier) set it
out. No public source found grades web or cloud applications as a class, and this site's
recommendation is to grade each change by what it touches. Three factors move likelihood or impact
for this product type.

- **Exposure.** The SRE workbook says the "impact on the budget is directly proportional to the amount
  of traffic exposed to defects", and canarying exposes "just some of your production
  traffic"[^sre-workbook-canarying]. A change that reaches every user at once raises impact; staged
  exposure lowers it.
- **Customer data.** As recommended practice, a change that reads, writes or moves customer data
  weighs higher. The customer-record export is such a change by definition, since it exports customer
  records.
- **Reversibility.** A way back that is a router switch or a reroute lowers
  impact[^fowler-blue-green][^fowler-canary-release]; it stops helping once a change alters data the
  previous version cannot read[^fowler-blue-green]. Google's SRE book adds that a rollout should fit
  the risk profile of the service[^sre-book-release-engineering].

## Workflows affected

These workflows behave as the workflow catalog describes because the product is a running service
the team controls. Each catalog row holds the workflow's own definition; this page names and links
them only.

- [Release readiness](workflow-catalog.html#W25) (see the [Release readiness](release-readiness.html)
  page): settled for a revision before its deployment begins.
- [Deployment and post-deploy verification](workflow-catalog.html#W26) (see the
  [Deploy verification](deploy-verification.html) page): depends on a control and on objectives
  measured in production.
- [Data change execution](workflow-catalog.html#W16): the limit on going back described above; see
  [Migration and rollback](migration-and-rollback.html).
- [Incident remediation](workflow-catalog.html#W27): where the decision moves when the way back is
  closed, as [Deploy verification](deploy-verification.html) describes; lessons from incidents are on
  [Incident feedback](incident-feedback.html).
- [Usage and feedback intake](workflow-catalog.html#W30): rests on users reaching a running service
  whose use the team can observe. This is the site's reading, not a sourced claim.

The published account of agents in these workflows is narrow. On
[Deploy verification](deploy-verification.html), an agent lays out for the person on watch where the
canary and the control diverge, as advice that never settles the outcome. Any wider role for agents
in this product type is recommended practice, not a finding; no public study of it was found.

## Related

- [Full feature flow](full-feature-flow.html): the default flow, against which other flows differ.
- [Risk tier](risk-tier.html): how a change is classified by likelihood and impact.
- [Deploy](deploy.html), [Release](release.html) and [Operate](operate.html): the phases this product
  type makes routine.
- [Deploy verification](deploy-verification.html) and [Release readiness](release-readiness.html):
  the workflows on either side of a deployment.
- [Incident feedback](incident-feedback.html): what follows when a problem surfaces in production.
- [Develop, Build and QA](develop-build-qa.html) and
  [CI runner and change host](ci-runner-and-change-host.html): where a change is made and checked
  before it reaches an environment.
- [Measurement](measurement.html): service levels and error budgets among the public measurement
  frameworks.
- [Migration and rollback](migration-and-rollback.html): changes that move data under a running
  system.
- [Embedded and connected products](embedded-and-connected-products.html),
  [Data and ML models](data-and-ml-models.html) and
  [Platforms and shared libraries](platforms-and-shared-libraries.html): the product types that differ
  from this one.
- Workflow catalog: release readiness ([W25](workflow-catalog.html#W25)), deployment and post-deploy
  verification ([W26](workflow-catalog.html#W26)), data change execution
  ([W16](workflow-catalog.html#W16)), incident remediation ([W27](workflow-catalog.html#W27)) and
  usage and feedback intake ([W30](workflow-catalog.html#W30)).
- Terminology: [deploy versus release](glossary.html#deploy-versus-release),
  [canary release](glossary.html#canary-release), [release toggle](glossary.html#release-toggle),
  [dark launching](glossary.html#dark-launching),
  [service level objective](glossary.html#service-level-objective),
  [error budget](glossary.html#error-budget) and [risk tier](glossary.html#risk-tier).

## Sources

- Network access as a characteristic of cloud computing: NIST SP 800-145[^nist-800-145].
- Continuous delivery and continuous deployment: DORA[^dora-continuous-delivery] and Martin
  Fowler[^fowler-continuous-delivery]; the book-length account by Jez Humble and David
  Farley[^humble-farley-cd].
- Release toggles and operations toggles: Pete Hodgson[^fowler-feature-toggles]. Progressive delivery
  as a term: a RedMonk analyst post[^governor-progressive-delivery].
- Canary release, its rollback and its limits with databases and distributed software: Danilo
  Sato[^fowler-canary-release]; parallel change: Danilo Sato[^fowler-parallel-change]; staged rollouts,
  feature flag frameworks and automatic rollback: Google's SRE book[^sre-book-reliable-launches]; dark
  launching and blue-green deployment: Martin Fowler[^fowler-dark-launching][^fowler-blue-green].
- Releases as an append-only ledger: the Twelve-Factor App[^twelve-factor-build-release-run].
- Canarying against objectives, exposure and the error budget: the SRE
  workbook[^sre-workbook-canarying]; service level objectives and error budgets: the SRE
  book[^deployverif-sre-book-slo]; rollouts fitted to a service's risk profile: the SRE book's release
  engineering chapter[^sre-book-release-engineering].
- Risk level: the ISTQB glossary[^istqb-risk-level].
- Statements marked recommended practice or the site's reading are this site's own and are not
  findings of any study.
