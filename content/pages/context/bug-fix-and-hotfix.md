---
id: bug-fix-and-hotfix
type: context-variant
band: context
map_box: "Bug fix · Hotfix *"
title: Bug fix and hotfix
summary: The flow that corrects a defect by first reproducing its failure as a test, and its expedited form, the hotfix, which takes the same kind of fix to production without waiting for a planned release.
key_terms: [ai-sdlc, hotfix, independent-basis, regression-testing, could-not-run, failure-path, export-example, postmortem, risk-tier]
sources: [incident-istqb-failure, incident-istqb-defect, fowler-selftesting, incident-istqb-confirmation-testing, incident-istqb-regression-testing, istqb-hotfix, sre-book-managing-incidents, sre-book-emergency-response, dora-streamlining-change-approval, nist-800-128, incident-sre-book-postmortem]
related: [full-feature-flow, incident-feedback, operate, specification, deploy, deploy-verification, release, pull-request-verification, check-results-and-decisions, change-controls-and-standards, harness-engineering, dependency-and-cve-fix, migration-and-rollback, risk-tier]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A bug fix corrects a defect in software that is already built. A hotfix is the same kind of fix
taken to production without waiting for the next planned release, so one page covers both: the
change is alike, the path to production differs. In an AI SDLC (the software development lifecycle
with AI agents doing part of the work), both start from something observed in the software rather
than something requested of it, which sets them apart from the
[full feature flow](full-feature-flow.html).

### Bug fix

The ISTQB glossary defines a failure as "an event in which a component or system does not meet its
requirements within specified limits during its execution"[^incident-istqb-failure], and a defect,
with bug among its synonyms, as "an imperfection or deficiency in a work product where it does not
meet its requirements or specifications or impairs its intended use"[^incident-istqb-defect]. As this
site reads them, a report describes a failure, and a bug fix removes the defect behind it.

The work starts by reproducing the failure. Martin Fowler describes the usual reaction of a team with
self-testing code as to "first write a test that exposes the bug", and only then to fix it, so that
it stays fixed[^fowler-selftesting]. Confirmation testing then confirms "that a failure caused by
that defect does not reoccur"[^incident-istqb-confirmation-testing], and regression testing detects
whether defects have been introduced or uncovered in unchanged areas[^incident-istqb-regression-testing].
Written from the observed failure before any fix exists, the reproducing test does not share the
fix's assumptions: it is an [independent basis](glossary.html#independent-basis) for verification.

