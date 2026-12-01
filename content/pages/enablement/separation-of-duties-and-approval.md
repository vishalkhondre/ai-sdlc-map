---
id: separation-of-duties-and-approval
type: concept
band: enablement
map_box: Separation of duties and change approval
title: Separation of duties and change approval
summary: What the public controls on separation of duties, on approving changes and on restricting who may make them ask of an organisation, in their own terms, and what they leave the organisation to define for itself.
key_terms: [ai-sdlc, separation-of-duties, change-control]
sources: [nist-glossary-separation-of-duty, nist-800-53, nist-glossary-configuration-control, nist-800-128, tuvnord-iso27001-a53, safe-inspect-and-adapt]
related: [change-controls-and-standards, agent-permissions, workflows, rule-registry, check-results-and-decisions, evidence-schema, release-readiness, inspect-and-adapt, operate, tool-access-and-isolation, ci-runner-and-change-host]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Separation of duties is "the principle that no user should be given enough privileges to misuse the
system on their own", in the definition the NIST glossary takes from NIST SP
800-192.[^nist-glossary-separation-of-duty] The same entry says it can be enforced statically, by
defining roles that conflict so that one user cannot hold them together, or dynamically, at the
moment of access, and it gives the two-person rule as an example of the dynamic
form.[^nist-glossary-separation-of-duty] NIST SP 800-53 Rev. 5 sets the principle out as control
AC-5. Change approval, on this page, means the configuration change control of control CM-3 in the
same catalogue, together with the restrictions on who may make changes in control
CM-5.[^nist-800-53] The page reads what these controls ask, item by item, and what they leave each
organisation to decide. It applies to software delivery of any kind, including an AI SDLC (the
software development lifecycle with AI agents doing part of the work). The control statements quoted
here say nothing specific to agents; how this site applies them to a change an agent wrote is covered
on [Change controls and standards](change-controls-and-standards.html#separation-of-duties-when-an-agent-writes-the-change).

## Why it matters

The NIST glossary gives the reason for separation of duties directly: no single user should hold
enough privilege to misuse the system alone.[^nist-glossary-separation-of-duty] Configuration
control, in the definition NIST SP 800-53 Rev. 5 takes from SP 800-128, protects a system against
improper modifications before, during and after it goes into
service.[^nist-glossary-configuration-control] SP 800-128 also expects changes to be analysed for
security impact, tested and approved before they are implemented.[^nist-800-128] Taken together, the
three controls on this page cover who holds which duties, how a change is decided and recorded, and
who is able to make a change at all.

Several pages on this site rely on these controls without settling them. Assurance pages read a
delivery record to show that a change was approved by someone other than its author. Core and
Lifecycle pages say that who may grant an exception, or how decision rights divide between job
titles, belongs to the operating model. The controls answer that question in one particular way: they
require the organisation to define and document its own answer, and they do not supply one. Without
that definition, a record can show that a named person approved a change, but nothing shows that the
person was the one entitled to.

## How it works

The sub-sections follow the controls. Quoted wording comes from the control statements of NIST SP
800-53 Rev. 5, catalogue release 5.2.0; a bracketed assignment is a value the organisation fills in
for itself.[^nist-800-53]

### AC-5: separation of duties

The base control has two parts.[^nist-800-53]

- **a.** "Identify and document [Assignment: organization-defined duties of individuals requiring
  separation]". The object of the control is the duties of individuals that require separation: the
  organisation decides which duties need to be kept apart, identifies them and writes them down. The statement uses the organisation's own definition,
  not a list that NIST supplies.
- **b.** "Define system access authorizations to support separation of duties." The separation is
  then carried by what the system allows each person to do. How access is granted to an agent's
  identity, and reviewed, is the subject of [Agent permissions](agent-permissions.html).

How AC-5 applies when an agent produced the change is set out on
[Change controls and standards](change-controls-and-standards.html#separation-of-duties-when-an-agent-writes-the-change).

### ISO/IEC 27001: segregation of duties

ISO/IEC 27001, the ISO and IEC standard for information security management systems, has a
control on segregation of duties in its Annex A, which a certification body's article numbers
A.5.3.[^tuvnord-iso27001-a53] The wording of
the control is published by ISO and is not restated here; the text of the edition an organisation is
certified against is the authority on what it requires.

### CM-3: configuration change control

CM-3 sets out configuration change control as lettered parts, a to g. The list keeps the control's
own order.[^nist-800-53]

- **a.** "Determine and document the types of changes to the system that are
  configuration-controlled". Most of the parts that follow speak of configuration-controlled changes,
  so this part sets their reach: the organisation decides which kinds of change fall under the
  control, and records that decision.
- **b.** Review proposed configuration-controlled changes and "approve or disapprove such changes with
  explicit consideration for security and privacy impact analyses". Approval is a decision with two
  possible outcomes, taken in the light of the change's security and privacy impact.
- **c.** "Document configuration change decisions associated with the system". The decision itself,
  approval or disapproval, is documented, not only the change it concerns.
- **d.** Implement approved configuration-controlled changes.
- **e.** "Retain records of configuration-controlled changes to the system for [Assignment:
  organization-defined time period]". The organisation sets the period; the control asks that the
  records of each change are kept for it.
- **f.** Monitor and review activities associated with configuration-controlled changes.
- **g.** Coordinate and provide oversight for configuration change control activities through a
  configuration change control element that the organisation defines, which convenes on terms the
  organisation also defines. The statement leaves both the element and when it meets to the
  organisation.

An enhancement to the base control, CM-3(4) Security and Privacy Representatives, requires
"[Assignment: organization-defined security and privacy representatives] to be members of the
[Assignment: organization-defined configuration change control element]".[^nist-800-53]

