---
id: data-and-ml-models
type: context-variant
band: context
map_box: "Data & ML models"
title: Data and ML models
summary: The product type in which what is delivered is a machine-learning model, or a product whose behaviour depends on one, so that data and model versions become release artefacts beside code, evaluation against agreed data decides release, and monitoring for drift continues after it.
key_terms: [ai-sdlc, ai-use-policy, risk-tier, model-card, concept-drift]
sources: [sato-wider-windheuser-cd4ml, sculley-hidden-debt, breck-ml-test-score, mitchell-model-cards, lu-concept-drift-review, nist-ai-rmf, ibm-ai-lifecycle, istqb-risk-level]
related: [full-feature-flow, web-and-cloud-apps, embedded-and-connected-products, migration-and-rollback, risk-tier, release-readiness, deploy-verification, operate, release, deploy, delivery-templates, evidence-record, ai-use-policy, coding-agents-and-models, skills-and-evals]
review_record: content/reviews/1.9.0-context.md
---

## What it is

A machine-learning (ML) model is a product type when what a team delivers is the model itself, or
a service or feature whose behaviour depends on one: an output learned from data rather than written
as explicit rules. This page covers that product type as it is built and released inside an AI SDLC
(the software development lifecycle with AI agents doing part of the work). It does not describe the
lifecycle for building AI systems in general, from dataset preparation and training to deployment and
monitoring[^ibm-ai-lifecycle], which the glossary entry for [AI SDLC](glossary.html#ai-sdlc) keeps
apart from this site's sense. Nor does it cover the models coding agents run on, which belong to
[Coding agents and model providers](coding-agents-and-models.html) and to an organisation's
[AI use policy](ai-use-policy.html)[^nist-ai-rmf].

A change of this type carries more than code. Danilo Sato, Arif Wider and Christoph Windheuser say ML
applications change along three axes, the code, the model and the data, and define continuous delivery
for machine learning (CD4ML) as "a software engineering approach in which a cross-functional team
produces machine learning applications based on code, data, and models in small and safe increments
that can be reproduced and reliably released at any time, in short adaptation
cycles"[^sato-wider-windheuser-cd4ml]. D. Sculley and colleagues add that only a small fraction of a
real-world ML system is ML code[^sculley-hidden-debt].

## What changes

The phases of the [full feature flow](full-feature-flow.html) stay in place; what they carry and what
they can see changes.

**A revision names data and model too.** Sato and colleagues say ML artefacts, models among them,
"must be versioned and managed accordingly" and that release should be reliable and
reproducible[^sato-wider-windheuser-cd4ml]; Eric Breck and colleagues list "Training is reproducible"
among their tests for ML infrastructure[^breck-ml-test-score]. Recording the code, training data and
model versions together in the release record is this site's recommended practice.

**Review sees less.** Sculley and colleagues say ML debt "may be difficult to detect because it exists
at the system level rather than the code level", and state the principle "Changing Anything Changes
Everything"[^sculley-hidden-debt]. A diff to one input feature does not show how the model's behaviour
moves, and Breck and colleagues note that a model's behaviour is hard to specify in
advance[^breck-ml-test-score]. CD4ML names four kinds of testing: validating data, component
integration, model quality, and model bias and fairness[^sato-wider-windheuser-cd4ml].

**Release carries a model card.** Margaret Mitchell and colleagues propose the
[model card](glossary.html#model-card), a short record, "one to two page", that accompanies a released
model, reports its evaluation results and states its intended use[^mitchell-model-cards]. Keeping it
beside the release notes described on [Delivery templates](delivery-templates.html) and linking it from
the release's [evidence record](evidence-record.html) is this site's recommended practice.

**Evidence continues after release.** Sculley and colleagues say unit and end-to-end tests are "not
sufficient" as evidence in a changing world, and that live monitoring "is
critical"[^sculley-hidden-debt]. NIST's AI Risk Management Framework (AI RMF) says AI systems "may
require more frequent maintenance and triggers for conducting corrective maintenance due to data,
model, or concept drift"[^nist-ai-rmf]. [Concept drift](glossary.html#concept-drift), in Jie Lu and
colleagues' review, is an unforeseeable change over time in the distribution of the data a model sees;
where the relationship between inputs and outcomes changes, accuracy falls[^lu-concept-drift-review].

## Gates that move

Three kinds of gate move against the full feature flow, each from a public source.

**Data validation moves to wherever data changes.** Breck and colleagues ask that "Feature expectations
are captured in a schema" and that "Data invariants hold in training and serving
inputs"[^breck-ml-test-score]; CD4ML checks that data matches its expected schema and value
assumptions[^sato-wider-windheuser-cd4ml]. The check runs where training or serving data changes,
before a model trained on that data is evaluated.

**Evaluation against agreed data becomes a release gate.** Breck and colleagues ask that "Model quality
is validated before attempting to serve it" and is "sufficient on all important data
slices"[^breck-ml-test-score]. CD4ML uses metrics as a simple quality gate, by threshold tests or by
ratcheting against the current model, with manual stages where people decide whether a model is
promoted[^sato-wider-windheuser-cd4ml]. The result for the exact model version is read at
[release readiness](release-readiness.html). None of these sources sets a threshold, and Sculley and
colleagues warn that thresholds set by hand can become invalid when a model is updated on new
data[^sculley-hidden-debt]; the evaluation data and the bar remain the team's own recorded decision.

**Monitoring becomes a gate that stays open.** Breck and colleagues ask that models are tested "via a
canary process" before production serving, can be "quickly and safely rolled back", "are not too
stale", and have not regressed "in prediction quality on served data"[^breck-ml-test-score]. The AI
RMF asks for monitoring in production, implemented post-deployment monitoring plans, and mechanisms to
supersede, disengage or deactivate a system whose performance is inconsistent with intended
use[^nist-ai-rmf]. These land at [deploy verification](deploy-verification.html) and
[Operate](operate.html). Because the data a model meets can shift after release and lower its
accuracy[^lu-concept-drift-review], this site treats passing deploy verification as the start of the
monitoring evidence, not its end.

No public source found describes how coding agents change the delivery of an ML model. This site's
recommended practice is that an agent's change to feature code, training configuration or evaluation
data passes the same gates as a person's, and that no single change alters both the agreed evaluation
data and the model it judges.

## Risk tier

This site fixes no number of tiers and no set of gates per tier. A risk's level is measured by its
impact and likelihood[^istqb-risk-level]; the AI RMF defines risk as "the composite measure of an
event's probability of occurring and the magnitude or degree of the consequences"[^nist-ai-rmf]. How a
team sets its [risk tier](glossary.html#risk-tier) is on [Risk tier](risk-tier.html). Which factors
raise or lower it for this product type is this site's reading of the sources below.

**Training data provenance.** The AI RMF says training data may not be a true or appropriate
representation of the deployment context, that keeping its provenance helps attribute decisions to
subsets of it, and names the use of pre-trained models among sources of added risk as well as
benefit[^nist-ai-rmf]. Data of unknown origin, or a model built on another party's model, raises the
tier.

**The people affected.** The AI RMF asks for the likelihood and magnitude of each identified impact
based on expected use[^nist-ai-rmf], and model cards report evaluation across the groups relevant to a
model's use[^mitchell-model-cards]. Output that decides something about people raises the tier. This
page draws no legal, safety or fairness conclusion.

**Feedback loops and unseen consumers.** Sculley and colleagues describe hidden feedback loops "in
which two systems influence each other indirectly through the world" and undeclared consumers of a
model's output[^sculley-hidden-debt]. CD4ML advises capturing whether the consuming application used or
overrode the model's output, because acting on predictions can bias later training
data[^sato-wider-windheuser-cd4ml]. Both raise the tier.

The controls in the gates above, reproducible training, validated data, evaluation before serving, a
canary with a way back, and monitoring[^breck-ml-test-score], lower it; no source cited here measures
by how much.

## Workflows affected

[Release readiness](release-readiness.html) reads the model's evaluation result with the rest of the
candidate's record; [deploy verification](deploy-verification.html) adds the canary and the way back
for the model; [Operate](operate.html) carries monitoring for drift and staleness. Where a change alters
the shape of training or serving data, the data model and migration plan
([W10](workflow-catalog.html#W10)) and data change execution ([W16](workflow-catalog.html#W16)) apply
as their catalog rows state, and a schema change as a flow of its own is on
[Migration and rollback](migration-and-rollback.html).

Evaluation rerun ([W35](workflow-catalog.html#W35)) and [Skills with evals](skills-and-evals.html)
evaluate the tools, an agent's skills and the models agents run on. They say nothing about whether the
product's own model is fit to release.

## Related

- [Full feature flow](full-feature-flow.html): the default flow this page differs from.
- [Web and cloud apps](web-and-cloud-apps.html) and
  [Embedded and connected products](embedded-and-connected-products.html): the other product types.
- [Risk tier](risk-tier.html) and [Migration and rollback](migration-and-rollback.html).
- [Release readiness](release-readiness.html), [Deploy verification](deploy-verification.html),
  [Release](release.html), [Deploy](deploy.html) and [Operate](operate.html).
- [Delivery templates](delivery-templates.html) and [Evidence record](evidence-record.html): where
  release records take their shape and are kept.
- [AI use policy](ai-use-policy.html), [Coding agents and model providers](coding-agents-and-models.html)
  and [Skills with evals](skills-and-evals.html): models used to build software, not the model being
  delivered.
- Terminology: [AI SDLC](glossary.html#ai-sdlc), [model card](glossary.html#model-card),
  [concept drift](glossary.html#concept-drift) and [risk tier](glossary.html#risk-tier).

## Sources

- CD4ML, versioning, kinds of testing, quality gates, manual promotion and capturing the consuming
  decision: Sato, Wider and Windheuser, martinfowler.com (2019)[^sato-wider-windheuser-cd4ml].
- System-level debt, feedback loops, undeclared consumers, fixed thresholds and live monitoring:
  Sculley and colleagues, NeurIPS 2015[^sculley-hidden-debt].
- Tests and monitoring for production ML: Breck and colleagues, the ML Test
  Score[^breck-ml-test-score].
- Model cards: Mitchell and colleagues, FAT* 2019[^mitchell-model-cards]; concept drift: Lu and
  colleagues[^lu-concept-drift-review].
- Drift, risk, provenance, impact and post-deployment monitoring: NIST AI RMF 1.0[^nist-ai-rmf].
- The lifecycle for building AI systems: IBM[^ibm-ai-lifecycle]; risk level: the ISTQB
  glossary[^istqb-risk-level].
- This site's recommended practice, which no public source states: recording code, data and model
  versions together; the model card beside the release notes; deploy verification as the start of
  monitoring evidence; agents' changes held to the same gates; the risk factors as raising or lowering
  the tier.