Some failures cannot be reproduced in an ordinary test environment. In the customer-record export,
this site's hypothetical feature that lets users export customer records, a scheduled full export far
larger than the 50k-row load scenario times out in a hypothetical production incident, and the data
volume it needs may not exist in test. How that reproduction is recorded, as
[could_not_run](glossary.html#could-not-run) and never as a pass, is under
[failure paths](incident-feedback.html#failure-paths) on Incident feedback.

### Hotfix

The ISTQB glossary defines a hotfix as "a software release to fix critical defects without waiting
for a planned release"[^istqb-hotfix]. Two marks recognise one: the defect is critical, and the fix
ships outside the planned schedule, which this site calls the expedited path.

The pressure behind a hotfix is that users are affected now. The site reliability engineering (SRE)
book gives as incident practice "Stop the bleeding, restore service, and preserve the evidence for
root-causing"[^sre-book-managing-incidents], and says of emergencies that "The highest priority is to
resolve the issue at hand quickly"[^sre-book-emergency-response]. Restoring service itself is
incident remediation, [W27](workflow-catalog.html#W27), described on
[Operate](operate.html#managing-incidents). A fix made on the spot is the kind of change that takes
the expedited path.

## What changes

Against the [full feature flow](full-feature-flow.html), a bug fix begins from a reported failure, not
a new requirement. The specification exists, and the defect departs from it or from intended
use[^incident-istqb-defect]; the first artefact is the reproducing test[^fowler-selftesting], not a
specification. As recommended practice, when the failure shows the specification was wrong or
silent, the fix also goes back through [Specification](specification.html), as in
[the export's follow-up](harness-engineering.html), where the readiness questions gain one about the
largest export expected.

A hotfix changes the release, not the fix[^istqb-hotfix]. DORA advises making "your regular change
management process fast and reliable enough that you can use it to make emergency changes
too"[^dora-streamlining-change-approval]. Where a separate path exists, NIST SP 800-128 lists among
change control procedures requirements for unscheduled changes "that are tailored to support
expedited reviews and approvals", and, separately, for "retroactive analysis, testing, and approval of
changes that are implemented outside of the change control process"[^nist-800-128].

## Gates that move

The default flow's gates are named by kind on
[Full feature flow](full-feature-flow.html#gates-that-move); these are the ones that move here.

**For a hotfix, the release itself moves.** It ships outside the planned release[^istqb-hotfix], by
the path described under What changes.

**A reproducing test moves to the front**, written before the fix[^fowler-selftesting].

**Confirmation and regression tests follow the fix**[^incident-istqb-confirmation-testing][^incident-istqb-regression-testing],
with the other required checks at [pull-request verification](pull-request-verification.html).

**A postmortem closes the expedited change.** "Once the emergency has been mitigated, do not forget
to set aside time to clean up, write up the incident"[^sre-book-emergency-response]. A postmortem
records the incident, its impact, the actions taken, root causes and follow-up
actions[^incident-sre-book-postmortem].

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change by the
likelihood and impact of its failure ([Risk tier](risk-tier.html)). No public source found places a
bug fix or a hotfix in any tier; these factors move the judgement.

- **Users affected now raise impact.** As this site reads it, a defect harming users while open weighs
  more than one caught before release, the order incident practice follows when it puts restoring
  service first[^sre-book-managing-incidents].
- **A shortened path raises likelihood.** In the SRE book's accounts, one emergency followed a less
  stringent canary process, and in another, automation "lacked the appropriate sanity checks on the
  commands it sent"[^sre-book-emergency-response].
- **An untested way back raises it.** A third account admits "we hadn't tested our rollback
  procedures in a test environment"[^sre-book-emergency-response]; going back is decided in
  [W27](workflow-catalog.html#W27).
- **A reproducing test lowers likelihood of recurrence**[^fowler-selftesting][^incident-istqb-confirmation-testing].

## Workflows affected

Each catalog row holds its workflow's own definition; these behave differently for a fix.

- [Incident remediation](workflow-catalog.html#W27): restoring service, where a fix made on the spot
  meets the expedited path.
- [Exception handling](workflow-catalog.html#W33): the recorded departure when a hotfix ships ahead of
  a required result.
- [Incident feedback](incident-feedback.html) ([W28](workflow-catalog.html#W28)): starts once the
  postmortem has been reviewed.
- [Pull-request verification](pull-request-verification.html): runs the reproducing, confirmation and
  regression tests on the fix's revision.
- [Deploy verification](deploy-verification.html): judges the fix in production; as recommended
  practice, a hotfix passes through it like any deployment.

## Related

- [Full feature flow](full-feature-flow.html), the default this flow differs from; phases
  [Specification](specification.html), [Deploy](deploy.html), [Release](release.html) and
  [Operate](operate.html).
- [Check results and decisions](check-results-and-decisions.html) and
  [Change controls and standards](change-controls-and-standards.html).
- [Dependency and CVE fix](dependency-and-cve-fix.html) for vulnerability patches;
  [Migration and rollback](migration-and-rollback.html) for reversing a data change;
  [Risk tier](risk-tier.html).
- Terminology: [hotfix](glossary.html#hotfix), [postmortem](glossary.html#postmortem) and
  [the export example](glossary.html#export-example).

## Sources

- Failure, defect, confirmation testing, regression testing and hotfix: the ISTQB
  glossary[^incident-istqb-failure][^incident-istqb-defect][^incident-istqb-confirmation-testing][^incident-istqb-regression-testing][^istqb-hotfix].
- Reproducing a bug as a test first: Martin Fowler[^fowler-selftesting].
- Incidents, emergencies and postmortems: the SRE book[^sre-book-managing-incidents][^sre-book-emergency-response][^incident-sre-book-postmortem].
- Emergency changes: DORA[^dora-streamlining-change-approval].
- Unscheduled changes: NIST SP 800-128[^nist-800-128].
- This site's reading and recommended practice, which no public source states: the report-and-fix
  reading, sending a fix back through specification, and how user impact weighs in a tier.
