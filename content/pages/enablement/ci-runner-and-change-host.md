---
id: ci-runner-and-change-host
type: concept
band: enablement
map_box: "CI runner and change host, bound by thin adapters"
title: CI runner and change host
summary: The two tools where automated enforcement takes effect, the CI runner that executes builds and checks in isolated runs and the change host that holds each change behind protected branches, required checks and review, what SLSA, NIST and DORA ask of each, and why a team verifies that they enforce what it declares.
key_terms: [ai-sdlc, adapter, validator, gate, hermetic-build, could-not-run]
sources: [dora-continuous-integration, slsa-terminology, slsa-source-requirements, slsa-build-requirements, slsa-build-track-basics, slsa-assessing-build-platforms, reproducible-builds-definition, sre-book-release-engineering, fowler-ci, owasp-cicd-security-cs, nist-ssdf, nist-rmf-assess-step, cockburn-hexagonal, bockeler-sensors, nist-800-53, team-topologies-key-concepts]
related: [adapters, validators, engineering-kit, check-results-and-decisions, evidence-schema, pull-request-verification, develop-build-qa, change-controls-and-standards, deploy, tool-access-and-isolation, platform-team, separation-of-duties-and-approval]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

The CI runner and the change host are the two tools in which a team's automated enforcement takes
effect. The CI runner is the continuous integration system that executes builds and checks
unattended; DORA lists "a CI system that runs the build and automated tests on every check-in" among
the key elements of continuous integration[^dora-continuous-integration]. The change host holds the
repository, each proposed change, and the protection placed on its branches. SLSA (Supply-chain
Levels for Software Artifacts) has a term for each. A build platform is a "system that allows tenants
to run builds", the whole set of software and services that must be trusted to execute a build
faithfully, including hardware, people and organizations; SLSA prefers this term to "builder", which
it calls ambiguous[^slsa-terminology]. A Source Control System is a platform or combination of
services that hosts a source repository and enforces policies for authentication, authorization and
change management[^slsa-source-requirements]. This page keeps the map's labels and uses SLSA's terms
where it reports SLSA's requirements.

In an AI SDLC (the software development lifecycle with AI agents doing part of the work), an
Engineering Kit reaches both tools through adapters, thin bindings named after Alistair Cockburn's
ports and adapters pattern, in which an adapter converts what arrives at a port so that the
application does not depend on the technology on the other side[^cockburn-hexagonal]. The adapter
layer is described on [its own page](adapters.html). This page is about the tools themselves.

## Why it matters

A check that a team calls required stops nothing until a tool enforces it. SLSA's source track says
so directly: an organization "MUST provide evidence of continuous enforcement via technical controls
for any claims made", and its example is a claim that every consumable revision on the main branch
was tested before acceptance, which "MUST be explicitly enforced" in the Source Control
System[^slsa-source-requirements]. On the build side, SLSA says consumers cannot trust platforms to
produce its highest build level unless they have some proof that provenance is unforgeable and that
builds are isolated[^slsa-assessing-build-platforms]. OWASP's CI/CD security guidance adds that,
whatever tools are in use, "one should never blindly rely on default vendor
settings"[^owasp-cicd-security-cs].

The tools are also a target in their own right. NIST's Secure Software Development Framework (SSDF)
counts build environments among the environments for software development that must be "strongly
protected from internal and external threats"[^nist-ssdf]. A compromised runner can change what is
built, and a weakly protected host can let a change merge without the checks and review the team
believes are in place.

