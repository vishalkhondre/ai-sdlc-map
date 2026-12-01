---
id: migration-and-rollback
type: context-variant
band: context
map_box: "Migration · rollback"
title: Migration and rollback
summary: The flow in which one change moves data or alters a schema under a running system, why old and new code share the data while it does, and why taking such a change back is not the same as redeploying the previous code.
key_terms: [ai-sdlc, parallel-change, deploy-versus-release, release-toggle, canary-release, risk-tier]
sources: [fowler-parallel-change, fowler-evodb, sre-book-introduction, google-cre-releases-rollbacks, sre-book-data-integrity, fowler-blue-green, fowler-feature-toggles, sre-book-reliable-launches, sre-workbook-canarying, istqb-risk-level, ambler-database-refactoring]
related: [full-feature-flow, modernisation-and-migration, web-and-cloud-apps, bug-fix-and-hotfix, risk-tier, design, develop-build-qa, deploy, deploy-verification, release, release-readiness, operate]
review_record: content/reviews/1.9.0-context.md
---

## What it is

Migration and rollback, on this site, is the flow in which one change moves data or alters a schema
underneath a system that keeps running while it happens. It is a kind of change, not a kind of
project: when a whole system moves to a new platform or is replaced, that is the project type
described on [Modernisation and migration](modernisation-and-migration.html). In an AI SDLC (the
software development lifecycle with AI agents doing part of the work), the flow is recognised by two
things: the data outlives any one version of the code that reads it, and the change cannot be taken
back just by deploying the previous version.

