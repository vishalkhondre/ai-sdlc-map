---
id: risk-tier
type: concept
band: context
map_box: "risk tier (band note: Together these inform each change's risk tier)"
title: Risk tier
summary: What a risk tier is, as an organisation's own classification of a change by the likelihood and impact of its failure, how ISTQB's risk-based testing and NIST's guidance tie risk to the choice of assurance, and why this site fixes no number of tiers.
key_terms: [ai-sdlc, risk-tier, risk-level, risk-based-testing, export-example]
sources: [istqb-risk-level, istqb-risk-impact, istqb-risk-likelihood, istqb-product-risk, nist-800-30r1, istqb-rbt, istqb-ctfl-4, iso-29119-1, nist-ssdf, istqb-risk-analysis, istqb-risk-assessment, nist-fips-199, owasp-asvs, slsa-build-track-basics]
related: [workflows, check-results-and-decisions, intake-and-triage, spec-readiness, design, develop-build-qa, pull-request-verification, qa-role, change-controls-and-standards, separation-of-duties-and-approval, operate, brownfield, greenfield, web-and-cloud-apps, embedded-and-connected-products, data-and-ml-models, full-feature-flow, migration-and-rollback, trivial-and-config-changes]
review_record: content/reviews/1.9.0-context.md
---

## Definition

A risk tier is an organisation's own classification of a change by how likely the change is to fail
and how much harm a failure would do. It builds on the ISTQB glossary's risk level: "The measure of a
risk defined by risk impact and risk likelihood"[^istqb-risk-level]. ISTQB defines risk impact as the
damage caused if a risk becomes an actual outcome or event, and risk likelihood as the probability
that it will[^istqb-risk-impact][^istqb-risk-likelihood]. For a change, the relevant risks include
product risks, which ISTQB defines as risks that impact the quality of a
product[^istqb-product-risk]. No standard read for this page defines "risk tier" for a change; the site
uses the common term for one risk level summarised for one change. How many classes an organisation
keeps, what it calls them and what each one means are its own choice. In an AI SDLC (the software
development lifecycle with AI agents doing part of the work), the classification applies to a change
whether a person or an agent wrote it. NIST SP 800-30 uses "tier" in another sense, for the
organisation, mission or business process, and information system levels of its risk management
hierarchy[^nist-800-30r1]; that sense is not meant here.

## Why it matters

Assurance effort is limited, and spreading it evenly spends as much on a harmless change as on one
that could expose customer data. ISTQB's risk-based testing addresses this: it is a test approach in
which "the management, selection, prioritization, and use of test activities and resources are based
on corresponding risk types and risk levels"[^istqb-rbt]. The Foundation Level syllabus gives the
reason as a testing principle: exhaustive testing is impossible, so risk-based testing is used to
focus test effort[^istqb-ctfl-4]. ISO/IEC/IEEE 29119-1 describes risk-based testing as the recommended
approach and the basis for test prioritisation and focus[^iso-29119-1]. NIST's Secure Software
Development Framework (SSDF) takes the same stance for security practices: "Not all practices are
applicable to all use cases; organizations should adopt a risk-based approach to determine what
practices are relevant, appropriate, and effective"[^nist-ssdf].

Because a risk level depends on impact as well as likelihood[^istqb-risk-level], a change that looks
small can still carry a high level when its failure would do serious harm. Without a recorded
classification, the depth of checking is decided change by change, and nothing on record explains why
one change received more scrutiny than another. Where agents produce changes faster than people can
read each one closely, a recorded tier is how a team decides where people's attention goes. Both
points are this site's recommended practice, not findings from a study of agents.

## How it works

### Identifying and assessing risk

ISTQB defines risk analysis as the overall process of risk identification and risk
assessment[^istqb-risk-analysis], and risk assessment as examining identified risks to determine the
risk level[^istqb-risk-assessment]. Applied to one change, with the last step taken from risk-based
testing[^istqb-rbt], that gives three steps:

1. Identify what could go wrong with the change.
2. Assess each risk to a level from its likelihood and its impact.
3. Let the levels inform which assurance activities run and in what priority.

The tier summarises step 2 for the change as a whole. The syllabus shows where risk levels reach
testing work: test analysis defines and prioritises test conditions taking the related risks and risk
levels into account[^istqb-ctfl-4]. As recommended practice, the record keeps the reasons for a tier as well as
the tier, so a later reader can see which risk drove the classification.

### Choosing practices by risk

