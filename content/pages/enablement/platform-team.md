---
id: platform-team
type: concept
band: enablement
map_box: "Platform team"
title: Platform team
summary: The Team Topologies team type that offers an internal platform as a product to the teams that deliver software, so that they carry less cognitive load, how it works with those teams, and what DORA's research reports about platforms, with its caveats.
key_terms: [ai-sdlc, platform-team, interaction-mode, engineering-kit]
sources: [team-topologies-key-concepts, team-topologies-platform-engineering, fowler-team-topologies, cncf-platforms, dora-platform-engineering, team-topologies-tvp, tw-incremental-developer-platform, bockeler-harness]
related: [engineering-kit, software-factory, adapters, harness-engineering, workflows, coding-agents-and-models, ci-runner-and-change-host, platforms-and-shared-libraries]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

A platform team is one of the team types that Matthew Skelton and Manuel Pais define in *Team
Topologies*. Their framework names stream-aligned, enabling, complicated-subsystem and platform teams,
and describes the platform team as "a grouping of other team types that provide a compelling internal
product to accelerate delivery by Stream-aligned teams"[^team-topologies-key-concepts]. Put plainly, it
is a team whose customers are other teams in the same organisation: it builds services that the teams
delivering software use, so that those teams do not have to build and run the same things themselves.
The authors summarise the purpose in one line: "Platform teams create services that accelerate
stream-aligned teams, removing complexity."[^team-topologies-key-concepts] In an AI SDLC (the software
development lifecycle with AI agents doing part of the work), the team type is used as its authors
define it; this page adds what public research reports about platforms and how the team connects to
the rest of this site's map.

## Why it matters

*Team Topologies* treats the cognitive load a team carries as a limit on how well it delivers. Its
authors put the problem this way: "Just as overloaded CPUs slow down computers, overloaded teams make
poor decisions and move slowly."[^team-topologies-key-concepts] Martin Fowler's summary of the framework
calls it "a crucial insight of Team Topologies" that "the primary benefit of a platform is to reduce
the cognitive load on stream-aligned teams"[^fowler-team-topologies]. The authors' own page on platform
strategy says the same of every internal platform: its primary goal is "to reduce the cognitive load on
its customers"[^team-topologies-platform-engineering]. The platforms white paper of the Cloud Native
Computing Foundation (CNCF) names reducing the cognitive load on product teams as an essential
goal[^cncf-platforms]. Where no team owns the shared tooling, each delivery team carries it
beside its own product, and that is the load the team type exists to take away.

Platform quality also bears on AI tools in delivery. DORA's capability page on platform
engineering reports that where platform quality is high, the effect of AI
adoption on organisational performance becomes strong and positive, and where platform quality is low,
the effect is negligible[^dora-platform-engineering]. The finding concerns the quality of the platform,
not the existence of a team with that name, and this page draws no figure from it.

## How it works

### Team types and interaction modes

*Team Topologies* describes how teams work together, as well as what kinds of team there are. The
authors name the interaction modes collaboration, "working together for a defined period of time to
discover new things"; X-as-a-Service, where "one team provides and one team consumes something 'as a
Service'"; and facilitating, where "one team helps and mentors another team"[^team-topologies-key-concepts].
They expect the pattern to move: "The team relationships WILL change as new goals are set and the teams
discover new things."[^team-topologies-key-concepts]

The authors' key-concepts page does not pair a team type with a mode. Fowler's summary does. A
platform, he writes, is "designed to be used in a mostly self-service fashion", and the stream-aligned
teams stay responsible for operating their own product, using the platform without expecting elaborate
collaboration, "with the platform acting as a service to the stream-aligned teams"; this is the
X-as-a-Service mode[^fowler-team-topologies]. Collaboration between a platform team and a
stream-aligned team is a more intensive partnership, which he says "should be seen as a temporary
approach until the platform is mature enough to move to x-as-a service mode"[^fowler-team-topologies].
Facilitating is the mode he describes for enabling teams, which coach other teams, rather than for
platform teams[^fowler-team-topologies].

Read together, the two sources describe a platform team that mostly offers a service the other teams
use on their own, and that works closely with a team for a while when something new has to be
discovered, then returns to offering a service.

### Platform as a product

The CNCF white paper defines a platform for cloud-native computing as "an integrated collection of
capabilities" defined and presented according to the needs of its users, and lists "platform as a
product" among a platform's attributes: a platform "exists to serve the requirements of its users and
it should be designed and evolved based on those requirements"[^cncf-platforms]. It goes on: "Platform
teams must treat their platforms like products and develop them together with users."[^cncf-platforms]
DORA puts the same idea in fewer words: "A platform is an internal product, and the developers are its
customers."[^dora-platform-engineering] Fowler adds that platform teams "need to build their services as
products themselves, with a deep understanding of their customer's needs"[^fowler-team-topologies].

Treating a platform as a product also changes how it is judged. The CNCF paper points to measures of
user satisfaction and productivity, such as active users, retention and satisfaction
surveys[^cncf-platforms]: the evidence that a platform works comes from the teams that use it.

### Starting thin

