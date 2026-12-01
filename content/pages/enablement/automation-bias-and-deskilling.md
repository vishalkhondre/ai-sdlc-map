---
id: automation-bias-and-deskilling
type: concept
band: enablement
map_box: "Automation bias and deskilling in review"
title: Automation bias and deskilling
summary: What human-factors research means by automation complacency, automation bias and the loss of skill under automation, what code-review studies report about the work of review, and how much of that evidence reaches the review of code an agent wrote.
key_terms: [ai-sdlc, automation-complacency, automation-bias, skill-erosion]
sources: [parasuraman-manzey-2010, bainbridge-ironies, casner-2014, bacchelli-bird-2013, sadowski-code-review-2018, yu-habituation-2026, perry-2023, lee-genai-critical-thinking, nist-ai-600-1]
related: [workflows, software-factory, pull-request-verification, develop-build-qa, measurement, skills-and-evals, qa-role, engineer-role]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Automation complacency and automation bias are two effects named in human-factors research on how
people use automated aids. Raja Parasuraman and Dietrich Manzey's review, published in *Human
Factors* in 2010, treats them together: complacency concerns poorer monitoring of automation, which
the review links to multiple-task load, and bias concerns reliance on an imperfect decision aid that
leads to errors; the review argues that the two overlap and that attention is central
to both[^parasuraman-manzey-2010]. Deskilling, in this page's sense, is the loss of skill that
Lisanne Bainbridge described in "Ironies of automation" (*Automatica*, 1983): skills that are not used deteriorate,
so a formerly experienced operator who has been monitoring an automated process may now be an
inexperienced one[^bainbridge-ironies]. In an AI SDLC (the software development lifecycle with AI
agents doing part of the work), both bear on the people who review and accept what agents produce.

## Why it matters

Bainbridge's argument runs against the usual expectation of automation. She writes that the more
advanced a control system is, the more crucial the contribution of its human operator may
be[^bainbridge-ironies]. The operator
who takes over in abnormal conditions, she argues, needs to be more skilled than average, not less,
and less loaded than average, not more[^bainbridge-ironies]. Automating most of a task tends to give
that person the opposite, tiring monitoring and rare chances to act[^bainbridge-ironies].

