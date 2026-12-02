---
id: tool-access-and-isolation
type: concept
band: enablement
map_box: "Tool access (MCP), sandboxes, permissions, secrets"
title: Tool access and isolation
summary: How an AI agent reaches tools and data through the Model Context Protocol, and what bounds it at run time, namely a sandboxed execution environment, permissions scoped to its identity and to each tool, and credentials supplied at run time, each tied to the specification or control text that states it.
key_terms: [ai-sdlc, model-context-protocol, sandbox, secret, least-privilege, excessive-agency, harness, export-example]
sources: [mcp-spec, mcp-architecture, mcp-tools, mcp-authorization, mcp-security-best-practices, nist-glossary-sandbox, nist-glossary-authenticator, nist-800-53, nist-glossary-least-privilege, nist-800-190, owasp-llm06-2025, owasp-ai-agent-security-cs, owasp-secrets-management, bockeler-harness]
related: [agent-permissions, harness-engineering, adapters, workflows, evidence-schema, engineering-kit, deploy, operate, ai-use-policy, separation-of-duties-and-approval, coding-agents-and-models, ci-runner-and-change-host]
review_record: content/reviews/1.8.0-enablement.md
---

## Definition

Tool access and isolation is the runtime side of agent control: how an AI agent reaches tools and
data, and what limits what it can do once it has them. In an AI SDLC (the software development
lifecycle with AI agents doing part of the work), four mechanisms make it up, and this page takes them
in the order the map lists them. The first is the protocol through which the agent reaches tools. The
Model Context Protocol (MCP) describes itself as "an open protocol that enables seamless integration
between LLM applications and external data sources and tools"[^mcp-spec]. The second is the sandbox:
in the definition NIST's glossary records from CNSSI 4009-2022, "a restricted, controlled execution
environment that prevents potentially malicious software ... from accessing any system resources
except those for which the software is authorized"[^nist-glossary-sandbox]. The third is the set of
permissions held by the identity the agent acts through. The fourth is the handling of secrets, the
passwords, keys and tokens that prove that identity; NIST SP 800-53 calls such a credential an
authenticator, something the claimant possesses and controls, typically a cryptographic module or
password, and notes that it was previously called a token[^nist-glossary-authenticator].

## Why it matters

A tool gives an agent reach beyond its own text. The MCP specification says the protocol "enables
powerful capabilities through arbitrary data access and code execution paths", and that everyone who
implements it must address the security and trust questions that follow[^mcp-spec]. It also says that
"MCP itself cannot enforce these security principles at the protocol level". Implementors should
therefore build their own consent and authorization flows, access controls and data
protections[^mcp-spec]. The specification treats tools as arbitrary code execution, to be handled with
caution, and tells clients to consider descriptions of a tool's behaviour, such as its annotations,
untrusted unless they come from a trusted server[^mcp-spec][^mcp-tools].

