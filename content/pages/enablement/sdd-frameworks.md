---
id: sdd-frameworks
type: concept
band: enablement
map_box: "Spec-driven development (SDD) frameworks"
title: Spec-driven development frameworks
summary: What a spec-driven development framework supplies to a team working with coding agents, how it differs from the practice it packages, where its documents meet this site's templates and identifiers, and what practitioners reported about the category's limits in 2025.
key_terms: [ai-sdlc, spec-driven-development, spec-commitment, harness, delivery-template, specification-readiness, rule-registry, traceability-spine]
sources: [spec-kit, bockeler-sdd, tw-radar-sdd, liu-sdd-2025, bockeler-harness, istqb-acceptance-criteria, scrum-guide-2020]
related: [specification, spec-readiness, delivery-templates, rule-registry, definition-of-ready-and-done, traceability-spine, harness-engineering, skills-and-evals, product-owner-and-manager, coding-agents-and-models]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

A spec-driven development (SDD) framework is a packaged set of tooling that puts spec-driven
development into practice for AI coding agents. Spec-driven development itself, a term this site
credits to one open-source toolkit[^spec-kit], is a way of working: Birgitta Böckeler describes it as
writing a "spec" before writing code with AI, "documentation first"[^bockeler-sdd]. The Thoughtworks
Technology Radar calls it "an emerging approach to AI-assisted coding workflows" whose definitions
are still evolving, and says such workflows generally start from a structured functional
specification that is broken into smaller pieces, solutions and tasks[^tw-radar-sdd]. A framework is
what a team installs to work that way: an ordered set of steps, document templates, and the
instructions that tell an agent what to produce at each step. In an AI SDLC (the software development
lifecycle with AI agents doing part of the work), this page treats the framework as one tool among
the agent's runtime tools. It describes the category and stays neutral on which framework a team
chooses; the distinction between the practice and the tooling is this site's framing, not a
published classification.

## Why it matters

The practice can be followed by hand, but a framework makes many of its choices in advance, and
those choices are not settled across the field. Böckeler notes that a spec, as these tools use the
word, is a structured, behaviour-oriented artefact, or a set of related artefacts, written in natural
language to guide coding agents, and that the term is still loosely defined[^bockeler-sdd]. The Radar
describes the workflows as elaborate and opinionated[^tw-radar-sdd]. A team that adopts a framework
therefore adopts that framework's reading of what a specification is, how many documents it takes,
and in which order they are written.

A framework also decides where people read before code exists. Liu Shangqi, writing for
Thoughtworks, describes the practice as separating design from implementation: an agent first writes
design and implementation plans as Markdown files, people review them over several rounds, and only
then is code generated[^liu-sdd-2025]. Those review points are where human judgment enters, so the
framework's step order shapes how much of it the team spends and on what.

A framework also leaves some questions open. Böckeler found that the approaches she examined were all
spec-first, that few aimed to keep the specification as the basis for later change or to make it the
main artefact, and that how the specification is maintained over time was often left
vague[^bockeler-sdd]. A team cannot assume that installing a framework settles whether its
specifications outlive the changes they describe.

## How it works

### What a framework supplies

Public descriptions of the category name the following parts. Not every framework has all of them.

1. **An ordered sequence of phases.** Böckeler describes sequences such as requirements, design and
   tasks, or a longer one that starts by recording project principles before specifying, planning
   and splitting into tasks[^bockeler-sdd]. The Radar describes a similar three-step process of
   requirements, design and task creation[^tw-radar-sdd].
2. **Document templates and prompts.** The framework places templates and prompts in the team's
   workspace; one tool Böckeler examined does this with a script and a set of
   templates[^bockeler-sdd].
3. **Persistent project context.** Separate from the specification for one task, the framework keeps
   material the agent reads on every task, which Böckeler calls a "memory bank": rules files and
   descriptions of the product and the codebase. Different tools give it different
   names[^bockeler-sdd]. The Radar notes that one tool keeps a set of principles that must always be
   followed[^tw-radar-sdd].
4. **Checklists.** Lists that track which clarifications are still open and when a step counts as
   complete, which the AI interprets rather than a program evaluating them[^bockeler-sdd].
