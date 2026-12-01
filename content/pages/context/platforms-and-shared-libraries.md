---
id: platforms-and-shared-libraries
type: context-variant
band: context
map_box: "Platform / shared lib"
title: Platforms and shared libraries
summary: Software whose users are other teams' code, such as a library, a service other services call or an internal platform, where the declared interface, its version number, consumers' stated expectations and orderly deprecation carry the weight that user testing carries elsewhere, and which kinds of gate move.
key_terms: [ai-sdlc, consumer-driven-contract, hyrums-law, gate, risk-tier, risk-level, engineering-kit]
sources: [swe-google-dependency-management, cncf-platforms, semver, swe-book-hyrums-law, swe-google-deprecation, robinson-cdc, istqb-risk-level]
related: [platform-team, engineering-kit, adapters, design, design-conformance, release, release-readiness, delivery-templates, dependency-and-cve-fix, web-and-cloud-apps, risk-tier, full-feature-flow]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A platform or shared library is a product whose users are other software and the teams that write
it. It takes three common forms: a library that other codebases build against, a service that other
services call, and an internal platform that delivery teams build on. It is recognised by who notices
a change first: not a person in front of a screen, but another team's build, test run or production
service, often one the providers have never seen. This page describes how delivering such a product
in an AI SDLC (the software development lifecycle with AI agents doing part of the work) differs from
the site's default flow. Taking on a component that someone else publishes is the other side of the
same relationship and has its own page, [Dependency and CVE fix](dependency-and-cve-fix.html).

*Software Engineering at Google* describes the relationship from the consumer's side. Its chapter on
dependency management defines the subject as "the management of networks of libraries, packages, and
dependencies that we don't control", and says it "focuses on the problems that arise when changes are
being made outside of your organization"[^swe-google-dependency-management]. The same chapter frames
the relationship in both directions: "A dependency is a contract: there is a give and take, and both
providers and consumers have some rights"[^swe-google-dependency-management].

An internal platform is one form of the product. The platforms white paper of the Cloud Native
Computing Foundation (CNCF) defines a platform as an integrated collection of capabilities presented
according to its users' needs[^cncf-platforms]. The team that builds and runs one is described, as a
team type, on [the page about teams that offer a platform as a product](platform-team.html).

## What changes

Against the [full feature flow](full-feature-flow.html), the work passes through the same phases, from
[Design](design.html) to [Release](release.html); what changes is what the work must protect. A full
feature is accepted against its stakeholders' criteria. Here most of the people affected are not
present, so the declared interface, the promise attached to its version number and the consumers' own
stated expectations carry the weight that user testing carries in the default. That reading is this
site's recommended practice; no single public source states it.

### What a version number promises

Semantic Versioning starts by requiring software to "declare a public API", which "could be declared
in the code itself or exist strictly in documentation". The version number then says something about
that API: MAJOR changes "when you make incompatible API changes", MINOR "when you add functionality in
a backward compatible manner" and PATCH "when you make backward compatible bug fixes"[^semver]. The
specification requires a new major version for any backward incompatible change introduced to the
public API[^semver], and that is the sense in which this page uses "breaking change".

*Software Engineering at Google* treats the number as a judgment rather than proof: "SemVer is a
lossy-compression shorthand estimate for 'How risky does a human think this change is?'", whereas
"testing and CI provide actual evidence of whether a new set of versions work together". The chapter
suggests that projects "publish clear statements of intent with respect to compatibility, usage, and
breaking changes", and warns that "Providing a dependency isn't free: 'throw it over the wall and
forget' can cost you reputation"[^swe-google-dependency-management].

### Behaviour nobody promised

