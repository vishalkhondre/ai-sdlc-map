---
id: engineer-role
type: concept
band: enablement
map_box: "Engineers"
title: Engineers
summary: What the Scrum Guide makes Developers accountable for, what DORA's research and published studies of developers using AI assistants report about their work, with each study's design and population, and which questions that evidence leaves open.
key_terms: [ai-sdlc, definition-of-done]
sources: [scrum-guide-2020, dora-2024-report, dora-2025-announcement, dora-gen-ai-impact, dora-trust-in-ai, liang-ai-assistants-survey-2024, becker-early-2025-ai-2025, perry-2023, morris-humans-agents-loops, bockeler-harness, parasuraman-manzey-2010, bainbridge-ironies]
related: [workflows, software-factory, develop-build-qa, pull-request-verification, definition-of-ready-and-done, harness-engineering, skills-and-evals, measurement, qa-role, architect-role, automation-bias-and-deskilling]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Engineers, on this page, are the people who build the product and check that it works. The 2020
Scrum Guide calls them Developers: the people in the Scrum Team committed to creating any aspect of a
usable Increment each Sprint, whose skills are often broad and vary with the domain of
work[^scrum-guide-2020]. In an AI SDLC (the software development lifecycle with AI agents doing part
of the work), engineers do that work alongside AI coding assistants and agents. No standard or study
read for this page redefines the role for that setting. The page therefore sets out two things: the
accountability the Scrum Guide gives Developers, and what published research reports about developers
working with AI tools, each finding with its study's design and population.

## Why it matters

Research on organisations finds that AI adoption changes delivery outcomes, and not always for the
better. DORA's 2024 research reports that AI adoption negatively impacts software delivery stability
and throughput, and reminds teams that fundamentals such as small batch sizes and robust testing remain
crucial[^dora-2024-report]. The announcement of
DORA's 2025 report says AI adoption now has a positive relationship with software delivery throughput and
product performance and a continuing negative relationship with stability, and that without robust
control systems, such as strong automated testing, mature version control practices and fast feedback
loops, an increase in change volume leads to instability[^dora-2025-announcement].

These are survey findings about teams and organisations, not descriptions of any one person's job. On this
page's reading, they bear on work the Scrum Guide already gives Developers: building the Increment and
holding it to the team's quality bar. Claims about how the role itself changes need evidence of their
own, and the studies below show that evidence to be mixed.

## How it works

### Accountability in the Scrum Guide

The Scrum Guide lists what Developers are always accountable for: creating a plan for the Sprint, the
Sprint Backlog; instilling quality by adhering to a Definition of Done; adapting their plan each day
toward the Sprint Goal; and holding each other accountable as professionals[^scrum-guide-2020]. The
Sprint Backlog is a plan by and for the Developers. Scrum Teams are cross-functional, with all the
skills needed to create value each Sprint, and self-managing: they decide internally who does what,
when and how[^scrum-guide-2020].

The Definition of Done is the Increment's commitment. A Product Backlog item that does not meet it
cannot be released or even presented at the Sprint Review[^scrum-guide-2020]. How this site applies the
Definition of Done at story, increment and release is set out on
[the page on readiness and completion](definition-of-ready-and-done.html). The Guide does not mention AI tools.
Its accountabilities are stated for the Developers, whatever tools produce a change.

### DORA's research on AI-assisted development

DORA's report *Impact of Generative AI in Software Development* draws on the 2024 DORA survey, ten
in-depth interviews with development professionals held in September 2024, and a logs-based study of
Google developers' trust in AI code completion; the survey's sample size is not printed in that
document[^dora-gen-ai-impact]. The report finds a beneficial impact on flow, productivity and job
satisfaction. It also finds that more AI adoption may reduce the time developers report spending on
valuable work, while time on toilsome work appears unaffected; the authors call this surprising and say
many hypotheses could fit the data[^dora-gen-ai-impact].

On trust, the report says developers who trust generative AI use it more and report more productivity
benefit, and that developers do not need to trust it absolutely: it is a tool that requires
verification, critical evaluation and refinement. It raises, as possibilities rather than findings,
that speed may be gained through over-reliance on AI or that the threshold for quality code may be
shifting[^dora-gen-ai-impact]. A companion DORA article says developers' perceptions that their
organisation's code review and automated testing are rigorous appear to foster trust, and recommends
that organisations set a policy on acceptable use, give developers opportunities for exposure, and
encourage use without forcing it[^dora-trust-in-ai].

### Studies of developers using AI assistants

Two studies, each with a different design, describe how developers work with assistants.

- **Survey (peer-reviewed).** Liang, Yang and Myers (ICSE 2024) surveyed 410 developers. Most were
  motivated to use assistants to reduce keystrokes, finish tasks quickly and recall syntax, and less to
  brainstorm solutions. Reasons for not using them included output that does not meet certain
  functional or non-functional requirements and difficulty controlling the
  tool[^liang-ai-assistants-survey-2024].
- **Randomised controlled trial (preprint, not peer-reviewed).** Becker, Rush, Barnes and Rein (arXiv,
  2025) had 16 experienced open-source developers complete 246 tasks in mature projects they had worked
  on for five years on average, with each task randomly assigned to allow or disallow early-2025 AI
  tools. Allowing the tools increased completion time by 19%. Beforehand the developers forecast a 24%
  reduction, and afterwards they estimated a 20% reduction. The authors say experimental artifacts
  cannot be entirely ruled out[^becker-early-2025-ai-2025].

