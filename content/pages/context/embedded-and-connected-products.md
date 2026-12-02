---
id: embedded-and-connected-products
type: context-variant
band: context
map_box: "Embedded and connected"
title: Embedded and connected products
summary: The product type in which software ships on hardware that customers keep and operate, so that some tests need the hardware or a model of it, every update must be verified and recoverable on units already in the field, and old versions stay in service long after release.
key_terms: [ai-sdlc, hardware-in-the-loop-testing, sandbox, could-not-run, firmware-update-manifest, risk-tier, risk-level]
sources: [nist-ir-8259r1, ietf-rfc-9019, nist-800-193, ibm-ai-lifecycle, ieee-hil-simulation, nist-glossary-sandbox, sarif-2-1-0, ietf-rfc-9124, nist-ir-8259a, nist-800-53, istqb-risk-level]
related: [tool-access-and-isolation, ci-runner-and-change-host, adapters, check-results-and-decisions, change-controls-and-standards, deploy, deploy-verification, release, release-readiness, operate, web-and-cloud-apps, data-and-ml-models, dependency-and-cve-fix, risk-tier, full-feature-flow]
review_record: content/reviews/1.9.0-context.md
---

## What it is

Embedded and connected products, on this site, are products with software on them: the software
ships inside hardware, and keeps running on units that customers own and operate. NIST IR 8259
Rev. 1, NIST's guidance for manufacturers of Internet of Things (IoT) products, describes such
products as "digital equipment or systems that sense or actuate on the physical world" while
connected or connectable to the Internet, and says an IoT product may be a single IoT device or
include additional product components[^nist-ir-8259r1]. The IETF's firmware update architecture for
the Internet of Things, known as SUIT, addresses reliable and secure updates for devices with limited
resources, and treats firmware, software and image as interchangeable terms[^ietf-rfc-9019]. NIST SP
800-193 adds the firmware a device needs to start at all, describing the platform as "a collection of
fundamental hardware and firmware components needed to boot and operate a system"[^nist-800-193].
The product type is recognised by two facts: some checks need the hardware or a model of it, and a
change reaches users only when units in the field accept an update, such as one sent over the network,
known as an over-the-air (OTA) update.

This page describes how delivery in an AI SDLC (the software development lifecycle with AI agents
doing part of the work) changes for that product type. The term does not mean here the lifecycle for
building AI systems themselves, from dataset preparation and training to deployment and
monitoring[^ibm-ai-lifecycle]; machine-learning models that run on devices are covered on
[Data and ML models](data-and-ml-models.html). The page draws no safety, certification or regulatory
conclusion.

## What changes

The [full feature flow](full-feature-flow.html) is the default sequence of work, and its phase pages
assume a service the team deploys and runs itself, as [Web and cloud apps](web-and-cloud-apps.html)
describes. Three things differ when the software ships on hardware.

**Some tests need the hardware.** In hardware-in-the-loop testing, the real hardware under test is
connected to a computer that simulates, in real time, the physical surroundings the hardware is built
to act on. The simulation produces the inputs the hardware would receive and responds to its outputs,
so engineers can try conditions that are dangerous or impractical to produce for real, and inject
faults, on a bench[^ieee-hil-simulation]. The IETF architecture adds that installing an update robustly
"requires proper testing and offering of recovery strategies when a firmware update is
unsuccessful"[^ietf-rfc-9019].