A declared interface is not the whole of what consumers rely on. The book's first chapter states
[Hyrum's law](glossary.html#hyrums-law), named after Hyrum Wright, author of the book's chapter on
deprecation[^swe-google-deprecation]: "With a sufficient number of users
of an API, it does not matter what you promise in the contract: all observable behaviors of your system
will be depended on by somebody."[^swe-book-hyrums-law] A change that keeps every documented promise can
therefore still break a consumer that relied on something observable but undocumented.

### Deprecation planned from the start

The book's chapter on deprecation names the orderly way out: "We refer to the process of orderly
migration away from and eventual removal of obsolete systems as deprecation." It starts from the
premise that "code is a liability, not an asset", observes that "Removing things is often more
difficult than building them to begin with", and argues that "deprecation of a software system can be
planned as those systems are first built"[^swe-google-deprecation]. It separates advisory
deprecations, which "don't have a deadline and aren't high priority for the organization" and often
lack enforcement, from compulsory deprecation, which "usually comes with a deadline for removal of the
obsolete system" and needs a way to enforce it[^swe-google-deprecation]. The chapter sets no general
length for either, and this page sets none.

### Where agents fit

No public source read for this page describes how AI agents change the delivery of a library or
platform. As this site's recommended practice, an agent may draft an interface change, a comparison of
the old and new interface or a deprecation notice, and each passes the same checks and the same
people's decisions as work a person wrote. The agent's part in agreeing an interface is set in the
catalog row [W09](workflow-catalog.html#W09) and is not restated here.

## Gates that move

A [gate](glossary.html#gate) is a check that runs on the output of a step and can stop it. Each item
names a kind of gate and where it moves against the full feature default; none of them is a fixed set
that every change to a library or platform passes, and which checks run still follows the risk tier.

- **A compatibility check against the declared interface moves earlier.** Because Semantic Versioning
  ties the version to the public API and requires a major version for any backward incompatible change
  to it[^semver], whether a change breaks the interface can be asked before anything ships.
  [Design conformance](design-conformance.html) describes asking it at design time, when a plan
  proposes an interface change and before code is written. The catalog rows
  [W09](workflow-catalog.html#W09) and [W21](workflow-catalog.html#W21) agree the contract and check the
  implementation against it, each with its own checks. How the same reasoning versions a shared
  [Engineering Kit](engineering-kit.html#versioning) is on that page.
- **Consumers' expectations run in the provider's build.** In Ian Robinson's
  [consumer-driven contracts](glossary.html#consumer-driven-contract), consumer expectations are
  enforced by "introducing unit tests that assert each expectation", so contracts are "described and
  enforced in a repeatable, automated fashion with each build". They show the provider "which parts of
  that provider contract currently support the business value realized by the system, and which do
  not", and give "the fine-grained insight and rapid feedback we require to plan
  changes"[^robinson-cdc]. On this site's reading the gate is added, since the default runs no outside party's expectations in the
  team's build; running them among the required checks of
  [pull-request verification](pull-request-verification.html) is recommended practice.
- **A deprecation notice and a period come before removal.** Under Semantic Versioning the minor
  version "MUST be incremented if any public API functionality is marked as deprecated", and the FAQ
  says that before functionality is removed in a new major release "there should be at least one minor
  release that contains the deprecation"[^semver]. That is the only period a source read for this page
  sets, and it is counted in releases, not in time. The deprecation chapter adds that "Any deprecation
  warning issued to a user needs to have two properties: actionability and relevance", where a relevant
  warning surfaces when a user actually performs the indicated action, and it warns of alert
  fatigue[^swe-google-deprecation]. The notice reaches consumers through release notes, whose change
  types, including Deprecated and Removed, are described on [Release](release.html).

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change. ISTQB
defines a risk level as the measure of a risk defined by risk impact and risk
likelihood[^istqb-risk-level]; [Risk tier](risk-tier.html) explains how a team sets its tiers, and this
page names none. For a library or platform, several things move likelihood or impact. The sources
below describe each factor; tying it to likelihood, impact and the tier is this site's reading.

The number of consumers raises both likelihood and impact. The deprecation chapter says that "the more users of a system, the
higher the probability that users are using it in unexpected and unforeseen ways"[^swe-google-deprecation].

How far a change travels through the dependency graph raises impact. The dependency chapter describes the
diamond dependency, in which a low-level library used by two intermediate libraries changes
incompatibly, and software that uses both intermediates can no longer satisfy both at
once[^swe-google-dependency-management].

Time and scale raise likelihood as well: "Dependency management adds additional complexity in both time and
scale"[^swe-google-dependency-management].

Seeing the consumers lowers likelihood. The same chapter says that "Most problems in dependency management stop
being problems when you can see exactly how your code is being used"[^swe-google-dependency-management].

Consumers outside the provider's organisation raise impact. The chapter places dependency management where
changes are made outside one's organisation, and says that "Source control problems are a lot easier to
think about and a lot cheaper to deal with than dependency-management
ones"[^swe-google-dependency-management].

Consumer contracts in the provider's build lower likelihood: the chance that a breaking change goes unnoticed,
because each consumer's expectations are enforced with each build[^robinson-cdc].

No source read for this page says whether changes to libraries or platforms are usually of lower or
higher risk than other changes, and this page makes no such claim.

## Workflows affected

- [W09 API contract design](workflow-catalog.html#W09) is the catalog's row for agreeing an interface
  contract, in the [Design](design.html) phase.
- [W21 API contract conformance](workflow-catalog.html#W21) is the row for checking an implementation
  against the agreed contract, in [Develop, Build and QA](develop-build-qa.html).
- [Design conformance](design-conformance.html) and
  [Pull-request verification](pull-request-verification.html): the workflow pages where an interface
  change is first questioned and where, as recommended practice, consumers' expectations run among the
  required checks.

Two rows sit at this page's boundary. Taking on someone else's library is
[W15](workflow-catalog.html#W15), described from the consumer's side on
[Dependency and CVE fix](dependency-and-cve-fix.html). Moving a project to a new release of a shared
kit is [W34](workflow-catalog.html#W34), described under
[upgrading a project](engineering-kit.html#upgrading-a-project). This page links these rows and
restates none of them.

## Related

- [The team type behind an internal platform](platform-team.html): who builds and runs a platform, and
  how it works with the teams it serves.
- [Engineering Kit](engineering-kit.html): a shared, versioned package that projects install and
  upgrade.
- [Adapters](adapters.html#how-an-adapter-is-tested): how a kit's core states what it expects of each
  binding as tests every binding must pass.
- [Design](design.html) and [Design conformance](design-conformance.html): where an interface change is
  proposed and first checked.
- [Release](release.html) and [Release readiness](release-readiness.html): where a version and its
  notes are decided.
- [Delivery templates](delivery-templates.html): the fixed shape of release notes and decision records.
- [Dependency and CVE fix](dependency-and-cve-fix.html): the consumer's side of the same relationship.
- [Web and cloud apps](web-and-cloud-apps.html): the product type the site's pages assume by default.
- [Risk tier](risk-tier.html): how likelihood and impact set the checks a change runs.
- [Full feature flow](full-feature-flow.html): the default this page differs from.
- Terminology: [consumer-driven contract](glossary.html#consumer-driven-contract), after Ian
  Robinson[^robinson-cdc]; [Hyrum's law](glossary.html#hyrums-law), after Hyrum
  Wright[^swe-book-hyrums-law]; [risk level](glossary.html#risk-level), after
  ISTQB[^istqb-risk-level]; [gate](glossary.html#gate), [risk tier](glossary.html#risk-tier) and
  [Engineering Kit](glossary.html#engineering-kit).

## Sources

- Dependency management, a dependency as a contract, version numbers as estimates and tests as
  evidence, statements of intent, the cost of providing a dependency, visibility of use and the diamond
  dependency: Titus Winters, "Dependency Management", in *Software Engineering at
  Google*[^swe-google-dependency-management].
- Deprecation, its advisory and compulsory kinds, the properties of a deprecation warning and the
  effect of many users: Hyrum Wright, "Deprecation", in *Software Engineering at
  Google*[^swe-google-deprecation].
- Hyrum's law: Titus Winters, "What Is Software Engineering?", in *Software Engineering at
  Google*[^swe-book-hyrums-law].
- Public API, version numbers and deprecation in a minor release: Tom Preston-Werner, *Semantic Versioning 2.0.0*[^semver].
- Consumer-driven contracts: Ian Robinson on martinfowler.com[^robinson-cdc].
- The definition of a platform: CNCF, *Platforms White Paper*[^cncf-platforms].
- Risk level: the ISTQB glossary[^istqb-risk-level].
- This site's recommended practice, which no public source states: the declared interface, version
  and consumer expectations carrying the weight of user testing; the agent's part in this work; where
  the compatibility check and consumer expectations sit among the default's gates; tying the risk
  factors to likelihood, impact and the tier.