None of these sources mentions AI agents. This site's reading is that they apply unchanged when an
agent writes the change: the change passes through the same runner and the same host, and a rule
that only the agent's instructions express is not enforced by either. The kit-side form of the gap, a
validator marked required in the kit but not on the host, is a pitfall on the
[Validators](validators.html#pitfalls) page.

## How it works

### Isolated runs on a hosted build platform

SLSA's Build track has levels, which [Develop, Build and QA](develop-build-qa.html) lists. Each level
addresses a different threat: Build L1 addresses mistakes and documentation, L2 tampering after the
build, and L3 tampering during the build[^slsa-build-track-basics]. L3 protects against tampering by
insider threats, compromised credentials or other tenants, and SLSA notes that it usually requires
significant changes to existing build platforms[^slsa-build-track-basics].

From L2, every build step runs on a hosted build platform, on shared or dedicated
infrastructure[^slsa-build-requirements]. SLSA makes the platform, not the team using it, responsible
for isolating builds from one another, "even between builds within the same tenant project". At L3 the build steps
run in an isolated environment, "free of unintended external influence", and the requirements, in
SLSA's order, are these[^slsa-build-requirements]:

- a build cannot reach the platform's own secrets, such as the provenance signing key;
- two builds that overlap in time cannot influence each other;
- one build cannot persist in or influence the environment of a later build, so each build gets an
  ephemeral build environment, provisioned for it alone;
- a build cannot inject false entries into a cache that another build uses, and the output is
  identical whether or not the cache is used;
- the platform opens no service that allows remote influence on a build unless every such interaction
  is captured.

SLSA states the limit of this level plainly: Build L3 only ensures "that a well-intentioned build runs
securely"[^slsa-build-requirements]. Provenance, the record of how an artefact was built, is
generated by the platform's control plane rather than by the tenant from L2 onwards, and at L3 it must
be strongly resistant to forgery by tenants[^slsa-build-requirements]. What that record holds is
covered on the [Evidence schema](evidence-schema.html) page.

### Reproducible and hermetic builds

The three words isolated, reproducible and hermetic are often used together, but they mean
different things, and SLSA requires only one of them, isolation. Its L3 requirements ask for isolation and ephemeral environments; they do not ask for a
reproducible build, and the nearest requirement is that the output is the same with or without the
cache[^slsa-build-requirements]. SLSA also says isolation "is not to be confused with 'Hermetic'",
which roughly means a build with no network access, and that requiring it would take substantial
changes to both the platform and each build[^slsa-build-requirements].

Both other properties have public definitions. The Reproducible Builds project calls a build
reproducible if, given the same source code, build environment and build instructions, any party can
recreate bit-by-bit identical copies of all specified artifacts[^reproducible-builds-definition].
Google's SRE book describes hermetic builds as relying on known versions of build tools and
dependencies, with a build process that is self-contained and does not rely on services external to
the build environment[^sre-book-release-engineering]. A team may want either property from its runner,
but it cannot cite SLSA as the reason.

### What the CI system is for

DORA lists the key elements of continuous integration in this order: an automated build process, a
suite of automated tests, and a CI system that runs the build and tests on every check-in. Each commit
should trigger a build and a series of automated tests that give feedback in a few minutes, and the
system should make the status visible to the team[^dora-continuous-integration]. DORA states the
purpose in its own words: by creating rapid feedback loops and keeping work in small batches, CI
enables teams to produce high quality software, reduce the cost of ongoing development and
maintenance, and increase productivity. Its research finding is that teams perform better when
developers merge their work into trunk at least daily[^dora-continuous-integration].

Martin Fowler explains why the integration build runs on a separate machine. Developer workspaces can
differ from one another, so on every push the CI service checks out the head of the mainline into an
integration environment and performs a full build; if that build fails, the fault lies in the latest
push[^fowler-ci]. The runner is the neutral place where everyone's work is judged the same way. How a
kit keeps a local run and a runner's run giving the same answer is on the Adapters page, under
[the same result locally and in CI](adapters.html#the-same-result-locally-and-in-ci).

### Protected branches and review on the change host

SLSA's source track has four levels, in its order: L1 version controlled, L2 history and provenance,
L3 continuous technical controls, and L4 two-party review[^slsa-source-requirements]. Each asks more
of the Source Control System.

- **History.** At L2 the system is configured to produce a reliable change history for the revisions
  people consume, and source provenance is created at the same time as the branch is
  updated[^slsa-source-requirements].
- **Technical controls on branches.** At L3 the system lets an organization enforce its own
  technical controls on named references such as branches, records the controls it enforced in
  attestations produced at the time, and the organization documents what each enforced control
  means[^slsa-source-requirements].
- **Continuity.** A control is effective only if it is used continuously in a branch's history. In
  SLSA's example, revisions added while a control is disabled reset that control's
  continuity[^slsa-source-requirements].
- **Two-party review.** At L4, changes to protected branches are agreed by two or more trusted persons
  before submission, and the agreement applies to the final revision, so changes made during review
  are reviewed too. Reviews should cover, at least, the security-relevant properties of the
  code[^slsa-source-requirements].

SLSA also permits an organization to grant a trusted robot a perpetual exception to such a policy,
including two-party review[^slsa-source-requirements]. That is an allowance in the framework, not a
practice this site recommends. Who may approve a change, including one an agent wrote, is set out
under [who approves a change an agent wrote](change-controls-and-standards.html#separation-of-duties-when-an-agent-writes-the-change).

OWASP's CI/CD Security Cheat Sheet gives the same direction as configuration items. For source
control, in its order: avoid auto-merge rules; require pull requests to be reviewed before merging
and make sure the review cannot be bypassed; use protected branches; and require commits to be
signed[^owasp-cicd-security-cs]. For the pipeline and its execution environment, it asks for builds in
appropriately isolated nodes and for the pipeline configuration code to be under version control. It
also says identities used within the pipeline get only the minimum permissions their job needs, and
that "access must be justified, not assumed"[^owasp-cicd-security-cs]. How credentials reach a run
is covered under [tool access and isolation](tool-access-and-isolation.html).

### Secure build environments in NIST's SSDF

The SSDF's practice PO.5, "Implement and Maintain Secure Environments for Software Development", asks
that all components of those environments are strongly protected from internal and external threats,
so that neither the environments nor the software developed in them are compromised; it gives
development, build, test and distribution environments as examples[^nist-ssdf]. Task PO.5.1 is to
"separate and protect each environment involved in software development". Its notional implementation
examples include multi-factor, risk-based authentication and conditional access for each environment;
network segmentation and access controls that separate the environments from each other and from
production; restricting connections into and out of each environment, including minimising internet
access; and minimising direct human access to toolchain systems such as build services, with
monitoring and auditing[^nist-ssdf]. The SSDF labels these examples notional, so they describe the
kind of protection expected, not a configuration to copy.

### Verifying that the tools enforce what is declared

SLSA gives the build side an assessment. A consumer looks at the parts of a build platform in this
order: external parameters, control plane, build environment, cache and output storage, followed by
an evaluation of the builder[^slsa-assessing-build-platforms]. Its questions include "How are
build environments isolated from the control plane and each other?" and "What prevents a malicious
build from gaining persistence and influencing subsequent builds?" An organization can self-attest to
its answers, with the evidence published on the internet, or seek certification from a third-party
auditor, whose evidence need not be published[^slsa-assessing-build-platforms].

On the change host, SLSA asks for the three things already described: evidence of continuous
enforcement, the documented meaning of each enforced control, and attestations of the controls
enforced on each branch[^slsa-source-requirements]. NIST's Risk Management Framework frames
assessment in general terms: its Assess step determines whether controls are "implemented correctly,
operating as intended, and producing the desired outcome"[^nist-rmf-assess-step].

No public source read for this page says how a team reconciles its kit with its tools. This site
recommends, as practice, that a team compares the checks and branch rules its kit declares as
required with the settings the change host and the runner actually apply, on a regular schedule the
team sets and after every change to the host's or the runner's configuration. A difference in either
direction is a finding. Confirming after a switch that a known-bad change is now refused is described
under [from report-only to required](validators.html#from-report-only-to-required).

### The thin-adapter boundary

SLSA divides responsibility between the producer and the platform. The producer selects a build
platform capable of the level it wants, builds the artefact in a consistent manner, and distributes
provenance to consumers; the platform isolates builds from each other[^slsa-build-requirements]. This
site reads the boundary of a kit's adapters the same way. Isolation, ephemeral environments, protected
branches, required reviews and the list of required checks are settings of the runner and the host.
The rules, the validators that check them and the record of their results belong to the kit; the
validators are deterministic checks of the kind Birgitta Böckeler calls computational
sensors[^bockeler-sensors]. The adapter carries results between the two and holds neither. What goes
in an adapter and what stays in the core is set out under
[the adapter split](adapters.html#what-goes-in-an-adapter-and-what-stays-in-the-core).

The tools' own settings still need to be reviewable. OWASP's item on keeping the pipeline
configuration under version control[^owasp-cicd-security-cs] is the public basis for treating runner
and host configuration as code that is changed through review, like the kit itself.

## Where it sits on the map

The box "CI runner and change host, bound by thin adapters" sits in the enablement band, which holds
the tools, people and the operating model that agent-assisted delivery relies on, in its "Agent runtime & tools" column. The column's other boxes cover
coding agents and model providers, spec-driven frameworks, and
[tool access and isolation](tool-access-and-isolation.html). On one side is the core band: the
[Engineering Kit](engineering-kit.html) and its [adapters](adapters.html) leave the choice and
configuration of the pipeline runner and the change host to the enablement band, and bind to them.
In the lifecycle band, the runner does its work in [Develop, Build and QA](develop-build-qa.html), the
host holds the change during [pull-request verification](pull-request-verification.html), and the
path to production is on [Deploy](deploy.html). On the other side, the assurance band reads the
results the two tools carry and decides what each means for a merge or release, including a check
that could not run ([check results and decisions](check-results-and-decisions.html)).

## Pitfalls

- **Defaults taken as configuration.** The runner or host runs with its vendor's default
  settings[^owasp-cicd-security-cs]. Sign: nobody on the team can say which branch rules or isolation
  settings are active, or why.
- **A review that can be bypassed.** Review before merge is configured but can be skipped, or
  auto-merge rules merge changes without it[^owasp-cicd-security-cs]. Sign: merged changes on a
  protected branch with no recorded approval.
- **A claim the host does not enforce.** The team states that every change on the main branch is
  tested before acceptance, but no technical control on the host enforces it[^slsa-source-requirements].
  Sign: the statement appears in a policy document and nowhere in the host's settings.
- **A control switched off for a while.** A branch rule is disabled for an urgent change and enabled
  again; SLSA treats revisions added meanwhile as breaking that control's
  continuity[^slsa-source-requirements]. Sign: the host's audit log shows a branch rule disabled and
  re-enabled, and nobody has looked at what merged in between.
- **Runs that share state.** A build leaves something behind for the next build, or writes to a cache
  that other builds read[^slsa-build-requirements]. Sign: a result that changes when the cache is
  cleared, or a runner reused across builds without being reprovisioned.
- **Build inputs outside the repository, or manual steps.** DORA lists both among the pitfalls of
  continuous integration: everything needed to build and configure the application belongs in the
  repository, and manual steps create opportunities for mistakes and leave steps
  undocumented[^dora-continuous-integration]. Sign: a build that works only on one runner, or a
  release that needs someone to run a command by hand.
- **Pipeline identities with more access than their job.** An identity used in the pipeline holds
  permissions it does not need[^owasp-cicd-security-cs]. Sign: one credential shared by every job,
  with write access everywhere.
- **Required in the kit, optional on the host.** The kit and the host disagree on which checks are
  required. This pitfall is described on the [Validators](validators.html#pitfalls) page. Sign: a
  merged change whose evidence shows a required check failed.

## Related

- [Adapters](adapters.html): the thin bindings between the kit and these tools, and what goes in them.
- [Validators](validators.html): the deterministic checks the runner executes, and how a check moves
  from report-only to required.
- [Engineering Kit](engineering-kit.html): the package whose commands the runner calls.
- [Evidence schema](evidence-schema.html): the record of a run's results that the host displays.
- [Check results and decisions](check-results-and-decisions.html): what a passed, failed, skipped or
  could_not_run result means for a merge or release.
- [Develop, Build and QA](develop-build-qa.html), [Pull-request verification](pull-request-verification.html)
  and [Deploy](deploy.html): the lifecycle phases where the runner and host do their work.
- [Change controls and standards](change-controls-and-standards.html): who approves a change.
- [Tool access and isolation](tool-access-and-isolation.html): how credentials and permissions reach
  an agent's run.
- [Platform team](platform-team.html)[^team-topologies-key-concepts] and
  [Separation of duties and change approval](separation-of-duties-and-approval.html): the team type that offers such
  tools to delivery teams, and the public controls on who may approve and make a change[^nist-800-53].
- Terminology: [adapter](glossary.html#adapter), [validator](glossary.html#validator),
  [deterministic gate](glossary.html#gate), [hermetic build](glossary.html#hermetic-build) and
  [could_not_run](glossary.html#could-not-run).

## Sources

- The CI system and its purpose, DORA's finding on merging into trunk, and the pitfalls of build inputs
  and manual steps: DORA's continuous integration capability page[^dora-continuous-integration]. The
  integration build on a separate machine: Martin Fowler[^fowler-ci].
- Build platform, build environment and the term "builder": SLSA terminology[^slsa-terminology]. Build
  levels and their threats: SLSA build track basics[^slsa-build-track-basics]. Hosted and isolated
  builds, the hermetic distinction, provenance and producer requirements: SLSA build
  requirements[^slsa-build-requirements]. Assessing build platforms: SLSA[^slsa-assessing-build-platforms].
- Source Control System, source levels, technical controls, continuity, two-party review and the
  trusted-robot exception: SLSA source requirements[^slsa-source-requirements].
- Reproducible builds: the Reproducible Builds project[^reproducible-builds-definition]. Hermetic
  builds: Google's SRE book[^sre-book-release-engineering].
- Default settings, source control configuration, isolated build nodes, pipeline configuration under
  version control and pipeline identities: the OWASP CI/CD Security Cheat Sheet[^owasp-cicd-security-cs].
- Secure environments for software development (PO.5, PO.5.1): NIST SP 800-218, the SSDF[^nist-ssdf].
  Control assessment: the NIST Risk Management Framework's Assess step[^nist-rmf-assess-step].
- Ports and adapters: Alistair Cockburn[^cockburn-hexagonal]. Validators as computational sensors:
  Birgitta Böckeler[^bockeler-sensors].
- This site's reading and recommended practice, which no public source states: that the sources apply
  unchanged to changes an agent writes; comparing the kit's declared checks and branch rules with the
  tools' actual settings; and placing isolation, branch protection and required checks in the tools'
  settings rather than in the kit.