5. **A command-line setup.** A command that generates the workspace structure and the configuration
   that coding assistants read[^bockeler-sdd].
6. **Orchestration and configurable prompts.** Some frameworks add these, according to the
   Radar[^tw-radar-sdd].

What the specification itself should hold is a separate question, and frameworks answer it
differently. Liu's own view is that a specification defines external behaviour, including mappings
from input to output, preconditions and postconditions, invariants, and interface and integration
contracts, written in the language of the domain and illustrated with scenarios in the
Given/When/Then form[^liu-sdd-2025]. That is one practitioner's position, not a common standard.

A framework may also aim for a particular depth of commitment to its documents. Böckeler names three:
spec-first, where the specification guides one task; spec-anchored, where it is kept and used as the
feature evolves; and spec-as-source, where it is the main artefact and people do not edit the code
directly[^bockeler-sdd]. Which depth a framework supports decides whether the documents it produces
are working notes or lasting records.

### Where a framework's output meets this site's pages

The framework's prompts, context files and templates sit inside the harness, which Böckeler defines
as everything in a coding agent except the model[^bockeler-harness]. No public source read for this page
describes how a framework's documents connect to a chain of identifiers. The
meeting points below come from this site's own pages, and the handling of each is this site's
recommended practice.

- **Delivery templates.** A framework ships its own document outlines. The site's
  [delivery templates](delivery-templates.html) fix which parts of a specification or plan are
  required so that a tool can confirm them. A framework template is either brought into line with the
  team's template, so that both name the same required parts, or replaced by it; two competing
  outlines for one document type are not kept side by side.
- **Traceability spine.** The [traceability spine](traceability-spine.html) links a requirement to
  its acceptance criteria[^istqb-acceptance-criteria], tasks and tests by identifier. A framework whose documents give criteria
  and tasks no stable identifiers breaks the chain at its first links, whatever the quality of the
  text.

### Checks before a framework stands in for a team's own process

Each check below traces to a practitioner's report or to a page of this site. Where it rests on a
page of this site only, it is recommended practice.

1. **Does the workflow fit the size of the change?** Böckeler found one tool's fixed workflow heavy
   for a small bug fix and argues for a few core workflows rather than one[^bockeler-sdd]. The Radar
   notes that behaviour varies with the size and type of the task[^tw-radar-sdd].
2. **Can reviewers absorb what it generates?** Böckeler found the generated Markdown verbose and
   tedious to review[^bockeler-sdd], and the Radar notes that some tools produce lengthy specification
   files that are hard to review[^tw-radar-sdd].
3. **Is it clear where functional detail ends and technical detail begins?** Böckeler found this
   unclear, and the tools' tutorials inconsistent about it[^bockeler-sdd].
4. **Who is each document written for?** Both Böckeler and the Radar found the intended reader of the
   generated documents unclear[^bockeler-sdd][^tw-radar-sdd].
