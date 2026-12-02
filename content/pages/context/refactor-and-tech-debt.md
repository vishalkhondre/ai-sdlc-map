---
id: refactor-and-tech-debt
type: context-variant
band: context
map_box: "Refactor / tech debt"
title: Refactor and technical debt
summary: Changing a system's internal structure without changing what it observably does, why tests that existed before the change are the evidence that behaviour held, how technical debt is taken on or paid down as a recorded decision, and which kinds of gate move as a result.
key_terms: [ai-sdlc, technical-debt, acceptance-criteria, regression-testing, independent-basis, fitness-function, architecture-decision-record, rule-registry, risk-tier]
sources: [fowler-definition-of-refactoring, refactoring-com, fowler-refactoring-malapropism, fowler-refactoring-boundary, cunningham-wycash-1992, fowler-technical-debt, fowler-technical-debt-quadrant, fowler-refactoring-ch4, fowler-selftesting, istqb-acceptance-criteria, incident-istqb-regression-testing, nygard-adr, fowler-adr-bliki, thoughtworks-radar-fitness, ford-ea-fitness-ch2, fowler-test-coverage, dora-small-batches, dora-ai-capabilities-impact]
related: [develop-build-qa, pull-request-verification, design-conformance, validators, rule-registry, engineer-role, architect-role, brownfield, modernisation-and-migration, risk-tier, full-feature-flow]
review_record: content/reviews/1.9.0-context.md
---

## What it is

Refactoring, in Martin Fowler's definition, is a change made to the internal structure of software
to make it easier to understand and cheaper to modify without changing its observable
behaviour[^fowler-definition-of-refactoring]. He describes it as a disciplined technique whose heart
is "a series of small behavior preserving transformations", with the system kept fully working after
each one[^refactoring-com]. The word is narrower than everyday use suggests. Fowler keeps the
word restructuring for any rearrangement of parts, and says a system left broken for days while a team is
"refactoring" it is not being refactored in his sense[^fowler-refactoring-malapropism]. In an AI SDLC
(the software development lifecycle with AI agents doing part of the work), the same definition holds
whether a person or an agent makes the edit.

The same flow covers technical debt. Ward Cunningham introduced the debt
metaphor in a 1992 experience report: "Shipping first time code is like going into debt." A little
debt speeds development if it is paid back promptly, and the danger lies in not repaying it, because
time spent on not-quite-right code counts as interest[^cunningham-wycash-1992]. The report speaks of
debt, not of technical debt in those words. Fowler, crediting Cunningham with the metaphor, describes
the debt as cruft, deficiencies in internal quality that make a system harder to modify and extend:
the extra effort each new feature costs is the interest, and cleaning up the cruft pays off the
principal[^fowler-technical-debt].

A change belongs to this flow when its purpose is structural and nobody expects users, callers or
stored data to see a difference. Getting untested code under test is covered on
[Brownfield](brownfield.html), and replacing a whole system step by step on
[Modernisation and migration](modernisation-and-migration.html).

## What changes

The [full feature flow](full-feature-flow.html) starts from new intended behaviour, written down and
then built. Here the intended behaviour is the behaviour the system already has, so the work is
judged against what existed before rather than against a new specification.

