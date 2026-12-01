---
id: brownfield
type: context-variant
band: context
map_box: "Brownfield"
title: Brownfield
summary: Changing a system that already has code and users and whose behaviour is only partly specified or tested, how characterisation tests and seams let a team pin down what the code does before changing it, and which kinds of gate move as a result.
key_terms: [ai-sdlc, characterisation-test, seam, regression-testing, independent-basis, specification-readiness, rule-registry, risk-tier]
sources: [dora-test-automation, feathers-characterization-testing, swe-book-hyrums-law, feathers-wewlc-book, fowler-legacy-seam, fowler-selftesting, jimenez-swe-bench, tw-radar-genai-legacy, ferri-legacy-modernization-genai, bockeler-legacy-onboarding, panda-regression-tests-nobody-writes, istqb-rbt, incident-istqb-regression-testing, istqb-maintenance-testing, istqb-test-basis]
related: [full-feature-flow, greenfield, modernisation-and-migration, refactor-and-tech-debt, migration-and-rollback, risk-tier, specification, spec-readiness, design, design-conformance, develop-build-qa, pull-request-verification, rule-registry, engineer-role]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A brownfield project changes a system that already exists. The system has code in use, people or
other systems that rely on it, and behaviour that is only partly written down or covered by tests.
That definition is this site's framing: no public source read for this page defines the term for
software, although DORA's guidance on test automation speaks of "a brownfield system" as one a team is
already working on[^dora-test-automation]. Three signs identify the situation: the code is running and
in use, nobody can point to a complete statement of what it does, and the existing tests do not cover
the parts a change will touch.

What sets this work apart is that the change has to respect behaviour nobody has stated. Michael
Feathers puts it this way: "When a system goes into production, in a way, it becomes its own
specification."[^feathers-characterization-testing] Users also come to rely on behaviour that was never
promised. Hyrum's Law, which Titus Winters names after Hyrum Wright in *Software Engineering at Google*,
holds that with enough users of an interface, every observable behaviour of a system will be depended
on by somebody, whatever its contract says[^swe-book-hyrums-law]. Feathers' book *Working Effectively
with Legacy Code* is about this situation: its publisher describes it as handling legacy code without
rewriting it all, with tests that keep developers from changing the application
unintentionally[^feathers-wewlc-book]. In an AI SDLC (the software development lifecycle with AI agents
doing part of the work), an agent making the change has to respect the same unstated behaviour.

This page covers changes inside a system that stays in place. Replacing a system step by step is
covered on [Modernisation and migration](modernisation-and-migration.html); restructuring code without
changing its behaviour, as a flow of its own, on [Refactor and tech debt](refactor-and-tech-debt.html);
and moving data or schema under a running system on
[Migration and rollback](migration-and-rollback.html).

## What changes

The [full-feature flow](full-feature-flow.html) starts from intended behaviour: a specification says
what the product should do, and tests check the code against it. For the parts of a brownfield system
that a change touches, that order does not hold, because what the code does today counts as a
requirement until someone decides otherwise.

### Recording what the code does now

A characterisation test records what the code does, not what it should do. Feathers calls such tests
"descriptions of what we have rather than statements of correctness", and says they are particularly
useful before refactoring or rewriting, because running them shows at once whether behaviour has
changed[^feathers-characterization-testing]. He writes one in four steps: break the dependencies around
the code so that it runs under test, which he calls the hardest part; write a test with a dummy
expected value; run it and read the actual value from the failure; then put that value in the test and
name the test for what the code does. Where a test exposes behaviour that looks wrong, he advises
leaving the test in place unless the behaviour has been established as a
bug[^feathers-characterization-testing].

### Getting code under test with seams

Recording behaviour needs the code to run inside a test, which code tangled in its dependencies may not
do. Feathers' answer is the seam, "a place where you can alter behavior in your program without
editing in that place", in his words as quoted by Martin Fowler, who credits Feathers with coining the
term for legacy systems[^fowler-legacy-seam]. Each seam has an enabling point, where the choice between
one behaviour and another is made, and seams break dependencies to make testing simpler. The same idea
redirects calls to new modules when a system is replaced piece by piece[^fowler-legacy-seam], which is
the subject of [Modernisation and migration](modernisation-and-migration.html).

