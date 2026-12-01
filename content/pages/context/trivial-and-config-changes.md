---
id: trivial-and-config-changes
type: context-variant
band: context
map_box: "Trivial / config"
title: Trivial and configuration changes
summary: The flow for small changes and configuration changes, which pass through the same version control and pipeline as any other change, and in which how much a change needs is judged by its impact rather than by the size of its diff.
key_terms: [ai-sdlc, configuration-as-code, risk-tier, risk-level, change-control, release-toggle]
sources: [twelve-factor-config, fowler-infrastructure-as-code, morris-iac-2e, sre-workbook-configuration-specifics, istqb-risk-level, sre-workbook-configuration-design, humble-cd-configuration-management, dora-version-control, dora-streamlining-change-approval, sre-book-release-engineering, nist-800-53, nist-800-128, sre-book-introduction, fowler-feature-toggles]
related: [full-feature-flow, risk-tier, refactor-and-tech-debt, bug-fix-and-hotfix, workflows, specification, design, pull-request-verification, deploy, deploy-verification, release, separation-of-duties-and-approval, change-controls-and-standards, tool-access-and-isolation, evidence-schema]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A trivial or configuration change is a small change to a running system that builds no new
functionality, although it may expose functionality already deployed, as when a release toggle is
switched on. In an AI SDLC (the software development lifecycle with AI agents doing part of the work), this
flow sets out how such a change relates to the [full feature flow](full-feature-flow.html): what it
needs is judged by its impact rather than its size, because a small change still reaches production
and can still break it[^sre-workbook-configuration-design].

Configuration has a public definition. The Twelve-Factor App calls an application's config
"everything that is likely to vary between deploys", counts as config resource handles to backing
services, credentials to external services and per-deploy values such as the canonical hostname, and
requires "strict separation of config from code"[^twelve-factor-config].

A second idea sits beside that one. Martin Fowler defines infrastructure as code as "the approach to
defining computing and network infrastructure through source code", kept in source control for
auditability and reproducible builds and subject to testing
practices[^fowler-infrastructure-as-code]. Kief Morris's book on the subject names defining
everything as code among its core practices[^morris-iac-2e]. Configuration as code applies the same
discipline to settings: the Google site reliability engineering (SRE) workbook, for "implementing
'configuration as code' in any language", recommends "following the discipline and processes that aid
software engineering generally"[^sre-workbook-configuration-specifics]. The two ideas fit together:
per-deploy values stay out of the application's code, and the definitions that set those values for
each environment are held as code in version control.