A user study of security tasks found a gap between participants' confidence in their code and its
security[^perry-2023]; it is described under
[how work splits between agent, checks and people](workflows.html#the-three-roles-agent-checks-and-people).

### What the evidence leaves open

The studies differ in design (survey, trial), setting and population, and on speed they
point different ways: DORA's survey respondents report productivity benefit[^dora-gen-ai-impact],
while the one trial measured slower completion against the developers' own sense of being
faster[^becker-early-2025-ai-2025]. None of them establishes an effect that holds for all developers.
The survey concerns the code assistants available when it was run; the
trial, which tested early-2025 tools, is the most recent and is a preprint. Whether these findings
carry over to agents that take on whole tasks is open.

Several questions about the role have no study behind them in the sources read for this page. No
peer-reviewed study was found on engineers turning repeated review findings into automated checks.
None was found that measures how the Scrum accountabilities shift when agents write a large share of a
change. Kief Morris argues that people should work on the loop, changing the system that produces the
work rather than inspecting every artefact it produces[^morris-humans-agents-loops]; that is a
practitioner's argument, not a finding. How this site expects people to keep the decisions while
agents draft is set out under
[the people's part in shared delivery](software-factory.html#people-keep-the-decisions), and how
recurring corrections become checks under
[shaping the agent's environment](harness-engineering.html#the-steering-loop-and-the-feedback-path)[^bockeler-harness].

This page draws two readings from the sources, and presents both as recommended practice rather than
findings. The Definition of Done stays the bar for any change, however it was produced, because the
Scrum Guide states the bar without exception[^scrum-guide-2020] and DORA describes AI as a tool that
requires verification[^dora-gen-ai-impact]. Developers' own estimates of time saved are read with
caution, because in the one trial they pointed the opposite way to measured
time[^becker-early-2025-ai-2025].

## Where it sits on the map

The box "Engineers" sits in the enablement band, which holds the tools, people and the operating
model that agent-assisted delivery relies on, in its
"People & roles" column. The work it describes is done in the lifecycle band, chiefly in the
[Develop, Build and QA](develop-build-qa.html) phase, and is judged in
[Pull-request verification](pull-request-verification.html). The core band describes how a unit of
delivery divides work among an agent, automated checks and named people
([the units of delivery](workflows.html)), and how instructions and their tests are packaged for
agents ([packaged agent instructions](skills-and-evals.html)). How delivery and developer experience
are measured is covered in the assurance band, on [measuring delivery](measurement.html).

## Pitfalls

- **Felt speed taken as measured speed.** In the one randomised trial, developers believed they were
  faster with AI tools while measured completion time rose[^becker-early-2025-ai-2025]. Sign: a claim
  of time saved that rests only on developers' own estimates.
- **Output trusted without checking.** DORA describes AI as a tool that requires verification, critical
  evaluation and refinement[^dora-gen-ai-impact]. Sign: generated code in an unfamiliar area
  accepted at the pace used for familiar code.
- **Confidence read as evidence of security.** The security study above found confidence and
  correctness apart[^perry-2023]. Sign: a security review skipped because the author of the change is
  sure of it.

## Related

- [Workflows](workflows.html): how one delivery decision divides work between an agent,
  automated checks and named people.
- [Software factory](software-factory.html#people-keep-the-decisions): decisions that
  stay with people as delivery scales.
- [Develop, Build and QA](develop-build-qa.html) and
  [Pull-request verification](pull-request-verification.html): the phase and the check where
  engineers' work is done and judged.
- [Definition of Ready and Definition of Done](definition-of-ready-and-done.html): the quality bar
  at story, increment and release.
- [Harness engineering](harness-engineering.html): how recurring corrections become
  checks.
- [Skills with evals](skills-and-evals.html): instructions for agents and their tests.
- [Measurement](measurement.html): delivery and developer-experience frameworks.
- [Testers and QA](qa-role.html) and [Architects](architect-role.html): the roles beside engineers in
  testing and in architecture decisions.
- [Automation bias and deskilling](automation-bias-and-deskilling.html): what research reports
  about reviewing automated output[^parasuraman-manzey-2010] and losing skill under automation[^bainbridge-ironies].
- Terminology: [Definition of Done](glossary.html#definition-of-done).

## Sources

- The Developers accountability, the Sprint Backlog and the Definition of Done: Ken Schwaber and Jeff
  Sutherland, The 2020 Scrum Guide[^scrum-guide-2020].
- Delivery outcomes of AI adoption: DORA's 2024 research and the announcement of its 2025
  report[^dora-2024-report][^dora-2025-announcement].
- Developers' experience and trust: DORA's *Impact of Generative AI in Software Development* and its
  article on fostering developers' trust[^dora-gen-ai-impact][^dora-trust-in-ai].
- Studies of developers using AI assistants: Liang, Yang and Myers' survey (ICSE
  2024)[^liang-ai-assistants-survey-2024]; Becker, Rush, Barnes and Rein's randomised controlled trial
  (arXiv preprint, 2025)[^becker-early-2025-ai-2025]; and Perry, Srivastava, Kumar and Boneh's
  user study on security[^perry-2023].
- Automation bias and loss of skill under automation, credited in Related: Parasuraman and
  Manzey[^parasuraman-manzey-2010]; Bainbridge[^bainbridge-ironies].
- Working on the loop, as a practitioner's argument: Kief Morris on
  martinfowler.com[^morris-humans-agents-loops].
- This site's recommended practice, which no public source states: the Definition of Done as the bar
  for any change however it was produced, and caution in reading developers' own estimates of time
  saved.