A [sandbox](tool-access-and-isolation.html#sandboxes), in the sense NIST's glossary records, is "a
restricted, controlled execution environment" that keeps software away from any system resource it is
not authorised to use[^nist-glossary-sandbox]. No public source found says so directly, but on this
site's reading a hardware-in-the-loop check cannot run in an ordinary build sandbox or an agent's
sandbox: it needs a physical unit and a rig attached to the machine that runs it, which such an
environment is built to keep out. The check runs where the rig is, on a runner the team trusts with
that hardware; [CI runner and change host](ci-runner-and-change-host.html) sets out what a build
platform is trusted with.

When the rig or the unit is unavailable, the check reports [could_not_run](glossary.html#could-not-run),
never a pass. The name is this site's; SARIF keeps the same distinction by recording whether a tool's
run succeeded apart from its results[^sarif-2-1-0]. What that result is worth to a decision is under
[could_not_run](check-results-and-decisions.html#could_not_run), and how a tool reports it under
[reporting that a tool could not run](adapters.html#reporting-that-a-tool-could-not-run).

**A change reaches users through units in the field.** The SUIT architecture says "The firmware image
is authenticated and integrity protected", and that attempts to flash a modified or untrusted image
"must be prevented"[^ietf-rfc-9019]. A device must not fail when power or the network is lost during
an update, and needs a recovery strategy if the update fails; when a new image is invalid, its
bootloader selects other valid firmware or obtains new valid firmware[^ietf-rfc-9019]. The architecture
names the author, "the entity that creates the firmware image"; the device operator, responsible for
"the day-to-day operation of a fleet of IoT devices"; and the status tracker, which can trigger updates
remotely and shows which devices have received an update and which are still
pending[^ietf-rfc-9019]. Each update travels with a
[firmware update manifest](glossary.html#firmware-update-manifest), which RFC 9124 calls "a concise and
machine-processable metadata document" that "describes the firmware image(s) and offers appropriate
protection"[^ietf-rfc-9124]; RFC 9019 says it "is protected against modification and provides
information about the author"[^ietf-rfc-9019]. The elements RFC 9124 lists for it include a monotonic
sequence number, payload digests and a signature[^ietf-rfc-9124]. Both RFCs are published for
information, not as Internet standards.

**Versions stay in the field.** NIST notes that IoT products "may remain in service much longer than
software or other digital components are supported", and that post-market software updates are
"critical to keeping IoT products in service longer"[^nist-ir-8259r1]. Update capabilities "will
require ongoing development and effort", manufacturers need to consider how long they can
realistically support them, and communicating support and lifespan expectations helps customers
plan[^nist-ir-8259r1]. RFC 9019 says updates should be obtainable "even after a product is
discontinued" to address critical flaws[^ietf-rfc-9019], and RFC 9124 names as a threat a device "that
has been offline for a long time and runs an old firmware version"[^ietf-rfc-9124]. Read together, these
sources describe delivery into a fleet that runs several versions at once, not onto one running
revision.

## Gates that move

Each move below rests on a public source; where it lands in this lifecycle is this site's reading.
Which checks a team runs remains its own choice.

**A test on representative hardware, or a model of it, joins the path before release.** RFC 9019 ties
robust installation to proper testing[^ietf-rfc-9019], and hardware-in-the-loop testing lets the
hardware meet conditions that are dangerous or impractical to produce for real[^ieee-hil-simulation].
Running that test before release, on a runner where the rig is, and recording could_not_run when the
rig is absent, is this site's recommended practice.

**A signed and verified update joins the release path.** "To accept an update, a device needs to
verify the signature covering the manifest"[^ietf-rfc-9019]. NIST SP 800-193 has an authenticated
update use digital signatures, and requires the signature of a new or recovery image to be verified
before the update completes[^nist-800-193]. NISTIR 8259A, NIST's core baseline of IoT device
capabilities, lets only authorised entities update a device's software, and lists among the common
elements "the ability to verify and authenticate any update before installing it"[^nist-ir-8259a].
NIST SP 800-53 control SI-7 asks for integrity verification tools that detect unauthorised changes to
software and firmware, and its enhancement SI-7(15) for cryptographic authentication of software or
firmware components before installation[^nist-800-53].

**A downgrade is refused unless it is authorised.** In RFC 9019, a device presented with "an old but
valid manifest and firmware must not be tricked into installing such firmware"[^ietf-rfc-9019]. RFC 9124
says "Devices must reject manifests with sequence numbers smaller than any onboard sequence number",
and adds, "This is not a firmware version field."[^ietf-rfc-9124] SP 800-193 asks for the ability to
prevent unauthorised updates to an earlier authentic version[^nist-800-193]. Going back is not banned:
NISTIR 8259A also lists the ability for authorised entities "to roll back updated software to a
previous version"[^nist-ir-8259a], and NIST IR 8259 Rev. 1 names both "a rollback capability to a secure
state" and "an anti-rollback capability for specific types of security updates"[^nist-ir-8259r1]. As
this site reads them, the gate checks that every return to an older version is authorised, not that
none happens.

**Recovery is tested before release.** SP 800-193 rests firmware resiliency on three principles:
protection, keeping firmware code and critical data "in a state of integrity"; detection of when they
"have been corrupted"; and recovery, "restoring Platform Firmware code and critical data to a state of
integrity"[^nist-800-193]. Recovery first verifies the integrity and authenticity of the image, "should
be capable of recovering to last known good critical data", and must be able to restore critical data
to factory defaults[^nist-800-193]. With RFC 9019's recovery strategy and its tolerance of power or
network loss[^ietf-rfc-9019], these describe behaviour a test can exercise. Testing it before release,
rather than first meeting it in the field, is this site's recommended practice.

**The support period is stated at release.** NIST asks manufacturers to consider how long they can
support update capabilities and to communicate support and lifespan
expectations[^nist-ir-8259r1]; reading that statement as part of release readiness is this site's
recommended practice. No source cited here applies staged exposure to units in the field, so this page
adds no gate of that kind.

## Risk tier

A risk tier is an organisation's own classification of a change, after the ISTQB glossary's risk
level, the measure of a risk defined by its impact and likelihood[^istqb-risk-level];
[Risk tier](risk-tier.html) and the glossary entry [risk tier](glossary.html#risk-tier) set it out. No
public source found grades this product type as a class. The factors below are this site's reading of
the sources cited with them.

- **Physical effect.** These products "sense or actuate on the physical world"[^nist-ir-8259r1], and
  hardware-in-the-loop testing exists partly because some conditions are dangerous to produce for
  real[^ieee-hil-simulation]. A change to what a unit does physically raises impact.
- **No remote way back.** SP 800-193 says a successful attack on platform firmware could render a
  system inoperable, "perhaps permanently", or require reprogramming by the original
  manufacturer[^nist-800-193]; RFC 9019 leaves the bootloader out of updates because "a failed update of
  the bootloader poses a reliability risk"[^ietf-rfc-9019]. A change that cannot be recovered remotely if
  it fails raises impact.
- **Reach.** Through the device operator and the status tracker, one release can reach a whole
  fleet[^ietf-rfc-9019]. As recommended practice, wider reach raises impact.
- **Old units.** A device long offline on old firmware is a named threat[^ietf-rfc-9124], and products
  can outlive their software support[^nist-ir-8259r1]. Both raise likelihood.

A recovery path tested before release, authorised rollback to a secure state, and a verified signature
on every update lower the tier, as recommended practice; no source cited here measures by how much.
Domain obligations, such as functional-safety standards where they apply, enter as rules in the way
described under [domain standards as they apply](change-controls-and-standards.html#domain-standards-as-they-apply);
this page names none and draws no conclusion from them.

## Workflows affected

Each catalog row holds the workflow's own definition; this page names and links them only.

- [Deployment and post-deploy verification](workflow-catalog.html#W26) (see the
  [Deploy verification](deploy-verification.html) page): when the target is a unit in the field,
  halting or going back depends on the unit's own recovery and authorised rollback rather than on
  redeploying a service. This is the site's reading.
- [Release readiness](workflow-catalog.html#W25) (see the [Release readiness](release-readiness.html)
  page): reads evidence of the kinds named under Gates that move, from the hardware test result to the
  stated support period.
- [Vulnerability response](workflow-catalog.html#W29): a published vulnerability in software that units
  in the field run; updating a dependency for one is on [Dependency and CVE fix](dependency-and-cve-fix.html).

No public source found describes how AI agents change delivery for this product type. This site's
recommended practice is that an agent's change passes the same hardware, signature and recovery checks
as a person's, and that an agent's run never holds the key that signs a release image.

## Related

- [Tool access and isolation](tool-access-and-isolation.html#sandboxes): what an agent's run can reach,
  and why a rig sits outside it.
- [CI runner and change host](ci-runner-and-change-host.html): where checks run and what a build
  platform is trusted with.
- [Adapters](adapters.html#reporting-that-a-tool-could-not-run) and
  [Check results and decisions](check-results-and-decisions.html#could_not_run): reporting a check that
  had no hardware, and what that result is worth.
- [Change controls and standards](change-controls-and-standards.html#domain-standards-as-they-apply):
  how domain obligations become rules.
- [Deploy](deploy.html), [Deploy verification](deploy-verification.html), [Release](release.html),
  [Release readiness](release-readiness.html) and [Operate](operate.html): the phases and workflows that
  change most for units in the field.
- [Web and cloud apps](web-and-cloud-apps.html) and [Data and ML models](data-and-ml-models.html): the
  other product types.
- [Dependency and CVE fix](dependency-and-cve-fix.html): updating a dependency, routinely or for a
  published vulnerability.
- [Risk tier](risk-tier.html) and [Full feature flow](full-feature-flow.html): how a change is
  classified, and the default flow this page differs from.
- Terminology: [could_not_run](glossary.html#could-not-run), [sandbox](glossary.html#sandbox),
  [risk tier](glossary.html#risk-tier),
  [hardware-in-the-loop testing](glossary.html#hardware-in-the-loop-testing) and
  [firmware update manifest](glossary.html#firmware-update-manifest).

## Sources

- IoT products, their life in service, support periods and rollback and anti-rollback capabilities:
  NIST IR 8259 Rev. 1[^nist-ir-8259r1]; the software update capability of IoT devices: NISTIR
  8259A[^nist-ir-8259a].
- Firmware update architecture, roles, signatures, downgrades and recovery: IETF RFC
  9019[^ietf-rfc-9019]; the manifest, its elements and threats to it: IETF RFC 9124[^ietf-rfc-9124].
- Platform firmware, authenticated updates, protection, detection and recovery: NIST SP
  800-193[^nist-800-193]; software and firmware integrity: NIST SP 800-53, SI-7[^nist-800-53].
- Hardware-in-the-loop testing: IEEE Technology Navigator[^ieee-hil-simulation]; sandbox: the NIST
  glossary[^nist-glossary-sandbox]; a tool's run recorded apart from its results: SARIF
  2.1.0[^sarif-2-1-0]; risk level: the ISTQB glossary[^istqb-risk-level]; the lifecycle for building AI
  systems: IBM[^ibm-ai-lifecycle].
- This site's recommended practice or reading, which no public source states: why a hardware check
  cannot run in a sandbox; where each gate lands; the support period at
  release readiness; the risk factors as raising or lowering the tier; agents held to the same checks
  and kept from the signing key.