**Tests are a precondition.** Fowler writes that refactoring "can't come alone": to do it properly he
needs "a solid suite of tests to spot my inevitable mistakes"[^fowler-refactoring-ch4]. Without
self-testing code, developers in an ageing codebase can end up afraid to refactor; with it, cleaning
up small problems can be done safely[^fowler-selftesting]. Where the area has no such tests, the work
starts by recording what the code does now, as
[Brownfield](brownfield.html#recording-what-the-code-does-now) describes.

**The work moves in small steps.** Each step is small, so it is less likely to go wrong, and without
tool support Fowler relies on small steps and frequent testing to catch mistakes[^refactoring-com].
The steps happen inside [Develop, Build and QA](develop-build-qa.html). Specification and design have
little new to settle, unless the target is a structure that an architecture decision governs.

**Debt is a decision, taken knowingly or found later.** Fowler's technical debt quadrant divides debt
into reckless or prudent and deliberate or inadvertent, and says the useful distinction is between
prudent and reckless debt, not between debt and none. In the prudent, deliberate case the team knows
it is taking on a debt, and even the best teams find debt to deal with as a project goes
on[^fowler-technical-debt-quadrant]. Weighing interest against principal helps decide which cruft to
tackle, and Fowler's usual advice is to pay the principal off gradually[^fowler-technical-debt].

This site's recommended practice is to record each deliberate decision to take on or pay down debt as
an architecture decision record, Michael Nygard's short record of one decision with its context and
consequences[^nygard-adr], which Fowler describes as capturing a single decision and its significant
ramifications[^fowler-adr-bliki]; [Architects](architect-role.html#recording-the-decision) sets out
the form. Where the debt is a rule that no check yet enforces, the same practice enters it as a known
gap on that rule's entry in the [rule registry](rule-registry.html#owners-and-known-gaps). No public
source read for this page names either place for debt.

## Gates that move

Each item names a kind of gate and where it moves against the full feature flow, the default. None of them is a
fixed set that every refactoring must pass.

- **Acceptance criteria for new behaviour drop out.** Acceptance criteria are the criteria a work
  product must satisfy to be accepted by its stakeholders[^istqb-acceptance-criteria]. Since the
  definition rules out a change to observable behaviour[^fowler-definition-of-refactoring], this site
  reads a refactoring as having none of its own: the existing behaviour is the criterion.
- **Regression evidence becomes the main gate.** The ISTQB glossary defines regression testing as
  change-related testing that detects whether defects have been introduced or uncovered in unchanged
  areas of the software[^incident-istqb-regression-testing]. In a refactoring, every area is meant to
  be unchanged.
- **The evidence comes from tests that existed before the change.** Tests written or rewritten in the
  same change can share its assumptions, which an [independent basis](glossary.html#independent-basis)
  for verification is meant to avoid. Requiring that the suite judging a refactoring predate it, and
  reviewing any edit to an existing test as a possible change of behaviour, is this site's recommended
  practice; Fowler's need for a solid suite[^fowler-refactoring-ch4] supports it without saying it in
  those words.
- **A fitness function can gate a structural target.** Where the aim is a structural property, an
  architectural fitness function provides "an objective integrity assessment of some architectural
  characteristics" and may draw on unit tests, metrics and
  monitors[^thoughtworks-radar-fitness][^ford-ea-fitness-ch2]. How such checks run with the build is
  set out under
  [architecture rules checked with the build](validators.html#fitness-functions-for-architecture-rules).
- **Review reads the steps as well as the result.** At
  [pull-request verification](pull-request-verification.html), a reviewer can check that the change is
  made of small steps that each leave the system working, as Fowler's description
  requires[^refactoring-com]; a change that kept the system broken along the way is restructuring, not
  refactoring[^fowler-refactoring-malapropism].

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change by the
likelihood and impact of its failing, explained on [Risk tier](risk-tier.html); this page names no
tier. For this work, what moves it is the following.

- **Test coverage of the area.** An area without tests raises likelihood, since tests are what catch
  the mistakes[^fowler-refactoring-ch4]. Coverage tools help find untested parts of a codebase but say
  little, as a number, about how good the tests are[^fowler-test-coverage], so a high figure does not
  by itself lower the tier.
- **Size of the change.** Small steps lower likelihood[^refactoring-com]; DORA notes that large
  changes are difficult to review, test and integrate safely[^dora-small-batches].
- **Broad edits made by an agent.** DORA warns that AI can easily generate massive blocks of code that
  are hard to review and test[^dora-ai-capabilities-impact], and calls working in small batches
  especially important with AI coding assistants[^dora-small-batches]. Neither source is about
  refactoring. Asking an agent for one small step at a time, with the existing tests run after each,
  is this site's recommended practice.
- **An unclear boundary of observable behaviour.** Fowler notes that the phrase "observable behavior"
  begs the question of what is observable, and that it essentially means the software still does what
  it did before[^fowler-refactoring-boundary]. Where timing, log output or error text matters to
  someone, stating which of them counts lowers the chance that people judge "unchanged" differently.
- **Debt left unpaid.** It raises the cost of later changes rather than the risk of this one.
  Cunningham warns that whole engineering organisations can be brought to a standstill under the debt
  load of an unconsolidated implementation[^cunningham-wycash-1992].

## Workflows affected

- [Pull-request verification](pull-request-verification.html), catalog row
  [W23](workflow-catalog.html#W23): the regression evidence and the size of the steps are read on the
  revision that would merge. A change that edits a check together with the code that check examines
  goes to a person, as that page's [guardrails](pull-request-verification.html#guardrails) describe;
  treating an edit to an existing test in a refactoring the same way is this site's recommended
  practice.
- [Design conformance](design-conformance.html), catalog row [W08](workflow-catalog.html#W08): where
  the refactoring targets structure, the plan is checked against the decision records in force, and a
  structural decision that can be stated precisely is noted there as a candidate fitness function. A
  refactoring that only tidies code within existing decisions has nothing new for this workflow to
  judge; skipping it in that case is this site's recommended practice.

## Related

- [Full feature flow](full-feature-flow.html): the default flow this page differs from.
- [Brownfield](brownfield.html) and [Modernisation and migration](modernisation-and-migration.html):
  getting existing code under test, and replacing a whole system.
- [Risk tier](risk-tier.html): likelihood and impact of a change.
- [Develop, Build and QA](develop-build-qa.html), where the steps happen, and
  [Pull-request verification](pull-request-verification.html) and
  [Design conformance](design-conformance.html), where they are judged.
- [Architecture rules checked with the build](validators.html#fitness-functions-for-architecture-rules)
  and the [rule registry](rule-registry.html).
- [Engineers](engineer-role.html) and [Architects](architect-role.html): the people who make and
  record these changes.
- Terminology: [technical debt](glossary.html#technical-debt), after Ward
  Cunningham[^cunningham-wycash-1992]; [regression testing](glossary.html#regression-testing), after
  ISTQB[^incident-istqb-regression-testing]; [fitness function](glossary.html#fitness-function);
  [architecture decision record](glossary.html#architecture-decision-record).

## Sources

- Refactoring, its small steps and its boundary: Martin Fowler on refactoring.com and in the bliki
  entries "Definition Of Refactoring", "Refactoring Malapropism" and "Refactoring
  Boundary"[^refactoring-com][^fowler-definition-of-refactoring][^fowler-refactoring-malapropism][^fowler-refactoring-boundary].
- Tests before refactoring: the readable preview of chapter 4 of *Refactoring*, Fowler's "Self Testing
  Code", and the ISTQB glossary on acceptance criteria and regression
  testing[^fowler-refactoring-ch4][^fowler-selftesting][^istqb-acceptance-criteria][^incident-istqb-regression-testing].
- Technical debt: Ward Cunningham's 1992 OOPSLA experience report, and Fowler's "Technical Debt" and
  "Technical Debt Quadrant"[^cunningham-wycash-1992][^fowler-technical-debt][^fowler-technical-debt-quadrant].
- Recording decisions: Michael Nygard and Martin Fowler on architecture decision
  records[^nygard-adr][^fowler-adr-bliki].
- Structure as the target: the Thoughtworks Technology Radar and the readable preview of *Building
  Evolutionary Architectures*[^thoughtworks-radar-fitness][^ford-ea-fitness-ch2].
- Risk: Fowler on test coverage, and DORA on small batches and on AI-generated
  code[^fowler-test-coverage][^dora-small-batches][^dora-ai-capabilities-impact].
- This site's recommended practice, which no public source states: recording debt decisions as
  architecture decision records and as known gaps in the rule registry; reading a refactoring as having
  no acceptance criteria of its own; requiring that the judging tests predate the change; asking an
  agent for one small step at a time; and skipping design conformance for tidying within existing
  decisions.