The SSDF says its intention "is not to create a checklist to follow, but to provide a basis for
planning and implementing a risk-based approach to adopting secure software development
practices"[^nist-ssdf]. It names risk, cost, feasibility and applicability as factors in deciding which
practices to use and how much time and resources to give each, expects the degree and formality of
each practice to vary, and does not prescribe how to implement any of them[^nist-ssdf]. Three choices
are therefore left to the organisation: which practices apply, how much effort each receives, and how
formally each is carried out. A tier is one way to make those choices once per change rather than
afresh for every check, which is recommended practice.

### Impact and likelihood in NIST's guidance

NIST FIPS 199 categorises federal information systems by the potential impact of a loss of
confidentiality, integrity or availability, at three levels: low, a limited adverse effect; moderate,
a serious adverse effect; and high, a severe or catastrophic adverse effect[^nist-fips-199]. It grades
impact only: its security categories are to be used in conjunction with vulnerability and threat
information when assessing risk[^nist-fips-199].

NIST SP 800-30 brings the two factors together. Risk is typically a function of the adverse impacts
that would arise if an event occurs and the likelihood of its occurrence; the typical risk factors are
threat, vulnerability, impact, likelihood and predisposing condition; and risk can be assessed
quantitatively, qualitatively or semi-quantitatively[^nist-800-30r1]. The guide expects each
organisation to define a risk model appropriate to its view of risk[^nist-800-30r1]. Neither document
classifies a change, and FIPS 199 applies to federal systems other than national security
systems[^nist-fips-199]; both are cited for how they frame impact and likelihood, with no legal or
regulatory conclusion drawn.

### Graded schemes of other kinds

Public sources do grade things, but each scheme below grades something other than a change:

- **An information system.** FIPS 199's low, moderate and high impact levels[^nist-fips-199].
- **An application.** The OWASP Application Security Verification Standard (ASVS) defines verification
  levels but does not assign one: "an organization should analyze its risks and decide what level it
  believes it should be at"[^owasp-asvs].
- **A build.** SLSA's build levels grade how a package was built; in order, they address mistakes and
  documentation, tampering after the build, and tampering during the build[^slsa-build-track-basics].

Each is one example of a graded scheme for its own object. This site therefore fixes no number of
tiers, names no tiers, attaches no set of checks to any tier and defines no approval levels. The SSDF
and SP 800-30 leave the model to the organisation[^nist-ssdf][^nist-800-30r1], and a team that keeps a
tier scale defines its own; that stance is this site's recommended practice.

### What the band's three columns bring

The Context band describes a piece of work by its project type, its product type and its flow. No
public source maps these to likelihood or impact. The reading below is this site's recommended
practice, given by kind rather than as a grid:

- **Product type bears mainly on impact**, because it decides what a failure could harm. For an
  information system, FIPS 199 describes that harm as a loss of confidentiality, integrity or
  availability[^nist-fips-199]. The pages on [web and cloud applications](web-and-cloud-apps.html),
  [embedded and connected products](embedded-and-connected-products.html) and
  [data and ML models](data-and-ml-models.html) describe what failure means for each.
- **Project type bears mainly on likelihood**, because it decides how much of the existing behaviour is
  known before the change. [Brownfield](brownfield.html) work changes code whose behaviour is only
  partly known; [greenfield](greenfield.html) work has no existing behaviour to break.
- **Flow is not tied to one factor.** Depending on what it changes, a flow can raise likelihood, impact
  or both. The [full feature flow](full-feature-flow.html) is the default, and pages such as
  [migration and rollback](migration-and-rollback.html) and
  [trivial and configuration changes](trivial-and-config-changes.html) set out what their flow changes.

The site's running example shows why. The customer-record export is a hypothetical feature that lets
users export customer records, and the Core page on workflows contrasts it with a change to the export
button's label ([how the two changes differ](workflows.html#risk-tiers-same-definition-different-cost)).
Read through the definitions on this page, the difference is one of impact: the export reaches
customer records under an access rule, and the label change reaches none.

### Who sets a tier, and when it is revisited