Team Topologies and the CNCF paper both start from the thinnest viable
platform[^team-topologies-tvp][^cncf-platforms]; the
[software factory](software-factory.html#it-emerges-from-workflows-that-already-run) page describes it
and how this site applies it. DORA recommends starting with a minimum viable platform built around the most
common workflow, gathering feedback and then expanding[^dora-platform-engineering], and the Thoughtworks
Technology Radar warns that teams often aim for too much of a platform vision too fast, recommending
growth in increments instead[^tw-incremental-developer-platform].

### What DORA's research reports

DORA describes platform engineering as "a sociotechnical discipline": it combines how teams interact
with automation, self-service and repeatability, and the platform supplies shared tools and supported
ways of building[^dora-platform-engineering]. DORA's findings come with caveats. Platforms can improve
productivity and organisational performance, yet they "can sometimes lead to a decrease in throughput
and change stability if not carefully managed"[^dora-platform-engineering]. DORA also reports that
platform engineering often follows what it calls a "J-curve": early gains, a dip as complexity grows,
and then recovery at a higher level[^dora-platform-engineering].

Two findings speak to what users of a platform value. DORA's 2024 research links developer
independence, the ability to do tasks without relying on another team to enable them, to higher
productivity for both teams and individuals; and in its 2025 data, the platform capability most
correlated with a positive user experience was "clear feedback on the outcome of my
tasks"[^dora-platform-engineering]. For judging a platform's effect, DORA recommends a balanced scorecard that
combines software delivery performance, developer satisfaction, adoption and task success, rather than
any single number[^dora-platform-engineering].

## Where it sits on the map

The box "Platform team" sits in the enablement band, which holds the tools, people and the
operating model that agent-assisted delivery relies on, in its "People & roles" column. Its counterpart in the core band, the band that does the work, is the
Engineering Kit box. This site reads the [Engineering Kit](engineering-kit.html) as one product a
platform team can offer to the teams it serves in X-as-a-Service mode; that reading is the site's own,
not a claim made by *Team Topologies* or any other source. What the kit holds and how it is versioned is
set out on that page, and how a project adopts a new release of it is the catalog row
[W34](workflow-catalog.html#W34) and [Upgrading a project](engineering-kit.html#upgrading-a-project).
Around the kit sit the [discipline of designing an agent's working environment](harness-engineering.html)[^bockeler-harness],
the [bindings from the kit to each team's tools](adapters.html) and the
[delivery units that draw on the kit](workflows.html).

## Pitfalls

- **A platform built on assumptions.** DORA warns that building without user research gives a
  platform that does not solve real problems or fit existing workflows, and that is poorly
  adopted[^dora-platform-engineering]. Sign: no one on the platform team can name the delivery
  team that asked for a capability it is building.
- **Adoption by mandate.** The CNCF paper notes that platforms relying on top-down mandates for
  adoption are almost certain to meet resistance[^cncf-platforms]. Sign: teams use the platform
  because they must, and keep their own tooling alongside it.
- **A bloated platform.** The authors of *Team Topologies* warn that internal platforms which grow
  bloated slow teams down; a good platform makes stream-aligned teams faster rather than adding
  dependencies[^team-topologies-key-concepts]. Sign: a delivery team waits on the platform team for
  a change it once made itself.
- **Throughput and stability lost.** DORA observes that a platform that is not carefully managed can
  lower throughput and change stability[^dora-platform-engineering]. Sign: delivery measures fall
  after a platform release, and no one compares them with the period before it.
- **Collaboration that never ends.** Fowler describes collaboration between a platform team and a
  stream-aligned team as temporary, until the platform can be offered as a
  service[^fowler-team-topologies]. Sign: a team still needs the platform team in the room for a
  capability that was meant to be self-service.

## Related

- [Engineering Kit](engineering-kit.html): the core-band box this page connects to, with its
  versioning and [upgrade](engineering-kit.html#upgrading-a-project).
- Kit upgrade, catalog row [W34](workflow-catalog.html#W34): adopting a new release of the kit in a
  project.
- [Software factory](software-factory.html): the operating state that shared tooling supports, and
  this site's use of the thinnest viable platform.
- [Harness engineering](harness-engineering.html): the discipline that decides
  what shared tooling for coding agents contains.
- [Adapters](adapters.html): how shared tooling stays independent of
  particular tools.
- [Workflows](workflows.html): the units of work in the core band that draw on shared tooling.
- [Coding agents and model providers](coding-agents-and-models.html) and
  [CI runner and change host](ci-runner-and-change-host.html): the agent, build and change tools in
  the same band of the map.
- [Platforms and shared libraries](platforms-and-shared-libraries.html): software whose users are
  other teams' code, where the declared interface, its version number and orderly deprecation
  carry the weight that user testing carries elsewhere.
- Terminology: [Platform team](glossary.html#platform-team),
  [Interaction mode](glossary.html#interaction-mode) and
  [Engineering Kit](glossary.html#engineering-kit).

## Sources

- The team type, the interaction modes and the cognitive-load argument: Matthew Skelton and Manuel
  Pais on the Team Topologies site[^team-topologies-key-concepts][^team-topologies-platform-engineering]
  and on the thinnest viable platform[^team-topologies-tvp].
- The pairing of platform teams with X-as-a-Service, self-service use and temporary collaboration:
  Martin Fowler's summary of Team Topologies[^fowler-team-topologies].
- Platform as a product, its measures and the risk of mandated adoption: the CNCF Platforms White
  Paper[^cncf-platforms].
- Platform engineering findings, the J-curve, recommendations and caveats: DORA's capability page on
  platform engineering[^dora-platform-engineering].
- Growing a platform in increments: the Thoughtworks Technology
  Radar[^tw-incremental-developer-platform].
- This site's reading, which no public source states: the Engineering Kit as one product a platform
  team can offer in X-as-a-Service mode.