Two public sources give the flow its shape. Danilo Sato describes
[parallel change](glossary.html#parallel-change), "also known as expand and contract", as "a pattern
to implement backward-incompatible changes to an interface in a safe manner", and says "Most database
refactorings follow the parallel change pattern"[^fowler-parallel-change]. Pramod Sadalage and Martin
Fowler's evolutionary database design represents every change to the database as a migration script
version controlled together with the application code. The scripts they list cover schema changes,
database code changes, reference data updates, transaction data updates and fixes for data damaged by
production bugs[^fowler-evodb]; any of them, applied to a database in use, falls in this flow. Google's
SRE book says best practice in change management uses automation to roll out progressively, detect
problems quickly and accurately, and roll back changes safely when problems arise[^sre-book-introduction].

## What changes

On the [full feature flow](full-feature-flow.html), a revision is deployed with a way back and
verified in place ([Deploy](deploy.html)). Here the following differs.

**Old and new code share the data for a while.** Parallel change runs in three phases, in this order.
In the expand phase "you augment the interface to support both the old and the new versions"; in the
migrate phase every client of the old version is updated to the new one; once all usages have moved,
the contract phase removes the old version[^fowler-parallel-change]. Existing clients keep using the old
version meanwhile, and the supplier supports both[^fowler-parallel-change]. Sadalage and Fowler call
this window a transition phase, when the database supports old and new access patterns at once; it
adds complexity, so it is removed once dependent systems have had time to move[^fowler-evodb]. They
prefer migrations that let the database access code work with both versions of the database, so the
schema change can reach production before the code that uses it[^fowler-evodb].

**The change is cut small and run in the pipeline.** Sadalage and Fowler chain very small changes, as
with code, and their integration build runs the migration scripts on the mainline copy of the database
before all the application tests[^fowler-evodb] (see [Develop, Build and QA](develop-build-qa.html)).

**Going back means something else.** Google, in a post by its Customer Reliability Engineering team,
treats rollbacks as normal[^google-cre-releases-rollbacks]. A schema change released with the code breaks that: after a
rollback it can leave "a binary that doesn't expect the new schema, and hasn't been tested with it".
The same article orders the work as three steps: release v+1, identical to v except that it can safely
handle the new schema; upgrade the schema; release v+2 with the features that use it. Either new binary
can then be rolled back without rolling back the schema[^google-cre-releases-rollbacks].

Data limits going back further. Sadalage and Fowler call changes that do not keep existing data and
code working "destructive changes", and have not found automated reverse migrations worth writing for
every change[^fowler-evodb]. The SRE book's chapter on data integrity says replication pushes "a
corrupt database row or errant delete" to every copy, and that "changes to code and schema may render
older backups expensive or impossible to use"[^sre-book-data-integrity]. Fowler notes that even a
blue-green rollback leaves "the issue of dealing with missed transactions while the green environment
was live"[^fowler-blue-green]. Read together, these sources support this site's reading: redeploying
the previous code returns the code, not the data it has already written.

**Toggles switch behaviour, not data.** Fowler says databases "can often be a challenge" in blue-green
deployment, "particularly when you need to change the schema"[^fowler-blue-green]. Pete Hodgson's
operations toggles let operators disable or degrade a feature quickly in
production[^fowler-feature-toggles], and the SRE book asks feature flag frameworks to "Independently
revert each such change immediately in the event of serious bugs or side
effects"[^sre-book-reliable-launches]. Neither source discusses data. As this site's reading, a toggle,
including a [release toggle](glossary.html#release-toggle) that keeps
[deploy versus release](glossary.html#deploy-versus-release) apart, can stop new code writing data in
the new shape; it does not undo what was already written.

## Gates that move

The sources describe practices, not gates. Treating each as a kind of gate that moves against the
[full feature flow](full-feature-flow.html) is this site's recommended practice, and which checks run
inside each kind is a team's own choice.

**Contract becomes a decision of its own.** Removing the old version waits until every client has
moved, and Sato warns that "If the contract phase is not executed you might end up in a worse state
than you started"[^fowler-parallel-change]. As recommended practice, the contract step is decided as a
later change, not folded into the first.

**Halting a rollout stays where it was.** Stopping a rollout, including one judged by canarying
against a control[^sre-workbook-canarying], stays with [Deploy verification](deploy-verification.html).
Checks on a migration's design and execution belong to the catalog rows below.

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change, after the
ISTQB glossary's risk level, the measure of a risk defined by its impact and
likelihood[^istqb-risk-level]; [Risk tier](risk-tier.html) sets out how a team defines its tiers. For a
data or schema change, these factors move likelihood or impact.

- **Irreversibility raises impact.** Destructive changes "need a bit more care, the degree of which
  depends on the degree of destruction involved"[^fowler-evodb].
- **Consumers of the schema raise impact.** With a shared database, Sadalage and Fowler say a change
  made for one application is "quite likely" to break others[^fowler-evodb]. Scott Ambler notes that "a
  wide variety of software systems are coupled to your database schema", and that the coupling makes
  refactoring harder[^ambler-database-refactoring].
- **State that is hard to rehearse raises likelihood.** Synthetic load covers state
  poorly[^sre-workbook-canarying], so a rehearsal says less about a mutable store than about code alone.
- **Data volume raises impact.** No public source found names volume as a factor. As recommended
  practice, a change that rewrites much existing data is graded higher, because more data is exposed if
  the change is wrong.
- **An open way back lowers impact.** Parallel change keeps old clients working while the new version
  is adopted[^fowler-parallel-change], and releasing the schema change apart from the code keeps code
  rollback available[^google-cre-releases-rollbacks][^fowler-blue-green]. That both lower the cost of a
  fault is this site's reading.

## Workflows affected

Each catalog row holds the workflow's own definition; this page names and links them only.

- [Data model and migration plan](workflow-catalog.html#W10): the design side of a data change (see
  [Design](design.html)).
- [Data change execution](workflow-catalog.html#W16): running the migration, apart from the
  application (see [Deploy](deploy.html)).
- [Deployment and post-deploy verification](workflow-catalog.html#W26) (see the
  [Deploy verification](deploy-verification.html) page): halting a rollout of code that uses the
  changed data.
- [Incident remediation](workflow-catalog.html#W27): where the response moves when the way back is
  closed; the fault-fixing flow is on [Bug fix and hotfix](bug-fix-and-hotfix.html).
- [Decommission and data disposal](workflow-catalog.html#W31): retiring data rather than changing it
  (see [Operate](operate.html)).

## Related

- [Full feature flow](full-feature-flow.html): the default flow this one differs from.
- [Modernisation and migration](modernisation-and-migration.html): a whole system moving, the project
  type.
- [Web and cloud apps](web-and-cloud-apps.html): the product type where rollback is ordinary until data
  changes.
- [Bug fix and hotfix](bug-fix-and-hotfix.html) and [Risk tier](risk-tier.html).
- Phases: [Design](design.html), [Develop, Build and QA](develop-build-qa.html),
  [Deploy](deploy.html), [Release](release.html) and [Operate](operate.html).
- Workflows: [Release readiness](release-readiness.html) and
  [Deploy verification](deploy-verification.html).
- Workflow catalog: [W10](workflow-catalog.html#W10), [W16](workflow-catalog.html#W16),
  [W26](workflow-catalog.html#W26), [W27](workflow-catalog.html#W27) and
  [W31](workflow-catalog.html#W31).
- Terminology: [parallel change](glossary.html#parallel-change),
  [deploy versus release](glossary.html#deploy-versus-release),
  [release toggle](glossary.html#release-toggle), [canary release](glossary.html#canary-release) and
  [risk tier](glossary.html#risk-tier).

## Sources

Parallel change: Danilo Sato[^fowler-parallel-change]. Evolutionary database design: Pramod Sadalage
and Martin Fowler[^fowler-evodb]. Rollback and data: Google's SRE
book[^sre-book-introduction][^sre-book-data-integrity][^sre-book-reliable-launches], workbook[^sre-workbook-canarying] and CRE
team[^google-cre-releases-rollbacks]. Blue-green deployment: Martin Fowler[^fowler-blue-green];
operations toggles: Pete Hodgson[^fowler-feature-toggles]; schema coupling: Scott Ambler[^ambler-database-refactoring]; risk level:
the ISTQB glossary[^istqb-risk-level]. Statements marked recommended practice or this site's reading
are the site's own, not findings of any study.