Delivery with coding agents keeps people at its decision points. The split between what an agent
drafts, what deterministic checks settle and what a named person decides is set out on
[Workflows](workflows.html#the-three-roles-agent-checks-and-people), and the merge call itself on
[Pull-request verification](pull-request-verification.html#human-decision). Each of those decisions
assumes a reviewer who still attends to the output and still has the skill to judge it. The research
on this page asks when that assumption fails. Most of it comes from aviation, process control and
general human-factors work, and only a small part from software; the sections below say which is
which.

## How it works

### Complacency and bias in the research

Parasuraman and Manzey separate the two effects by the conditions in which they appear. Complacency,
in their account, shows up when people handle manual tasks at the same time as monitoring an automated
one, so it is linked to multiple-task load, and it is found in novices and experts alike. Automation
bias appears when people use a decision aid that is not always right, and it shows as two kinds of
error: omission, where the person misses a problem because the aid did not flag it, and commission,
where the person follows the aid's advice when it is wrong. The review reports that bias affects
individuals and teams, and that it is not prevented by training or by instructions to
check[^parasuraman-manzey-2010]. These are findings from experiments with operators of automated
aids, not from software teams.

How these findings, NIST's listing of automation bias among the risks of generative AI, and one user
study of an AI code assistant bear on the division of work between agent, checks and people is
already set out on [Workflows](workflows.html#the-three-roles-agent-checks-and-people) and is not
repeated here[^nist-ai-600-1][^perry-2023].

### Skill erosion

Bainbridge's paper goes further than the claim that skills fade. Physical skills deteriorate when not
used, she writes, particularly the fine adjustment of gain and timing. The knowledge needed to handle
an unusual state of the process develops only through use and through feedback about whether an
action worked, and how quickly a person can recall it depends on how often it is
used[^bainbridge-ironies]. An operator who only watches gets neither the use nor the feedback. She
also argues that people cannot keep up effective attention for long on a source where very little
happens, so rare abnormal events are better caught by an automatic alarm than by a
watcher[^bainbridge-ironies]. Her conclusion is that automated systems need more operator training,
not less[^bainbridge-ironies].

A study by Stephen Casner and colleagues, published in *Human Factors* in 2014, tested the idea
directly. Sixteen airline pilots, seven captains and nine first officers flying one wide-body airliner type
for U.S. carriers, flew routine and non-routine scenarios in a simulator. Their instrument scanning and
manual control skills were mostly intact, with some rustiness. The cognitive skills that manual
flying needs, such as keeping track of the aircraft's position, deciding what to do next and
diagnosing failures, showed more frequent and more serious problems[^casner-2014]. The authors
suggest that keeping those cognitive skills may depend on how actively pilots stay engaged while the
automation flies; pilots who reported more thoughts unrelated to the task had more difficulty with an
unreliable-airspeed event[^casner-2014].

A survey of knowledge workers reported that higher confidence in generative AI went with less
critical thinking, on self-reported data[^lee-genai-critical-thinking]; the
[pitfalls of running connected workflows](software-factory.html#pitfalls) place that finding beside
Bainbridge's. No peer-reviewed study was found that measures loss of skill in software engineers who
work with AI assistants. Applying Bainbridge's and Casner's findings to software development is an
analogy, and this page takes it no further.

### Review load

Code-review research describes what review takes from the people who do it, before any agent is
involved. Alberto Bacchelli and Christian Bird studied review at Microsoft (ICSE 2013): they observed
and interviewed 17 developers across 16 product teams, surveyed 165 managers and 873 programmers, and
classified 570 review comments. Finding defects was the main reason people gave for reviewing, but
reviews turned out to be less about defects than expected: about one comment in eight in their sample
concerned a defect, mostly small, low-level logic problems, and review also brought knowledge
transfer, team awareness and alternative solutions. Understanding the code and the change was the key
part of reviewing, many interviewees named it as their main challenge, and most of their
understanding needs were not met by the tools they had[^bacchelli-bird-2013].

Caitlin Sadowski and colleagues studied review at Google (ICSE-SEIP 2018), using 12 interviews, a
survey of 44 respondents and logs of about 9 million reviewed changes. The foremost reason given for
introducing review there was making code understandable to others, with education and knowledge
transfer; finding bugs was not the foremost reason. The logs show a lightweight process built on a
single reviewer, quick iterations and small changes[^sadowski-code-review-2018]. Both studies place
the main work of review in understanding the change. Neither studied code written by an agent.

### Review of code an agent wrote

The evidence specific to agent-written code is thin. A 2026 preprint by Haoran Yu and colleagues,
not peer-reviewed, examines 11,429 reviews by 400 repeat reviewers of agent-authored pull requests in
public repositories. Over seven months, approval rose while inline comments fell and review took
longer. The authors read this as most consistent with habituation under workload, and state that
causality cannot be established from their observational data[^yu-habituation-2026]. No
peer-reviewed study of complacency or automation bias among reviewers of agent-written code was
found. Connecting the preprint's pattern to Parasuraman and Manzey's effects is this page's analogy,
not a tested result; the preprint does not make that link.

### What the findings cover

The findings on this page are the study results above, each with its population: operators of
automated aids, airline pilots in a simulator, knowledge workers surveyed about their own thinking,
developers at two large software companies, and reviewers in public repositories. None of the studies
tested an intervention in software review.

## Where it sits on the map

The box "Automation bias and deskilling in review" sits in the enablement band, which holds the
tools, people and the operating model that agent-assisted delivery relies on, in its "People & roles" column. The effects it describes act on people
elsewhere on the map: the people step of every workflow in the core band, described on
[Workflows](workflows.html#the-three-roles-agent-checks-and-people); the merge decision in the
lifecycle band, on [Pull-request verification](pull-request-verification.html) and
[Develop, Build and QA](develop-build-qa.html); and the reliance on judgment at every decision point
noted on the [pitfalls of running connected workflows](software-factory.html#pitfalls). Measuring
delivery, and the hand-off to metric-level detail, belong to the assurance band's
[Measurement](measurement.html#metric-level-detail) page. Adoption is covered by the
[adoption path](index.html#adoption).

## Pitfalls

- **Expecting a briefing to remove automation bias.** Parasuraman and Manzey's review reports that
  training and instructions do not prevent it[^parasuraman-manzey-2010]. The sign is a missed issue
  in reviewed output whose only follow-up is a reminder to check more carefully.
- **Judging skill by what is easiest to see.** In Casner's study, the pilots' hands-on control held up
  better than the thinking that manual flying needs[^casner-2014]. The sign is confidence in people's
  ability to take over that rests on fluent hands-on work alone.
- **Reading rising approval as rising quality.** In the Yu preprint, approval rose while inline
  comments fell[^yu-habituation-2026]. The sign is a rising approval rate on agent-written changes
  read as evidence that the changes improved, with no other signal behind it.

## Related

- [Workflows](workflows.html#the-three-roles-agent-checks-and-people): how agent, checks and people
  divide the work, and the research on over-reliance applied to that split.
- [Pull-request verification](pull-request-verification.html): the merge decision a named reviewer
  takes on an agent's change.
- [Develop, Build and QA](develop-build-qa.html): the phases that end in that decision.
- [Software factory](software-factory.html#pitfalls): its pitfalls give the short account of
  skill loss in a delivery operation that depends on human judgment.
- [Skills with evals](skills-and-evals.html): guidance packaged for agents and how it is evaluated.
- [Testers and QA](qa-role.html) and [Engineers](engineer-role.html): the roles that test and review
  an agent's work.
- [Measurement](measurement.html): public frameworks for delivery measures, using them without gaming,
  and the hand-off to metric-level detail.
- Terminology: [automation complacency](glossary.html#automation-complacency),
  [automation bias](glossary.html#automation-bias) and [skill erosion](glossary.html#skill-erosion).

## Sources

- Automation complacency and automation bias: Parasuraman and Manzey's review in *Human
  Factors*[^parasuraman-manzey-2010]; NIST's profile for generative AI on automation
  bias[^nist-ai-600-1].
- Loss of skill under automation: Bainbridge's "Ironies of Automation"[^bainbridge-ironies] and
  Casner and colleagues' study of airline pilots[^casner-2014].
- Generative AI and critical thinking: Lee and colleagues' survey of knowledge
  workers[^lee-genai-critical-thinking]; AI code assistants and security: Perry and
  colleagues[^perry-2023].
- Code review: Bacchelli and Bird at Microsoft[^bacchelli-bird-2013] and Sadowski and colleagues at
  Google[^sadowski-code-review-2018].
- Review of agent-authored pull requests: Yu and colleagues, an arXiv preprint not
  peer-reviewed[^yu-habituation-2026].