"Trivial" is a judgement of impact, not of size. A risk's level is defined by its impact and its
likelihood[^istqb-risk-level], so a one-line change can carry a high [risk tier](risk-tier.html) when
getting it wrong would do serious harm
([Workflows](workflows.html#risk-tiers-same-definition-different-cost)). The SRE workbook concludes
that "Trivial configuration changes can impact a production system in dramatic
ways"[^sre-workbook-configuration-design]. On this site, a trivial change is one whose analysed impact
is small, not one whose diff is short.

## What changes

Against the full feature flow, the route a change takes stays the same. Jez Humble's continuous
delivery site says everything required to perform the delivery process belongs in version control,
including "source code, test and deployment scripts, infrastructure and application configuration
information"[^humble-cd-configuration-management]. DORA's capability page on version control names
configuration in the same way and asks how easily a team can reconfigure its applications and systems
from version control[^dora-version-control]. Fowler, drawing on Morris, rules out the alternative: "At
no time should anyone log into a server and make on-the-fly adjustments", and changes "should only be
done while developing the code that acts as the lasting definition"; deployment pipelines can be set
up for infrastructure code too[^fowler-infrastructure-as-code]. A configuration change therefore
passes through the same pipeline as a code change, and the site's
[evidence schema](evidence-schema.html#revisions-and-versions) keeps its configuration revision beside
the change revision.

The workflow does not change either. Its definition is the same at every tier; the tier changes which
checks a run selects and who is asked to decide
([Workflows](workflows.html#risk-tiers-same-definition-different-cost)). No public source found
sets how much [specification](specification.html) and [design](design.html) a small change needs.

No public source found describes how AI agents change this work. As recommended practice, an agent
proposes a configuration change the way it proposes code, as a reviewed change in version control,
and never adjusts a running system directly, the line Fowler draws for people as
well[^fowler-infrastructure-as-code].

## Gates that move

The kinds of gate in the default flow are named on
[Full feature flow](full-feature-flow.html#gates-that-move); the passages below cover how they move
for small and configuration changes. The checks every change runs stay in place
([Workflows](workflows.html#risk-tiers-same-definition-different-cost)), and for
configuration the SRE workbook recommends linting, validating generated configuration data "immediately after configuration
execution", and pre-commit hooks "to ensure checked-in config is high
quality"[^sre-workbook-configuration-specifics]. How the check set for one revision is formed is on
[pull-request verification](pull-request-verification.html#checks).

Review moves into the pull request. Storing configuration in version control brings, in the
workbook's words, "the ability to code review config changes"[^sre-workbook-configuration-specifics].
DORA says change approval is best done through peer review during development, supplemented by
automation, and that heavyweight external approval processes harm software delivery
performance[^dora-streamlining-change-approval]. The SRE book's chapter on release engineering lists
changes to a project's build configuration among its gated operations[^sre-book-release-engineering].

Impact analysis comes before the change. NIST SP 800-53 control CM-4 reads: "Analyze changes to the
system to determine potential security and privacy impacts prior to change
implementation."[^nist-800-53] NIST SP 800-128 likewise has changes analysed for security
impact, tested and approved before they are implemented[^nist-800-128]. The analysis feeds
configuration change control, where proposed changes are approved or disapproved "with explicit
consideration for security and privacy impact analyses"[^nist-800-53]; that control is set out under
[CM-3](separation-of-duties-and-approval.html#cm-3-configuration-change-control).

Rollout carries more of the weight. Under change management, the SRE book names three practices that
best practice automates: "Implementing progressive rollouts", "Quickly and accurately detecting
problems" and "Rolling back changes safely when problems arise"[^sre-book-introduction]. The workbook
asks the same of a configuration change: the ability to be deployed gradually, "avoiding an
all-or-nothing change", the ability to roll it back, and automatic rollback, or at least the ability
to stop progress, if it leads to loss of operator control[^sre-workbook-configuration-design].

Verification follows the change. CM-4(2) asks, after system changes, to "verify that the impacted
controls are implemented correctly, operating as intended"[^nist-800-53], and a configuration change
deployed on its own starts a [deploy verification](deploy-verification.html#trigger) run like any
other deployment. Where the organisation has made that type of change configuration-controlled
(CM-3a)[^nist-800-53], who approves it is set in the catalog row [W32](workflow-catalog.html#W32).

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change by the
likelihood and impact of its failure ([Risk tier](risk-tier.html)), after ISTQB's risk
level[^istqb-risk-level]. No public source found places small or configuration changes in any tier;
these factors move the judgement.

- **Configuration that alters behaviour in production raises impact.** The SRE workbook warns that
  "changing a single configuration option can have dramatic changes on
  functionality"[^sre-workbook-configuration-design].
- **Access settings raise impact.** The same passage gives the example that "one bad firewall
  configuration rule may lock you out of your own system"[^sre-workbook-configuration-design].
- **An untested setting raises likelihood.** "Unlike code, configuration often lives in an untested
  (or even untestable) environment"[^sre-workbook-configuration-design].
- **Pressure raises likelihood.** Configuration changes "may need to be made under significant
  pressure"[^sre-workbook-configuration-design], as during an incident; the expedited path is on
  [Bug fix and hotfix](bug-fix-and-hotfix.html#hotfix).
- **A change thought cosmetic that reaches data raises impact.** The Core page on workflows explains
  why a tier is revisited when such a change turns out to read customer records
  ([Workflows](workflows.html#risk-tiers-same-definition-different-cost)).
- **Credentials held as configuration raise impact.** The Twelve-Factor App counts them as
  config[^twelve-factor-config]; how they are protected is under
  [secrets](tool-access-and-isolation.html#secrets).
- **Small changes lower likelihood.** Fowler: "the bigger the infrastructure update, the more likely
  it is to contain an error and the harder it is to detect that error"[^fowler-infrastructure-as-code].
- **Versioned configuration lowers impact.** "Versioning configuration, regardless of how it is
  performed, allows you to go back in time", and "The ability to roll back is important for decreasing
  incident duration"; to roll forward and back, configuration "must be
  hermetic"[^sre-workbook-configuration-design].

## Workflows affected

Each catalog row and workflow page holds its own definition; these behave differently for small and
configuration changes.

- [Change control](workflow-catalog.html#W32): applies where the organisation has placed the type of
  change under it.
- [Pull-request verification](pull-request-verification.html): runs the checks every change runs,
  with any configuration checks, on the change's revision.
- [Deploy](deploy.html) and [Deploy verification](deploy-verification.html): a configuration change
  deployed alone is a deployment and is verified like one.
- [Release](release.html): turning on a [release toggle](glossary.html#release-toggle) exposes a
  feature without a new deployment; Pete Hodgson calls release toggles the most common way to separate
  feature release from code deployment[^fowler-feature-toggles].

## Related

- [Full feature flow](full-feature-flow.html), the default this flow differs from; phases
  [Specification](specification.html), [Design](design.html), [Deploy](deploy.html) and
  [Release](release.html).
- [Risk tier](risk-tier.html): how a tier is set from likelihood and impact.
- [Separation of duties and approval](separation-of-duties-and-approval.html) and
  [Change controls and standards](change-controls-and-standards.html): who approves a change and what
  the public controls ask.
- [Tool access and isolation](tool-access-and-isolation.html): secrets and access for agents.
- Other flows: [Refactor and technical debt](refactor-and-tech-debt.html) and
  [Bug fix and hotfix](bug-fix-and-hotfix.html).
- Terminology: [configuration as code](glossary.html#configuration-as-code),
  [configuration change control](glossary.html#change-control),
  [release toggle](glossary.html#release-toggle) and [risk tier](glossary.html#risk-tier).

## Sources

- Config and its separation from code: the Twelve-Factor App[^twelve-factor-config].
- Infrastructure and configuration as code: Martin Fowler[^fowler-infrastructure-as-code], Kief
  Morris[^morris-iac-2e], and the SRE workbook[^sre-workbook-configuration-specifics].
- Configuration in version control: Jez Humble[^humble-cd-configuration-management] and
  DORA[^dora-version-control]; change approval through peer review:
  DORA[^dora-streamlining-change-approval].
- Configuration risks, safe configuration change and rollback: the SRE
  workbook[^sre-workbook-configuration-design]; change management and gated operations: the SRE
  book[^sre-book-introduction][^sre-book-release-engineering].
- Impact analysis and change control: NIST SP 800-53[^nist-800-53] and NIST SP 800-128[^nist-800-128].
- Risk level: the ISTQB glossary[^istqb-risk-level]; release toggles: Pete
  Hodgson[^fowler-feature-toggles].
- This site's recommended practice, which no public source states: the definition of a trivial change
  as one whose analysed impact is small, not one whose diff is short; and the agent's part.