### CM-5: access restrictions for change

The base control is one sentence: "Define, document, approve, and enforce physical and logical access
restrictions associated with changes to the system."[^nist-800-53] Each of the four verbs is its own
obligation. A restriction that is defined
and documented but not enforced leaves the system open to change by anyone who has access to it; one
that is enforced but never documented or approved cannot be checked against what was intended.

An enhancement, CM-5(4) Dual Authorization, reads: "Enforce dual authorization for implementing
changes to [Assignment: organization-defined system components and system-level
information]."[^nist-800-53] The organisation chooses which components and which system-level
information need it.

### What the controls leave to the organisation

Read together, the statements set obligations and leave their content to the
organisation:[^nist-800-53]

- **AC-5:** which duties of individuals require separation, identified and documented.
- **CM-3:** which types of change are configuration-controlled, how long records are kept, which
  element oversees change control and when it convenes, and, under CM-3(4), which security and
  privacy representatives sit on it.
- **CM-5:** the access restrictions for change themselves, which the organisation defines,
  documents and approves, and, under CM-5(4), which components and system-level information need
  dual authorisation.

None of the base statements quoted above names a job title, an approval chain or a number of
approvers; the control statements leave this to the organisation. This site fixes no split of
decision rights either. Who approves which kind of change, and who may grant an exception, is for
each organisation to define and document, as these controls ask. Where the question is narrower,
the site answers it in place: who approves a change under change control is set in the catalog row
[W32](workflow-catalog.html#W32), and how a departure from a rule is requested and recorded is in
row [W33](workflow-catalog.html#W33) and on
[Check results and decisions](check-results-and-decisions.html#departures-from-a-rule).

## Where it sits on the map

The page covers the box "Separation of duties and change approval" in the Operating model column of
the enablement band, band 4, which holds the tools, people and the operating model that agent-assisted
delivery relies on. Pages in other bands leave decision rights to this box: the core band's
[Rule registry](rule-registry.html#entering-changing-and-retiring-rules) for who may grant an
exception, the assurance band's [Check results and decisions](check-results-and-decisions.html) for
the same question, and the lifecycle band's [Operate](operate.html#roles) phase and its
[periodic evidence checkpoint](inspect-and-adapt.html) for how decision rights divide between titles.
This page's answer to all of them is that the controls require the organisation to define and
document those rights. In the assurance band below,
[Change controls and standards](change-controls-and-standards.html) traces an outside control
through rules, checks and records, and [Agent permissions](agent-permissions.html) covers access
grants and their review; both apply these controls to delivery evidence. Decisions land in the
[Evidence schema](evidence-schema.html#agent-findings-and-decisions) with the person who decides,
and [Release readiness](release-readiness.html) reads those records rather than asking again.

## Pitfalls

- **Treating the control as naming the approver.** The statements leave the duties, the oversight
  element and its members to the organisation.[^nist-800-53] Sign: an approval rule justified by the
  control alone, with no organisation document that defines the duties or the approving role.
- **Approving a change without a record of the decision.** CM-3 asks for change decisions to be
  documented (part c) and for records of controlled changes to be retained (part
  e).[^nist-800-53] Sign: a change in service for which no approval or disapproval can be found, or
  whose record is gone before the period the organisation set has passed.
- **Restricting access for change without documenting or approving the restriction.** CM-5 asks for
  all four of define, document, approve and enforce.[^nist-800-53] Sign: access settings on the system
  that no approved document explains, or a documented restriction that the access settings do not
  reflect.
- **Approval moved entirely outside the team.** Sign: the only approval a change can receive comes
  from a body outside the team that builds it, whatever the change's type. DORA's findings on
  heavyweight approval are set out on
  [Change controls and standards](change-controls-and-standards.html#approvals-that-stay-with-people).

## Related

- Assurance: [Change controls and standards](change-controls-and-standards.html),
  [Agent permissions and access review](agent-permissions.html) and
  [Check results and decisions](check-results-and-decisions.html).
- Core: [Workflows](workflows.html#the-three-roles-agent-checks-and-people),
  [Rule registry](rule-registry.html) and [Evidence schema](evidence-schema.html).
- Lifecycle: [Release readiness](release-readiness.html), [Operate](operate.html) and
  [Inspect and Adapt](inspect-and-adapt.html)[^safe-inspect-and-adapt], the periodic evidence checkpoint.
- Enablement: [Tool access and isolation](tool-access-and-isolation.html) and
  [CI runner and change host](ci-runner-and-change-host.html): what bounds an agent's access at run
  time, and where required checks and review hold a change.
- Workflow catalog rows: change control ([W32](workflow-catalog.html#W32)) and exception handling
  ([W33](workflow-catalog.html#W33)).
- Terminology: [separation of duties](glossary.html#separation-of-duties) and
  [change control](glossary.html#change-control).

## Sources

- Separation of duty, its static and dynamic forms and the two-person rule: the NIST
  glossary.[^nist-glossary-separation-of-duty]
- The control statements of AC-5, CM-3, CM-3(4), CM-5 and CM-5(4): NIST SP 800-53 Rev. 5, catalogue
  release 5.2.0.[^nist-800-53] The discussion text NIST publishes with each control is not drawn on.
- Configuration control and security impact analysis before implementation: the NIST glossary's SP
  800-53 Rev. 5 definition[^nist-glossary-configuration-control] and NIST SP 800-128.[^nist-800-128]
- The existence and number of the ISO/IEC 27001 Annex A control on segregation of duties: a
  certification body's article on that control.[^tuvnord-iso27001-a53] The page does not restate the
  ISO wording.
- Reading the controls for what they leave to the organisation, and the signs given for each pitfall,
  are this site's reading of the control statements; the statements themselves do not list pitfalls.
