---
id: coding-agents-and-models
type: concept
band: enablement
map_box: "Coding agents and agentic IDEs; model providers"
title: Coding agents and model providers
summary: What a coding agent does and where it runs, what a model provider supplies through hosted or self-hosted models, what published agent benchmarks test and what they cannot show, and the questions public guidance raises before a team adopts either.
key_terms: [ai-sdlc, coding-agent, harness, harness-engineering, ai-use-policy]
sources: [fowler-agentic-engineering, swe-agent, tw-radar-se-agents, bockeler-harness, bockeler-autonomous-agents, ntia-open-model-weights, dora-2025-report, dora-ai-capabilities-intro, nist-ai-600-1, nist-ai-rmf, gumbley-ryan-supply-chain, tw-radar-self-hosted-llms, jimenez-swe-bench, yao-tau-bench, jain-harness-cost, morris-humans-agents-loops, spec-kit, team-topologies-key-concepts]
related: [harness-engineering, adapters, tool-access-and-isolation, agent-permissions, ai-use-policy, skills-and-evals, sdd-frameworks, workflows, develop-build-qa, measurement, platform-team, ci-runner-and-change-host]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

A coding agent is a tool that uses a language model to change a codebase itself rather than only
suggest text to a person typing. Martin Fowler describes this way of working as one in which the model
"manipulates the source tree directly, creating and modifying files, running the code, evaluating the
results of tests", while people review what it produces, and he sets it apart from using a model for
code completion inside an editor[^fowler-agentic-engineering]. A peer-reviewed study gives the same
capabilities in research terms: an agent that can "create and edit code files, navigate entire
repositories, and execute tests and other programs" through an interface built for it[^swe-agent]. A
model provider is whoever supplies the language model the agent calls. NTIA, part of the U.S.
Department of Commerce, separates models whose weights, the numerical parameters that determine a
model's output, stay with their developer and are reached through web interfaces or APIs, from models
whose weights are widely available and can be run on the user's own computers[^ntia-open-model-weights].
In Birgitta Böckeler's formulation, Agent = Model + Harness: the harness is everything in an agent
except the model itself[^bockeler-harness]. "Coding agent" is common usage with no single originator,
and the Thoughtworks Technology Radar notes that the industry "still lacks a shared definition of the
term 'agent'"[^tw-radar-se-agents]. In an AI SDLC (the software development lifecycle with AI agents
doing part of the work), this page uses both terms in the senses above.

## Why it matters

Research on AI-assisted delivery places the deciding factor outside the tool. DORA describes AI's
primary role as "an amplifier, magnifying an organization's existing strengths and
weaknesses"[^dora-2025-report], and says the greatest returns on AI investment come from the
underlying organisational system rather than from the tools themselves[^dora-2025-report]. DORA's
introduction to its AI capabilities model makes the same point from the other side: even the best
tools and teams cannot succeed without the right organisational conditions, and successful
AI-assisted development is not just a purchasing decision[^dora-ai-capabilities-intro].

Adopting an agent or a provider also brings an outside party into the delivery chain. NIST's generative
AI profile says that the value chains of generative AI systems involve many third-party components,
including pre-trained models, and it lists Value Chain and Component Integration among the risks of
generative AI: the integration of upstream third-party components without transparency or
traceability[^nist-ai-600-1]. On this site's reading, the choice of tool and provider is therefore
both a question about capability and a question about which third parties the team depends on, which
the sections below take in turn.

## How it works

### Coding agents

**What it does.** Böckeler's published walk-through of one run by an autonomous agent shows the work
in order. The agent read the project's instruction file for agents and its README and searched the
code for text it needed. It stated short summaries of each step before acting, edited code and tests,
and reviewed its own diff. It ran a formatter and the tests, then committed the change and wrote a
pull-request description[^bockeler-autonomous-agents]. The same walk-through shows the limits of that
run. The tests failed to run because the agent's environment lacked dependencies and had no network
access, and Böckeler later found two failing regression tests in the pull
request[^bockeler-autonomous-agents]. It is one run, shown here to illustrate the sequence, not a
finding about agents in general. The SWE-agent study treats language-model agents as "a new category
of end users with their own needs and abilities" and asks how the design of the interface they work
through affects their results[^swe-agent].

**Where it runs.** The sources describe three settings.

- *In the editor.* Böckeler calls these supervised coding agents: "interactive chat agents that are
  driven and steered by a developer", which create code locally in the IDE[^bockeler-autonomous-agents].
  The Technology Radar's 2025 entry on software engineering agents focuses on "supervised agentic modes
  within the IDE"[^tw-radar-se-agents]. No source read for this page uses "agentic IDE" as a defined
  term; the map's label means this setting.