The risk has a public name. OWASP calls it [excessive agency](glossary.html#excessive-agency): the
vulnerability that enables damaging actions in response to unexpected, ambiguous or manipulated model
output[^owasp-llm06-2025]. OWASP's root causes and mitigations are set out, as questions about the
agent's account, under
[what shifts with agents](agent-permissions.html#what-shifts-with-agents). OWASP's AI Agent Security
Cheat Sheet counts tool abuse and privilege escalation, data exfiltration and excessive autonomy among
the key risks for agents[^owasp-ai-agent-security-cs].

What these sources share is where the limit sits. The cheat sheet asks for authorization to be enforced
in the component that executes an action, outside the agent's context[^owasp-ai-agent-security-cs], and
OWASP's complete mediation places the decision in downstream systems rather than in the
model[^owasp-llm06-2025]. The four mechanisms below place
the limit outside the agent, in the host, the execution environment, the systems it calls and the way
its credentials arrive.

## How it works

### Tool access through MCP

MCP connects three parties with JSON-RPC 2.0 messages. Hosts are the LLM applications that initiate
connections, clients are the connectors inside a host, and servers are services that provide context
and capabilities[^mcp-spec]. Servers can offer resources (context and data), prompts (templated messages
and workflows) and tools (functions for the model to execute). Clients can offer elicitation, through
which a server asks the user for more information[^mcp-spec].

The architecture places the boundaries in the host. Each client talks to exactly one server and keeps
the boundaries between servers[^mcp-architecture]. The host creates and manages its clients, controls
their connection permissions and lifecycle, enforces security policies and consent requirements, and
handles the user's authorization decisions[^mcp-architecture]. One of the design principles follows from
this: a server should not be able to read the whole conversation or see into other servers. It receives
only the context it needs, while the full history stays with the host, and the host controls any
interaction between servers[^mcp-architecture].

Tools are "model-controlled": the model can discover and invoke them from its context and the user's
prompts, and the protocol does not mandate how users interact with that[^mcp-tools]. The specification
says there should always be a human in the loop able to deny a tool invocation, and that applications
should show which tools are exposed, indicate when one is invoked and present confirmation
prompts[^mcp-tools]. Hosts must obtain the user's explicit consent before invoking any tool and before
exposing user data to a server[^mcp-spec].

Both ends carry duties. On the tools page of the specification, servers must validate inputs,
implement access controls, rate-limit invocations and sanitise outputs. Clients should confirm
sensitive operations, show a tool's inputs before calling it, validate results before passing them to
the model, set timeouts and log tool usage for audit[^mcp-tools]. The protocol carries the call; the
host, the client and the server each enforce their part of the limit.

### Sandboxes

NIST SP 800-53 states the underlying control as SC-39, Process Isolation: "Maintain a separate execution
domain for each executing system process"[^nist-800-53]. The control statement does not name a
mechanism. On this site's reading, a sandbox in the glossary sense above is one way to meet it, and
containers are one widely used way to build such an environment.

NIST SP 800-190 describes containers as a form of operating system virtualization: several
applications share one operating system kernel but are segregated from each other[^nist-800-190]. It
says containers "provide a strong degree of isolation" but "do not offer as clear and concrete of a
security boundary as a VM", because the shared kernel gives a larger attack surface between objects than
a hypervisor does[^nist-800-190]. Its recommendations bound a container in several directions:

- group only containers with the same purpose, sensitivity and threat posture on one host kernel;
- control the network traffic that containers send out;
- let a container reach only specific file paths, processes and network sockets;
- run containers with read-only root file systems;
- give containers the minimal file system permissions, and never mount sensitive host directories in
  them;
- associate the creation of each container with an individual user identity, and log
  it[^nist-800-190].

MCP's security guidance applies the same idea to tool servers that run on the user's machine. It warns
that such servers run with the client's privileges, and says clients should execute server commands in
a sandboxed environment with minimal default privileges and restricted access to the file system, the
network and other system resources. Users then grant further privileges explicitly, such as access to a
directory or to the network, when they are needed[^mcp-security-best-practices]. Local servers should
use the standard input and output transport, which limits access to the client, or restrict access to
an HTTP transport[^mcp-security-best-practices]. Where a proxy spawns servers as child processes, the
guidance asks for them to be sandboxed or containerised, their file system access restricted, their use
of standard input and output logged, and further authorization for dangerous
commands[^mcp-security-best-practices]. OWASP's agent guidance says the same for agents themselves: do
not let an agent execute arbitrary code without sandboxing, and isolate agent execution
environments[^owasp-ai-agent-security-cs].

Read together, these sources say what crosses the boundary of an agent's run and what stays outside.
A tool call and its result cross, through a client that talks to one server[^mcp-spec][^mcp-architecture].
The full conversation stays with the host[^mcp-architecture]. Outbound network traffic is
controlled[^nist-800-190]. The file system is limited to named paths, mounted read-only where it can
be[^nist-800-190]. A credential arrives at run time and is not built into what runs[^nist-800-190].

### Permissions

Two NIST controls set the frame. AC-3, Access Enforcement, enforces approved authorizations for logical
access to information and system resources in line with the applicable access control
policies[^nist-800-53]. AC-6, Least Privilege, allows only the authorized accesses, for users "or
processes acting on behalf of users", that are needed for assigned tasks[^nist-800-53]; NIST's glossary
gives [least privilege](glossary.html#least-privilege) as each entity holding the minimum authorizations
its function needs[^nist-glossary-least-privilege]. An agent is a process acting on behalf of users, so
both apply to the identity it runs under.

Scoping happens per tool as well as per identity. OWASP's agent guidance asks for permissions scoped
per tool, read-only or write and to specific resources, for agents to hold the minimum tools their task
needs, and for authorization to be enforced in the execution component, outside the agent's
context[^owasp-ai-agent-security-cs]. OWASP's complete mediation, linked above, says the same of the
downstream systems an agent calls[^owasp-llm06-2025].

MCP gives the mechanism for remote servers. Authorization in MCP is optional. Where an HTTP-based
server supports it, the protected server acts as an OAuth 2.1 resource server, and the client acts on
behalf of a resource owner[^mcp-authorization]. A server must check that each access token was issued
for it as audience, must accept only tokens valid for its own resources, and must not accept or pass on
any other token[^mcp-authorization]. The security guidance forbids token passthrough, forwarding a
client's token to a downstream service without validation, because it can bypass security controls,
lose accountability and the audit trail, and break trust boundaries[^mcp-security-best-practices].

Scopes follow least privilege in the protocol's own terms. Servers should name the scopes a request
needs, and clients should ask only for those[^mcp-authorization]. The guidance recommends a minimal set
of scopes at first, with elevation when a privileged operation is first attempted, and warns against
wildcard or omnibus scopes[^mcp-security-best-practices]. A server may also list only the tools that
the presented authorization permits[^mcp-tools]. The guidance lists, as a common mistake, treating the
scopes a token claims as enough without authorization logic on the server[^mcp-security-best-practices].
These are one specification's options for its own protocol. This site uses them as an example of
scoping, not as a set of permission levels to adopt.

The runtime enforces a permission; it does not decide who should hold it. Granting, reviewing and
removing an agent's access, and the evidence each step leaves, are on
[Agent permissions and access review](agent-permissions.html).

### Secrets

NIST SP 800-53 manages credentials under IA-5, Authenticator Management. Among its requirements are
protecting authenticator content from unauthorized disclosure and modification, and changing or
refreshing authenticators at a period the organisation defines[^nist-800-53]. Its enhancement IA-5(7)
asks that unencrypted static authenticators are not embedded in applications or other forms of static
storage[^nist-800-53].

The container guidance says where a secret lives instead. NIST SP 800-190 says secrets should be stored
outside images and provided dynamically at run time as needed[^nist-800-190]. OWASP's Secrets
Management Cheat Sheet says secret mounts are mounted in by the orchestrator and never built in. It
says environment variables are generally accessible to all processes and may appear in logs or system
dumps, and does not recommend them unless other methods are not possible[^owasp-secrets-management]. It
describes a sidecar that fetches secrets directly from a secret manager, and short-lived sidecars that
terminate once they have fetched them[^owasp-secrets-management].

The cheat sheet's remaining points concern lifetime, access and logs. It recommends dynamic secrets
where possible, to reduce reuse of credentials, and notes that stopping a runner or restarting an
application does not by itself revoke credentials already issued[^owasp-secrets-management]. Access to
secrets follows least privilege: engineers do not have access to all secrets, and service accounts for
continuous integration and delivery are scoped strictly to the secrets they
require[^owasp-secrets-management]. Secrets must never be logged; they are encrypted or masked, and a
secret found in a log needs a removal process that keeps the log's integrity[^owasp-secrets-management].

MCP adds rules for its own transports. Implementations that use standard input and output should not
use the HTTP authorization flow, and should retrieve credentials from the environment
instead[^mcp-authorization]; where that means environment variables, OWASP's caution above
applies[^owasp-secrets-management]. Access tokens must not be placed in the URI query
string[^mcp-authorization], and passwords, keys and tokens should not be mirrored into HTTP headers
through the protocol's header-mirroring mechanism[^mcp-tools]. OWASP's agent guidance adds that sensitive data is not stored in agent memory
without encryption or redaction, credentials are not logged in plain text, and irreversible operations
use short-lived authorization artifacts[^owasp-ai-agent-security-cs].

No source read for this page says, in so many words, that a secret must stay out of a model's context.
This site recommends it as practice: the component that calls a tool holds the credential, and the
credential does not appear in prompts, tool descriptions, tool results passed back to the model, or
agent memory. The sources point the same way, since a server receives only the context it
needs[^mcp-architecture], authorization is enforced outside the agent's
context[^owasp-ai-agent-security-cs] and secrets arrive at run time[^nist-800-190]. How credentials are
handled in deployment configuration is on the [Deploy](deploy.html) page.

### The customer-record export

The site's running example is a hypothetical feature that lets application users export customer
records. Nothing the agent's identity may do reaches the decision fields of the evidence record
([Workflows](workflows.html#the-three-roles-agent-checks-and-people)). The agents that verify the
deployment and feed incidents back hold no write access to production
([Agent permissions](agent-permissions.html#the-customer-record-export)). On this page's terms, both are
permissions enforced by the systems the agents call, which is where AC-3 and complete mediation put
them[^nist-800-53][^owasp-llm06-2025].

The export also has a background worker whose query is broader than the request path's, so it reads
more records than the requesting user may see. That is the same shape of problem, a scope wider than
the task needs, but it sits in the product's code and concerns the product's users. It is not a tool
permission of the agent, and the page on agent permissions keeps the two apart
([Agent permissions](agent-permissions.html#the-customer-record-export)).

## Where it sits on the map

The box "Tool access (MCP), sandboxes, permissions, secrets" sits in the enablement band, which holds
the tools, people and the operating model that agent-assisted delivery relies on, in its "Agent runtime & tools" column. The column's other boxes cover
coding agents and model providers, spec-driven frameworks, and the continuous-integration runner and
change host. In the core band, the page on
[shaping the agent's environment](harness-engineering.html#computational-and-inferential-controls)
treats least privilege as part of the harness, Birgitta Böckeler's name for everything in an agent
except the model[^bockeler-harness], and says the agent runtime supplies the tools, sandboxes and
permissions that the harness configures. The kit's tool bindings each run under a machine identity with
no more access than their job needs, as set out under
[where the bindings sit](adapters.html#where-it-sits-on-the-map). In the assurance band, the page on
[agent permissions](agent-permissions.html) reviews the access this page enforces, and the
[AI use policy](ai-use-policy.html) decides which data may be sent to which models.

## Pitfalls

- **Trusting what an untrusted server says about its tools.** The specification treats tool annotations
  as untrusted unless they come from a trusted server[^mcp-tools][^mcp-spec]. Sign: a tool is approved
  for use because its description says it is read-only.
- **A token passed straight through.** A server forwards the client's token to a downstream service,
  which the security guidance forbids[^mcp-security-best-practices][^mcp-authorization]. Sign: the
  downstream service's audit trail cannot tell which server made a call, because every call carries
  the user's own token.
- **Broad scopes requested up front.** Wildcard or omnibus scopes are granted at the first
  connection[^mcp-security-best-practices]. Sign: a server's required scopes are the same for a read as
  for a delete.
- **A container taken for a virtual machine.** Containers share a kernel and give a less clear boundary
  than a VM, and NIST SP 800-190 groups only workloads of the same sensitivity on one
  kernel[^nist-800-190]. Sign: an agent's run shares a host kernel with a service that holds production
  data.
- **A secret built in, or left in the environment.** Credentials are embedded in images or code, or kept
  in environment variables where a mount or a fetch would work[^nist-800-190][^nist-800-53][^owasp-secrets-management].
  Sign: a credential appears in a build file, an image layer or a process dump.
- **Stopping a run taken for revoking it.** Stopping a runner does not revoke the credentials it was
  issued[^owasp-secrets-management]. Sign: a credential issued to a finished run still works the next
  day.
- **Authorization left to the model.** Whether an action is allowed depends on the agent's instructions
  rather than on the component that executes it[^owasp-ai-agent-security-cs][^owasp-llm06-2025]. Sign:
  the only thing stopping a destructive tool call is a sentence in a prompt.

## Related

- [Agent permissions and access review](agent-permissions.html): granting, reviewing and removing the
  access an agent's identity holds, and the evidence each step leaves.
- [Harness engineering](harness-engineering.html#computational-and-inferential-controls):
  least privilege as a control that does not depend on the agent's obedience.
- [Adapters](adapters.html#where-it-sits-on-the-map): the machine identity each
  binding runs under.
- [Workflows](workflows.html#the-three-roles-agent-checks-and-people): how each workflow grants
  its agent only what its task needs.
- [Evidence schema](evidence-schema.html#who-writes-each-field): which fields an agent's identity may
  write.
- [Engineering Kit](engineering-kit.html#what-an-installation-must-prove): the permissions an installation
  must prove.
- Agents near production: [Deploy](deploy.html) and
  [Operate](operate.html#what-deterministic-checks-hold).
- [AI use policy](ai-use-policy.html): which data may be sent to which models.
- [Separation of duties and change approval](separation-of-duties-and-approval.html): the controls on
  who may approve a change and who may make it.
- [Coding agents and model providers](coding-agents-and-models.html): the agents whose access this
  page bounds, and where they run.
- [CI runner and change host](ci-runner-and-change-host.html): the isolated runs in which builds and
  checks execute.
- Terminology: [Model Context Protocol](glossary.html#model-context-protocol),
  [sandbox](glossary.html#sandbox), [secret](glossary.html#secret),
  [least privilege](glossary.html#least-privilege), [excessive agency](glossary.html#excessive-agency)
  and the [export example](glossary.html#export-example).

## Sources

- The Model Context Protocol, its parties and primitives, its consent rule and its limits at protocol
  level: the MCP specification, version 2026-07-28[^mcp-spec]; its architecture page[^mcp-architecture];
  its tools page, including tool security considerations[^mcp-tools]; its authorization
  page[^mcp-authorization]; and its security best practices, on local servers, token passthrough and
  scope minimization[^mcp-security-best-practices].
- Sandbox defined: the NIST glossary, citing CNSSI 4009-2022[^nist-glossary-sandbox]. Authenticator
  defined: the NIST glossary, citing NIST SP 800-53 Rev. 5[^nist-glossary-authenticator].
- Process isolation, access enforcement, least privilege and authenticator management: NIST SP 800-53
  Rev. 5, SC-39, AC-3, AC-6, IA-5 and IA-5(7)[^nist-800-53]; least privilege defined: the NIST
  glossary[^nist-glossary-least-privilege].
- Containers, their isolation, egress, file system limits and secrets at run time: NIST SP 800-190,
  Application Container Security Guide[^nist-800-190].
- Excessive agency and complete mediation: OWASP Top 10 for LLM Applications 2025,
  LLM06[^owasp-llm06-2025]. Agent risks, per-tool scoping, sandboxing and agent memory: the OWASP AI
  Agent Security Cheat Sheet[^owasp-ai-agent-security-cs]. Secret mounts, environment variables,
  sidecars, dynamic secrets, access and logging: the OWASP Secrets Management Cheat
  Sheet[^owasp-secrets-management].
- The harness: Böckeler[^bockeler-harness].
- This site's recommended practice, which no public source states: keeping a credential out of the
  model's context, prompts, tool results and agent memory; reading SC-39 as the control behind
  sandboxing; and treating the MCP scope options as an example rather than a scheme.