A person sets the tier, and an agent's suggestion is input to that decision. Where the tier is first
proposed and where it is confirmed are set out on the Core page
([who proposes and who sets a tier](workflows.html#risk-tiers-same-definition-different-cost)) and on
the [intake and triage](intake-and-triage.html) and [spec readiness](spec-readiness.html) pages. Who may
approve what is covered under
[decision rights and change approval](separation-of-duties-and-approval.html).

SP 800-30 describes risk assessments as used on an ongoing basis throughout the system development
life cycle and performable at any phase, and says the validity and usefulness of any risk assessment
is bounded in time[^nist-800-30r1]. As recommended practice, a tier is reopened whenever new
information changes the expected impact or likelihood of the change. The running example's later
hypothetical incident, in which a scheduled full export within the limit set by the volume-limit rule R-017 but far larger than the
50k-row load scenario times out in production ([Operate](operate.html)), illustrates the general point:
an assessment reflects what was known when it was made.

What a tier leaves unchanged, including the meaning of each check result, is set out under
[what a risk tier changes](check-results-and-decisions.html#what-a-risk-tier-changes).

## Where it sits on the map

The risk tier has no box of its own. It is the linked text in the note of the Context band, band 1,
which reads "Together these inform each change's risk tier": the Project type, Product type and Flow
columns above the note feed the assessment. The tier is then used in the lifecycle band, band 2, when
work is taken on at [intake and triage](intake-and-triage.html), confirmed at
[spec readiness](spec-readiness.html) and read during
[pull-request verification](pull-request-verification.html), whose checks follow it. In the assurance
band, band 5, it bears on what is expected before a change merges, as
[check results and decisions](check-results-and-decisions.html) describes.

## Pitfalls

- **Judging a change by its size.** A risk level is defined by impact and likelihood[^istqb-risk-level],
  and size is neither. Sign: a short diff waved through without anyone asking what its failure would harm. This
  pitfall is recommended practice drawn from the definitions.
- **A tier set once and never reopened.** The validity of any risk assessment is bounded in
  time[^nist-800-30r1]. Sign: a tier recorded when the work arrived still stands after the specification
  has changed what the change does.
- **A published scheme adopted in place of an own analysis.** ASVS asks the organisation to analyse its
  risks and decide its level[^owasp-asvs], and the SSDF is not meant as a checklist[^nist-ssdf]. Sign:
  tiers copied from a standard with no record of the risks that led to them.
- **Another object's grade read as a change's tier.** A system's impact level or a build's SLSA level
  grades a different object[^nist-fips-199][^slsa-build-track-basics]. Sign: every change to a
  high-impact system given the top tier, whatever it touches. This pitfall is recommended practice.
- **Impact rated alone.** FIPS 199 categories are meant to be combined with vulnerability and threat
  information[^nist-fips-199]. Sign: a tier justified only by how important the system is, with no view
  of how likely this change is to fail.

## Related

- [Workflows](workflows.html#risk-tiers-same-definition-different-cost): how a workflow run uses the
  tier, with the running example.
- [Check results and decisions](check-results-and-decisions.html#what-a-risk-tier-changes): what a tier
  changes about expected checks, and what it does not.
- [Intake and triage](intake-and-triage.html) and [Spec readiness](spec-readiness.html): where a tier
  is first proposed and where it is confirmed.
- [Design](design.html), [Develop, Build and QA](develop-build-qa.html) and
  [Pull-request verification](pull-request-verification.html): the phases whose work scales with the
  tier.
- [Testers and QA](qa-role.html): the role that applies risk-based testing.
- [Change controls and standards](change-controls-and-standards.html) and
  [decision rights and change approval](separation-of-duties-and-approval.html): controls and approvals
  around a change.
- Context pages that shape a tier: [Brownfield](brownfield.html), [Greenfield](greenfield.html),
  [Web and cloud applications](web-and-cloud-apps.html),
  [Embedded and connected products](embedded-and-connected-products.html),
  [Data and ML models](data-and-ml-models.html), [Full feature flow](full-feature-flow.html),
  [Migration and rollback](migration-and-rollback.html),
  [Trivial and configuration changes](trivial-and-config-changes.html).
- Terminology: [Risk tier](glossary.html#risk-tier), [Risk level](glossary.html#risk-level),
  [Risk-based testing](glossary.html#risk-based-testing).

## Sources

- Risk level, risk impact, risk likelihood, product risk, risk analysis and risk assessment: the ISTQB
  glossary[^istqb-risk-level][^istqb-risk-impact][^istqb-risk-likelihood][^istqb-product-risk][^istqb-risk-analysis][^istqb-risk-assessment].
- Risk-based testing: the ISTQB glossary[^istqb-rbt], the Certified Tester Foundation Level syllabus
  v4.0.1[^istqb-ctfl-4] and ISO/IEC/IEEE 29119-1, named by no clause[^iso-29119-1].
- A risk-based choice of secure development practices: NIST SP 800-218, the SSDF[^nist-ssdf].
- Impact categorisation: NIST FIPS 199[^nist-fips-199]. Likelihood and impact in a risk assessment, and
  the other sense of "tier": NIST SP 800-30 Rev. 1[^nist-800-30r1].
- Graded schemes of other kinds: the OWASP ASVS[^owasp-asvs] and the SLSA build
  track[^slsa-build-track-basics].
- This site's recommended practice, which no public source states: the reading of project type,
  product type and flow against likelihood and impact; fixing no tier scale; recording the reasons for
  a tier; reopening a tier when new information changes it; and the pitfalls on size and on grades of
  other objects.