- *In a terminal.* Fowler notes that, at the time he wrote, agentic tools work in a terminal
  environment[^fowler-agentic-engineering].
- *As a hosted service.* Böckeler describes autonomous background agents as headless agents sent off
  to work through a whole task in an environment spun up for that agent alone, usually ending in a pull
  request; some of them can also run locally[^bockeler-autonomous-agents]. The Radar's 2024 entry
  described agents that start from an item in an issue tracker and open pull requests for a person to
  review[^tw-radar-se-agents].

**What the setting changes.** An agent on a developer's machine works where, in Jim Gumbley and Lilly
Ryan's words, developers "operate with elevated privileges and a lot of
freedom"[^gumbley-ryan-supply-chain]. A hosted agent reaches only what its dedicated environment holds,
which in Böckeler's run excluded the dependencies and the network the tests
needed[^bockeler-autonomous-agents]. Pairing the setting with what the agent can reach is this site's
reading; no source read states it as a rule. What limits an agent wherever it runs is on
[Tool access and isolation](tool-access-and-isolation.html), and how its access is granted and reviewed
is on [Agent permissions](agent-permissions.html).

### Model providers

**Hosted models.** When a developer keeps the weights, users reach the model through a web interface or
an API and cannot access the weights directly[^ntia-open-model-weights]. The model runs on the
provider's side, so what the agent sends reaches the provider. Which data may be sent to which
provider, and on what terms, is decided in the
[AI use policy](ai-use-policy.html#data-sent-to-models)[^nist-ai-600-1].

**Self-hosted models.** When weights are widely available, users run the model on their own computing
resources, on a local machine or capacity rented from a cloud service. NTIA notes that this lets them
use the model without sharing data with its developer and fine-tune it on new data. It also notes that
open weights limit the capacity to monitor how a model is used, and that a developer cannot rescind
access once weights are released[^ntia-open-model-weights]. The Technology Radar's 2023 entry on
self-hosted LLMs said organisations choose them often for security or privacy reasons and gain better
control over fine-tuning, that such models generally need significant GPU infrastructure, and that an
organisation should assess its capability, and the cost, of running them[^tw-radar-self-hosted-llms].

**What a team records.** Among NIST's suggested actions for governing a generative AI system is an
inventory that includes the underlying foundation models, their versions and their access modes
(GV-1.6-003)[^nist-ai-600-1]. On this site's reading, those three facts identify which provider an agent
depends on, which model it used, and whether that model runs on the provider's side or the team's.

### How an agent reaches its model

Böckeler's formula makes the model one part of the agent and everything around it the
harness[^bockeler-harness]. The agent reaches that part through one of the two access routes NTIA
describes: an interface or API for a hosted model, or the team's own computing resources for a
self-hosted one[^ntia-open-model-weights]. No source read for this page describes that connection as a
separate layer. How this site keeps its checks independent of the place an agent works, through a thin
binding for each tool, is set out on [Adapters](adapters.html); this page does not restate it.

### What agent benchmarks measure

Published benchmarks describe a test setting, and the setting limits what a result means.

- **SWE-bench.** A model receives the text of an issue and a complete codebase, and must edit the
  codebase to resolve the issue. Its patch is judged by the unit and system tests tied to that task,
  including at least one test that fails before the fix and passes after it. The tasks come from real
  issues and pull requests in popular Python repositories[^jimenez-swe-bench]. The authors name two
  limits: every task is in Python, and relying on tests alone is not enough to guarantee reliable
  generated code, which can be less comprehensive, efficient or readable than a person's
  fix[^jimenez-swe-bench].
- **tau-bench.** An agent with domain-specific API tools and policy guidelines holds conversations with
  a user simulated by a language model. The benchmark compares the database state at the end with an
  annotated goal state, and adds a measure, pass^k, of how reliably the agent succeeds over repeated
  trials of the same task. Its authors report that leading agents are quite inconsistent across
  trials[^yao-tau-bench].

The SWE-agent study asks how interface design affects an agent's performance[^swe-agent]. On this
site's reading, a benchmark result therefore describes a model working through a particular interface,
not the model alone. NIST's generative AI profile gives the general caution: avoid extrapolating a
system's performance or capabilities from narrow, nonsystematic or anecdotal assessments
(MS-2.5-001); evaluate claims of model capability with empirically validated methods (MS-2.3-002); and
document limits on how far results generalise beyond the conditions in which they were
obtained[^nist-ai-600-1]. How a team tests its own agent instructions is on
[Skills with evals](skills-and-evals.html).

### Questions to ask before adopting an agent or a provider

Each question below comes from the source it cites. The AI Risk Management Framework's GOVERN 6 and 6.1
frame the provider questions as policies and procedures for risks from third-party software, data and
entities[^nist-ai-rmf].

1. Has the organisation said which tools are permitted and what it expects of their use? DORA's model
   names a clear and communicated AI stance as a capability[^dora-ai-capabilities-intro].
2. Is the provider on the organisation's inventory of third parties with access to its content, and
   has due diligence covered intellectual property, privacy and security? These are NIST suggestions,
   and how a policy applies them is on the
   [AI use policy](ai-use-policy.html#data-sent-to-models) page[^nist-ai-600-1].
3. Do the contract and service-level agreement state content ownership and usage rights, quality,
   security and provenance expectations (GV-6.1-004), and incident notification and availability
   (GV-6.2-007)[^nist-ai-600-1]?
4. Which model, which version and which access mode will the agent use, and are they recorded
   (GV-1.6-003)[^nist-ai-600-1]?
5. What evidence supports the capability claims, for tasks like the team's own (MS-2.3-002,
   MS-2.5-001)[^nist-ai-600-1]? The benchmarks above show what a published result covers and what it
   leaves out[^jimenez-swe-bench][^yao-tau-bench].
6. Where will the agent run, and what can it reach there[^bockeler-autonomous-agents][^gumbley-ryan-supply-chain]?
7. Where would the team depend too heavily on one third party, and what is the fallback
   (GV-6.2-001)[^nist-ai-600-1]?
8. How is the third-party system monitored in use (GV-6.2-004), and is there an incident response plan
   that covers it (GV-6.2-003)[^nist-ai-600-1]?
9. For a self-hosted model, does the organisation have the capability to run
   it[^tw-radar-self-hosted-llms]?

The questions are prompts drawn from public guidance, not a checklist that any of those sources
publishes as a whole.

### Why the rules stay in the harness

Böckeler writes that the human's job "is to steer the agent by iterating on the harness", and that
coding agents give their users many features with which to build an outer harness[^bockeler-harness]:
the tool supplies the features, and the team supplies what goes into them. Kief Morris argues that
people work on the loop, changing the system that produces the work rather than inspecting every
artefact[^morris-humans-agents-loops]. A practitioner experiment by Naresh Jain, in which coding agents
built the same service with and without a behavioural harness, concludes that model capability changes
when and how often checks run, "not whether an independent verification gate is needed", and that "the
checks can enforce only the expectations humans encode"[^jain-harness-cost]. The author states its
limits: one greenfield service and ten paired runs per model[^jain-harness-cost].

From these statements this site draws a recommended practice, not a finding: keep the team's rules in
the harness, under the team's control, so that changing the agent or the provider does not change them.
How the harness is designed and improved is on
[Harness engineering](harness-engineering.html).

## Where it sits on the map

The box "Coding agents and agentic IDEs; model providers" sits in the enablement band, which holds the
tools, people and the operating model that agent-assisted delivery relies on, in its "Agent runtime & tools" column. The column's other boxes cover
[tool access and isolation](tool-access-and-isolation.html),
[spec-driven frameworks](sdd-frameworks.html), and the continuous-integration runner and change host. In the core
band, the page on
[harness engineering](harness-engineering.html#where-it-sits-on-the-map) says the agent runtime supplies
the tools, sandboxes and permissions that the harness configures[^bockeler-harness], and
[Adapters](adapters.html) binds the kit's checks to the place where the coding agent works. The agent
does most of its work in the lifecycle band's [Develop, Build and QA](develop-build-qa.html) phase. In
the assurance band, the [AI use policy](ai-use-policy.html) decides what may be sent to which
provider[^nist-ai-600-1], [Agent permissions](agent-permissions.html) reviews what an agent may do, and
[measuring delivery](measurement.html#metric-level-detail) points to where cost and other metrics are
covered.

## Pitfalls

- **Choosing by a benchmark result.** NIST cautions against extrapolating from narrow
  assessments[^nist-ai-600-1], and SWE-bench covers one language and one kind of task, judged by tests
  that do not by themselves guarantee good code[^jimenez-swe-bench]. Sign: a tool or model is chosen
  because of its place on a public leaderboard, with no trial on the team's own code.
- **Trusting a single trial.** tau-bench found leading agents inconsistent across repeated trials of the
  same task[^yao-tau-bench]. Sign: a capability is judged from one successful run.
- **Expecting the tool to deliver the result.** DORA locates the returns in the organisational system,
  not the tools themselves[^dora-2025-report][^dora-ai-capabilities-intro]. Sign: the adoption plan is a
  licence purchase with no change to testing, version control or the AI stance.
- **Accepting a lightly supervised agent's changes automatically.** Gumbley and Ryan write that the
  scope for malicious action increases dramatically when changes are auto-accepted, and that rapid
  generation can lead to approval fatigue[^gumbley-ryan-supply-chain]. Sign: an agent's commands and
  edits run without a person or a check in between.
- **Not re-evaluating when the model changes.** NIST suggests re-evaluating models fine-tuned or enhanced
  on top of third-party models (MP-4.1-007) and monitoring third-party generative AI systems in
  deployment (GV-6.2-004)[^nist-ai-600-1]. Sign: the provider releases a new model version and nobody
  can say which version produced last week's changes.
- **One provider and no fallback.** NIST suggests identifying where the organisation depends heavily on a
  third party and planning for it (GV-6.2-001)[^nist-ai-600-1]. Sign: an outage at one provider stops
  every agent-assisted change.
- **Self-hosting without assessing capability.** The Radar's entry asks organisations to assess their
  capability and the cost of running such models first[^tw-radar-self-hosted-llms]. Sign: a model is
  deployed in-house before anyone owns its infrastructure.

## Related

- [Harness engineering](harness-engineering.html): designing and improving what surrounds the model,
  including the rules that stay with the team.
- [Tool access and isolation](tool-access-and-isolation.html): what an agent can reach and what bounds
  it at run time.
- [Adapters](adapters.html): the thin binding between the kit's checks and each tool, including the
  place the agent works.
- [Agent permissions and access review](agent-permissions.html): granting, reviewing and removing an agent's access.
- [AI use policy](ai-use-policy.html): which data may be sent to which provider, and the questions on
  generated code.
- [Skills with evals](skills-and-evals.html): packaged instructions for agents and the tests that check
  them.
- [Spec-driven development frameworks](sdd-frameworks.html): another tool category in the same
  column, for a practice whose name this site credits to an open-source toolkit[^spec-kit].
- [Workflows](workflows.html) and [Develop, Build and QA](develop-build-qa.html): where agents
  do their work.
- [Measurement](measurement.html): delivery frameworks, and where cost metrics are covered.
- [Platform team](platform-team.html): the team type that offers tooling to delivery
  teams as an internal product[^team-topologies-key-concepts].
- [CI runner and change host](ci-runner-and-change-host.html): where an agent's change is built,
  checked and held for review.
- Terminology: [harness](glossary.html#harness) and
  [harness engineering](glossary.html#harness-engineering).

## Sources

- Coding agents defined and set apart from code completion: Martin Fowler on agentic
  engineering[^fowler-agentic-engineering]; Yang et al., the SWE-agent study (NeurIPS
  2024)[^swe-agent]; the Thoughtworks Technology Radar entry on software engineering agents (2024,
  2025)[^tw-radar-se-agents].
- What an agent does in a run, and supervised and autonomous agents: Birgitta Böckeler's walk-through
  of an autonomous coding agent on martinfowler.com[^bockeler-autonomous-agents].
- The harness and steering by the harness: Böckeler on harness engineering[^bockeler-harness]; working
  on the loop: Kief Morris[^morris-humans-agents-loops]; the harness experiment: Naresh Jain, with its
  stated limits[^jain-harness-cost].
- Closed and widely available model weights: NTIA, *Dual-Use Foundation Models with Widely Available
  Model Weights* (2024)[^ntia-open-model-weights]; self-hosted models: the Technology Radar
  (2023)[^tw-radar-self-hosted-llms].
- AI as an amplifier and the organisational system: DORA's 2025 research[^dora-2025-report] and the
  introduction to its AI capabilities model[^dora-ai-capabilities-intro].
- Third-party risk, inventories, contracts, monitoring and evaluation: NIST AI 600-1, the Generative AI
  Profile[^nist-ai-600-1], and the AI Risk Management Framework, GOVERN 6[^nist-ai-rmf].
- Privileges on developer machines and auto-accepted changes: Jim Gumbley and Lilly Ryan on
  martinfowler.com[^gumbley-ryan-supply-chain].
- Benchmarks: Jimenez et al., SWE-bench (ICLR 2024)[^jimenez-swe-bench]; Yao et al., tau-bench (ICLR
  2025)[^yao-tau-bench].
- This site's recommended practice and readings, which no public source states: pairing where an agent
  runs with what it can reach; reading a benchmark result as a model working through one interface;
  the three recorded facts as identifying the dependency; and keeping the team's rules in the harness so
  that a change of agent or provider leaves them unchanged.