### Adding tests without stopping to retrofit

DORA advises a team already working on a brownfield system not to stop and retrofit a comprehensive
suite of automated tests, but to write a small number of acceptance tests for the high-value
functionality. Coverage then grows step by step as the product evolves, and each bug found gains a unit
test so the same error is caught earlier next time[^dora-test-automation]. Fowler describes the same
response to a bug: write a test that exposes it, and only then fix it[^fowler-selftesting].

### Behaviour nobody wrote down

When a characterisation test turns up behaviour that no document records, the behaviour becomes an
input to the change's specification, which keeps it, changes it on purpose, or records it as an open
question. [Specification](specification.html) describes the phase, and
[Specification readiness](spec-readiness.html#decision) explains why a gap is marked rather than filled:
an agent given a specification that is silent on a point still produces something. Carrying recorded
behaviour into the specification in this way is this site's recommended practice.

### Agents in existing code

Public evidence here is thin and recent. The research benchmark SWE-bench takes its tasks from real
issues in open-source Python repositories, and its authors say resolving them requires coordinating
changes across several functions, classes and files[^jimenez-swe-bench]. The Thoughtworks Technology Radar placed the use of generative AI to
understand legacy codebases in its Adopt ring in November 2025, saying it helps developers surface
business rules, summarise logic and identify dependencies[^tw-radar-genai-legacy]. Thoughtworks authors
writing on martinfowler.com recommend using it as an assistant, with the human in full control of its
outputs[^ferri-legacy-modernization-genai].

On tests the record is less encouraging. In Birgitta Böckeler's 2024 experiment on one open-source
codebase, AI suggestions for tests on untested, entangled code were not viable, and she suspected that
using AI to add unit tests to a codebase without them would, in most cases, not
succeed[^bockeler-legacy-onboarding]. That is one practitioner's experience with the tools of that year,
not a finding about current agents. A practitioner article gives the reason to record behaviour first
when an assistant is involved: if it drafts a large refactor and updates the tests in the same pass, a
baseline captured beforehand is one of the few checks that does not share the change's
assumptions[^panda-regression-tests-nobody-writes]. This is the
[independent basis](glossary.html#independent-basis) idea applied to existing code. Having an agent
propose characterisation tests before it changes code, with a person reading them before they are
relied on, is this site's recommended practice; no study read for this page tests it.

## Gates that move

Each item names a kind of gate and where it moves against the full-feature default. None of them is a
fixed set that every brownfield change must pass.

- **A record of current behaviour moves ahead of the change.** For the code a change will touch,
  characterisation tests come before implementation, so a change in behaviour shows up when they
  run[^feathers-characterization-testing].
- **Verification weight shifts toward unchanged behaviour.** The ISTQB glossary defines regression
  testing as change-related testing that detects whether defects have been introduced or uncovered in
  unchanged areas of the software[^incident-istqb-regression-testing], and names maintenance testing,
  which evaluates the effect of changes made to an operational system or its
  environment[^istqb-maintenance-testing]. On a brownfield change the existing and characterisation
  tests carry the regression role, beside the tests that confirm the new behaviour;
  [Develop, Build and QA](develop-build-qa.html#qa) separates the two.
- **The test basis includes what the code does.** ISTQB defines the test basis as the body of knowledge
  used as the basis for test analysis and test design[^istqb-test-basis]. Where no specification covers
  a behaviour, this site reads the recorded behaviour as part of that basis until the specification
  settles it.
- **A few high-value acceptance tests come before broad coverage,** rather than a retrofitted full
  suite, as DORA advises[^dora-test-automation].
- **Constraints found in the code become registered rules.** Legacy code holds business rules that can
  be surfaced[^tw-radar-genai-legacy], and the rule registry page describes how a rule found
  [in passing](rule-registry.html#entering-changing-and-retiring-rules) becomes an entry. Applying that
  to rules found in existing code is this site's recommended practice.
- **The readiness decision takes undocumented behaviour as an input,** as set out under "Behaviour
  nobody wrote down" above.

## Risk tier

A [risk tier](glossary.html#risk-tier) is an organisation's own classification of a change by the
likelihood and impact of its failing, explained on [Risk tier](risk-tier.html); this page names no tier.
Brownfield work changes what drives that likelihood and impact:

- **Unknown behaviour raises likelihood.** Feathers recounts fixing a bug and finding that users had
  depended on the behaviour he removed[^feathers-characterization-testing].
- **More users raise impact.** *Software Engineering at Google* says that given enough time and enough
  users, even the most innocuous change will break something[^swe-book-hyrums-law].
- **Missing tests raise likelihood, and often come with harder code.** In Böckeler's experience, a lack
  of unit tests often correlates with low modularity and cohesion[^bockeler-legacy-onboarding].
- **Characterisation tests and seams lower likelihood.** A change in behaviour shows up as soon as the
  tests run[^feathers-characterization-testing], and seams break the dependencies that stop code being
  tested[^fowler-legacy-seam].

Changes that move data or schema follow their own flow, on
[Migration and rollback](migration-and-rollback.html).

## Workflows affected

- [Catalog row W05](workflow-catalog.html#W05) is the catalog's row for this project type; this page
  does not restate it.
- [Specification readiness](spec-readiness.html): behaviour found by characterisation tests and not
  yet settled is among the open questions the decision records.
- [Design conformance](design-conformance.html): the workflow checks a plan against the decisions,
  principles and constraints on record.
- [Pull-request verification](pull-request-verification.html): characterisation and existing tests run
  on the revision as the regression evidence for unchanged behaviour.

## Related

- [Full feature](full-feature-flow.html): the default flow.
- [Greenfield](greenfield.html): a system with no existing code.
- [Modernisation and migration](modernisation-and-migration.html),
  [Refactor and tech debt](refactor-and-tech-debt.html) and
  [Migration and rollback](migration-and-rollback.html): the neighbouring kinds of work on existing
  systems.
- [Risk tier](risk-tier.html): likelihood and impact of a change.
- [Specification](specification.html), [Design](design.html) and
  [Develop, Build and QA](develop-build-qa.html): the phases a change passes through.
- [Rule registry](rule-registry.html) and [Engineers](engineer-role.html).
- Terminology: [characterisation test](glossary.html#characterisation-test) and
  [seam](glossary.html#seam), after Michael Feathers[^feathers-characterization-testing][^fowler-legacy-seam];
  [regression testing](glossary.html#regression-testing), after ISTQB[^incident-istqb-regression-testing].

## Sources

- Characterisation tests, how to write one, and production behaviour as its own specification: Michael
  Feathers, "Characterization Testing"[^feathers-characterization-testing]; the book *Working
  Effectively with Legacy Code*, from its publisher's description only[^feathers-wewlc-book].
- Seams and their enabling points: Martin Fowler, "Legacy Seam"[^fowler-legacy-seam].
- Hyrum's Law and change breaking users: *Software Engineering at Google*,
  chapter 1[^swe-book-hyrums-law].
- Test automation on brownfield systems and a test for each bug: DORA's test automation
  capability[^dora-test-automation]; Martin Fowler, "Self Testing Code"[^fowler-selftesting].
- Test terms: the ISTQB glossary on risk-based testing, regression testing, maintenance testing and the
  test basis[^istqb-rbt][^incident-istqb-regression-testing][^istqb-maintenance-testing][^istqb-test-basis].
- Agents and generative AI in existing code: Jimenez et al., SWE-bench (ICLR 2024)[^jimenez-swe-bench];
  the Thoughtworks Technology Radar[^tw-radar-genai-legacy]; Ferri, Coggrave and Sheth on
  martinfowler.com[^ferri-legacy-modernization-genai]; Birgitta Böckeler's 2024
  experiment[^bockeler-legacy-onboarding]; Sancharini Panda on the Stack Overflow
  Blog[^panda-regression-tests-nobody-writes].
- This site's recommended practice, which no public source states: the definition of brownfield in
  these words; carrying recorded behaviour into the specification; reading recorded behaviour as part of the test basis; registering
  rules found in existing code; and having an
  agent propose characterisation tests that a person reads before they are relied on.