5. **Do the documents carry the identifiers the team's chain needs?** No public source read for this
   page addresses identifiers in framework output. The check comes from the
   [traceability spine](traceability-spine.html) and the specification part of
   [delivery templates](delivery-templates.html#specification), and is recommended practice.
6. **Does a deterministic pipeline still check the result?** Liu says that drift from the
   specification and hallucination are hard to avoid, so deterministic continuous integration and
   delivery remain necessary[^liu-sdd-2025].

## Where it sits on the map

The box "Spec-driven development (SDD) frameworks" sits in the enablement band, which holds the
tools, people and the operating model that agent-assisted delivery relies on, in its "Agent runtime & tools" column, beside the boxes for coding agents
and model providers, for tool access and isolation, and for the CI runner and change host. Its output
is used in the lifecycle band's [Specification](specification.html) phase and judged at the
[specification readiness](spec-readiness.html) decision, against the readiness criteria described
under [Definition of Ready](definition-of-ready-and-done.html#definition-of-ready). The
[delivery templates](delivery-templates.html) page in the assurance band places toolkits that
generate delivery documents in this band. In the core band, a framework's prompts and context files
are part of what [harness engineering](harness-engineering.html) designs, and its agent instructions
are of the same kind as the [skills with evals](skills-and-evals.html) the kit packages and tests.

## Pitfalls

The limits below were reported by practitioners who tried specific tools in 2025. They describe what
those trials found, not fixed properties of every framework.

- **A false sense of control.** Böckeler saw agents not follow all their instructions: in her trials
  they duplicated classes that already existed and applied a rule more widely than
  intended[^bockeler-sdd]. Sign: a reviewer accepts a change because
  its specification was thorough, without checking the code against it.
- **Heavy specification ahead of small steps.** Böckeler is sceptical that a large up-front
  specification fits with working in small, iterative steps; this is her view rather than a measured
  finding[^bockeler-sdd]. Sign: a one-line fix waits on a full set of generated documents.
- **Generation that is not repeatable.** Böckeler draws a parallel with model-driven development and
  warns that spec-as-source may combine inflexibility with non-determinism[^bockeler-sdd]. Liu notes
  that generating code from a specification is not deterministic, which complicates upgrades and
  maintenance[^liu-sdd-2025]. Sign: regenerating from an unchanged specification yields different
  code, and nobody can say which version was reviewed.
- **Hand-written rules that keep growing.** The Radar suggests the field may be relearning that
  handcrafting detailed rules for AI "ultimately doesn't scale"[^tw-radar-sdd]. Sign: the framework's
  context files grow with every incident and no one removes an entry.
- **Formality that slows feedback.** Liu notes that over-formalised specifications can slow feedback
  and that there is not yet a systematic way to evaluate a specification[^liu-sdd-2025]. Sign: days
  pass between writing a specification and seeing any running behaviour.
- **No decision on the lasting artefact.** Liu treats whether the specification or the code is the
  lasting artefact as unresolved[^liu-sdd-2025], the same question Böckeler's spec-anchored and
  spec-as-source raise[^bockeler-sdd]. Sign: a specification and its code disagree, and no rule says
  which one is corrected.

## Related

- [Specification](specification.html): the phase where a framework's documents are written and
  used.
- [Specification readiness](spec-readiness.html): the decision on whether planning can start from a
  specification.
- [Definition of Ready and Definition of Done](definition-of-ready-and-done.html#definition-of-ready): the readiness
  criteria a team applies, beside the Definition of Done from the Scrum Guide[^scrum-guide-2020].
- [Delivery templates](delivery-templates.html): the fixed outlines for specifications, plans and
  other delivery documents.
- [Rule registry](rule-registry.html): the single list of the rules a team relies on, each with a
  stable identifier, how it is enforced and an owner.
- [Traceability spine](traceability-spine.html): the chain of identifiers from requirement to
  incident.
- [Harness engineering](harness-engineering.html): the environment around the agent that a framework
  becomes part of.
- [Skills with evals](skills-and-evals.html): packaged agent instructions and their tests.
- [Product owner and product manager](product-owner-and-manager.html): the product roles whose answers
  enter a specification.
- [Coding agents and model providers](coding-agents-and-models.html): the agents these frameworks are
  used with.
- Terminology: [Spec-driven development](glossary.html#spec-driven-development) and
  [Spec-first, spec-anchored, spec-as-source](glossary.html#spec-commitment).

## Sources

- The term spec-driven development: the open-source toolkit this site credits with
  it[^spec-kit].
- The definition of the practice, what frameworks supply, degrees of commitment and the limits found
  in trials: Birgitta Böckeler on martinfowler.com, 2025[^bockeler-sdd].
- The practice as an emerging technique and its reported limits: the Thoughtworks Technology Radar,
  November 2025[^tw-radar-sdd].
- Separating design from implementation, what a specification holds, and limits including
  non-deterministic generation: Liu Shangqi for Thoughtworks, December 2025[^liu-sdd-2025].
- The harness as everything in an agent except the model: Birgitta Böckeler on harness
  engineering[^bockeler-harness].
- This site's recommended practice, which no public source states: the distinction between the
  practice and the framework; how a framework's templates and documents meet the delivery templates
  and the traceability spine;
  and the identifier check before adoption.
