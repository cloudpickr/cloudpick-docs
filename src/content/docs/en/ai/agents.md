---
title: AI Agents
description: Concepts, architecture, protocols, vendor platforms, and comparison of coding/desktop/autonomous operations agents.
---

> Last reviewed: October 2026

## From Prompting to Agents

:::note[Prerequisites and related documents]
If you are new to AI, read [Getting Started with AI](../../ai/getting-started/) and [Prompt Engineering](../../ai/prompt-engineering/) first. This document focuses on the concepts, architecture, and vendor platforms of autonomous agents that build on top of them. For organizational adoption strategy, see the [Agent Adoption Guide](../../ai/agent-adoption/).
:::

In a single-turn interaction, a model responds to a prompt. An AI agent can call tools to pursue a goal and use the results to decide what to do next.

| Aspect | LLM Prompting | AI Agent |
| --- | --- | --- |
| Execution | Single request-response | Multi-step loop (observe → think → act → repeat) |
| External integration | Limited | Tool calling (APIs, DBs, filesystem) |
| Autonomy | The user specifies the next request | Selects follow-up actions within its permissions and approval policy |

**When agents are unnecessary:** Simple Q&A, well-defined pipelines (Step Functions, etc.), real-time response requirements.

---

## Agent Types

| Type | Audience | Examples | Characteristics |
| --- | --- | --- | --- |
| **Desktop Agent** (work) | All employees | Claude Cowork, AWS Quick, ChatGPT Work, M365 Copilot, Gemini | Local file/app access, Computer Use, MCP connectors |
| **Coding Agent** (dev) | Engineering | Kiro, Claude Code, Codex, Grok Build, Copilot, Antigravity, OpenCode | Terminal/IDE/Git, code gen/edit/test/PR |
| **Autonomous Ops Agent** | DevOps/Security/FinOps | AWS Ops Agent / AWS Security Agent / AWS Ops Agent for FinOps, Security Copilot, Google SecOps Agents | Run duration and approval requirements vary by product and task |

### Desktop Agents — Why They Emerged

Depending on the product, desktop agents can use local files and apps, a browser, and external connectors to carry out multi-step tasks.

| Aspect | Self-hosted (OpenClaw, Hermes, etc.) | Managed (Claude Cowork, Quick, Copilot) |
| --- | --- | --- |
| Deployment | You manage installation and updates | Central management with MDM or SSO where supported |
| Model | Local / personal API key | Vendor-hosted (frontier models) |
| Data controls | You configure policies for local data and connected services | DLP, connector restrictions, and audit logs vary by product and plan |
| Benefits | Flexibility over the runtime and tool configuration | Can use managed controls and integrations with enterprise tools |

[Claude Cowork](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile) runs cloud sessions across web, desktop, and mobile. Working with connected local files requires the Claude Desktop app to stay open on that computer.

:::note
When evaluating products, review the model, data source coverage, file permissions, and approval and audit controls. For rollout guidance, see the [Agent Adoption Guide](../../ai/agent-adoption/).
:::

### Autonomous Operations Agents

Check supported tasks and permissions for each product.

| Domain | AWS | Microsoft | Google Cloud |
| --- | --- | --- | --- |
| Security | AWS Security Agent (GA) | Security Copilot Phishing Triage (GA) | Google SecOps Triage and Investigation (GA) |
| DevOps/SRE | AWS Ops Agent (GA, formerly AWS DevOps Agent) | Azure Copilot Troubleshooting Agent (GA) | Gemini Cloud Assist investigations (Preview, support contract or access approval required) |
| FinOps | [AWS Ops Agent for FinOps](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/) (Preview) | Azure Copilot Cost Optimization | — |
| Coding | Kiro (IDE/CLI/Web) | GitHub Copilot | Antigravity |

- AWS DevOps/SRE: [network connectivity troubleshooting](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/) (Preview).
- AWS DevOps/SRE: [code change risk analysis GA (no additional cost through 2027-02-02)](https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/).
- AWS DevOps/SRE: [constellations](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/) (cross-team incident investigation coordination).
- AWS DevOps/SRE: supports [Slack code channels and Microsoft Teams two-way conversations](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-devops-agent-slack-code-channels-teams-two-way/) (2026-11-19).

### The shift to always-on proactive agents

Always-on agents can keep working in the background. Proactive agents can suggest or perform tasks on a schedule or in response to events.

Compare products on these capabilities and constraints.

- **Background execution** — Check whether work continues when the app is closed or the device is off.
- **Execution environment** — Check what is required for cloud execution and access to local devices.
- **Proactive checks** — Check whether app events or schedules can trigger work.
- **Sensitive action controls** — Check approval and auditing options for sending, purchasing, and deletion.

The representative product from each vendor is below. "Category" indicates consumer vs. enterprise.

| Product | Vendor | Released | Category | Governance & security notes |
| --- | --- | --- | --- | --- |
| [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) | Meta | 2026.09 | Consumer | Runs on a dedicated Secure VM. A separate Sentinel agent approves outbound traffic, and credentials are used without being exposed |
| [Autopilot](https://learn.microsoft.com/copilot/autopilot/requirements) (formerly Scout) | Microsoft | 2026.06–09 | Enterprise | Dedicated agent identity and approval controls. Frontier preview |
| [Quick always-on agents](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) | AWS | 2026.09 | Enterprise | Scheduled and monitoring agents run always-on in the cloud. Admin controls (MDM, permissions), Purview DLP integration |
| [Gemini Spark / Daily Brief](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) | Google | 2026.05 (I/O) | Consumer | Background execution in the cloud. The Mac app can access local files with permission |
| [dots](https://openai.com/index/introducing-dots/) | OpenAI | 2026.09 (DevDay) | Consumer/Enterprise | Always-on cloud execution. Available on ChatGPT Plus, Pro, Business, and Enterprise |
| [Claude Duet](https://claude.com/resources/articles/claude-duet) | Anthropic | 2026.10 | Consumer/Team | Checks with users before sensitive actions. Available without a waitlist on Pro, Max, Ultra, and Team in supported countries |

:::note
For an organizational rollout, verify agent identity, where DLP applies, sensitive-action approvals, and audit logs. See the [Agent Adoption Guide](../../ai/agent-adoption/) for rollout policies and non-human identity management.
:::

:::caution
Always-on agents carry two main risks. First, long autonomous execution can **run up costs**. Second, external input can expose them to **cross-app prompt injection**. Apply session budgets and auto-termination, connector allowlists, and an approval gate before sending or paying. For detailed risks, see [Desktop Agent Risks](#desktop-agent-risks) below.
:::

---

## Architecture Patterns

| Pattern | Description | When to Use |
| --- | --- | --- |
| **ReAct** | Alternates reasoning and action | Single agent, simple tool calls |
| **Plan-and-Execute** | Full plan then sequential execution | Complex multi-step tasks |
| **Multi-Agent** | Specialized agents collaborate by role | Large workflows, domain separation |
| **Human-in-the-Loop** | Human approval before risky actions | Production, high-risk operations |

---

## Agent Protocols — MCP, A2A

| Protocol | Role | Key Points |
| --- | --- | --- |
| [MCP](https://modelcontextprotocol.io/) | Agent → tools/data | 2026-07-28 specification. Stateless core and extensions framework |
| [A2A](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/) | Agent → agent (cross-vendor) | v1.0 (stable, March 2026). Multiple protocol bindings and signed Agent Cards |

MCP and A2A are [Agentic AI Foundation](https://aaif.io/blog/where-a2a-fits-in-the-open-agent-ecosystem) projects.

### MCP 2026-07-28 Key Changes

The 2026-07-28 revision includes these changes.

- **Stateless core** — Protocol-level sessions (`Mcp-Session-Id`) and `initialize` handshake removed. Serverless/edge deployment now possible
- **Extensions framework** — Reverse-DNS identifiers distinguish extensions, which are versioned independently of the core specification
- **Tasks** — Moves an experimental core feature to an official extension that supports polling for long-running task status
- **MCP Apps** — The host renders interactive UI resources from the server in a sandbox
- **Authorization hardening** — OAuth 2.1-based authorization improvements
- **Formal deprecation policy** — Roots, Sampling, and Logging marked deprecated

AgentCore Gateway supports the 2026-07-28 revision. Verify the versions and extensions supported by both your client and server before deployment.

---

## Vendor Agent Platforms

| Vendor | Platform | Strengths |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | Framework-agnostic, Harness (managed; distinct from the open-source Strands harness), Memory, Gateway (tool connect & invoke), MCP |
| Azure | [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview) | Prompt, voice, and hosted agents, MCP, [Agent 365](https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753) governance |
| Google | [Gemini platform](https://cloud.google.com/gemini/platform) (formerly Gemini Enterprise Agent Platform) | Open-source ADK, A2A support, Agent runtime |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm) | Responses API, hosted agents, and MCP tools. [Autonomous AI Database Serverless](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-11-support-mcp-server.htm) — built-in A2A and MCP servers (released on 2026-11-10). The MCP server supports [external IdP sign-in](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-12-extauth-support-mcp.htm) (2026-12-10). |

- Bedrock AgentCore: [Payments](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/) (GA on 2026-08-18), [e-commerce checkout added on 2026-11-29](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/).
- Bedrock AgentCore: [Connections](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/) (Preview, external tool integration for Harness), [agent and fleet cost visibility](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/) (Preview).
- Amazon Bedrock: [Claude Managed Agents](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) (Preview, tools run in the customer's AWS account) and [Managed Agents for OpenAI](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai.html) (Preview, local tools can run in customer compute).
- Gemini platform: [IAM Agent Identity](https://docs.cloud.google.com/iam/docs/release-notes#November_23_2026) (GA, agents authenticate to external services and Cloud Run or GKE workloads with their own identity). [Regional and multi-regional endpoints](https://docs.cloud.google.com/iam/docs/release-notes#December_08_2026) are GA (2026-12-08).
- Gemini platform: [GKE](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes-new-features) — Agent Sandbox (GA), Agent Substrate (GA, GKE Standard), Agent Identity for GKE (GA), Agent Gateway (Preview, Rapid channel).
- Gemini platform: [CEL policies](https://docs.cloud.google.com/gemini/platform/govern/policies/configure-cel-policies) (Preview, rules check MCP tool call arguments to allow or deny calls).

### Agent registry and gateway

As agents and tools multiply in an organization, teams rebuild the same capabilities and it gets hard to track who built what. Two layers address this — a **registry** is the catalog for finding what exists, while a **gateway** is the runtime entry point that tool calls actually pass through. They are complementary, not alternatives.

| Aspect | Agent registry | Agent gateway |
| --- | --- | --- |
| Role | Discovery, metadata catalog, governance | Tool-call relay, protocol translation, runtime auth |
| What it holds | Records for agents, tools, skills, MCP servers (owner, protocol, exposed functions, how to invoke) | Converts REST, Lambda, Smithy, MCP into invocable MCP tools |
| Main work | Search, publish approval (curation), ownership tracking | Ingress/egress auth, routing, audit logging |

:::note
Registering in a registry identifies "what exists" — it does not grant execution rights. Authorization and isolation at call time are handled separately by the gateway and runtime guardrails. For org-wide agent governance procedures, see the [Agent Adoption Guide](../../ai/agent-adoption/).
:::

Major vendors offer registry/directory services, and many extend their scope beyond their own platform to third-party and on-premises agents. The emphasis differs by vendor.

| Vendor | Service | Status & focus |
| --- | --- | --- |
| AWS | [Agent Registry](https://aws.amazon.com/bedrock/agentcore/) (Bedrock AgentCore) | GA 2026.08. Catalog of agents, tools, skills, MCP servers; curator approval; IAM & OAuth (JWT) |
| Google Cloud | [Agent Registry](https://docs.cloud.google.com/agent-registry/overview) (Gemini Enterprise Agent Platform) | GA. Catalog of MCP servers, tools, agents; runtime auto-registration (parts in Preview) |
| Microsoft | [Entra Agent Registry](https://learn.microsoft.com/entra/agent-id/identity-platform/what-is-agent-registry) (Entra Agent ID) | Preview. Identity/directory angle — inventory visibility across third-party builders and multi-platform agents |

:::note[Who it fits]
- **Agent creators (developers and non-developers)** — search for an existing capability to reuse, and inspect what an agent or tool does from its record before installing. Registering your own makes it a discoverable, reusable asset in the organization. Where curation is on, a publication is reviewed before it appears in search.
- **IT and platform teams** — operate the inventory and publish-approval process for agents, tools, and MCP servers across the organization, and control access with IAM/OAuth auth, encryption, and audit. Visibility depends on what is registered and collected, so execution control is applied separately through gateway and runtime policies.
:::

### Open-Source Frameworks

| Framework | Characteristics |
| --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | State machine-based multi-agent |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Role-based collaboration |
| [Strands Agents](https://strandsagents.com/) | AWS open-source, model-agnostic. SDK (assemble parts yourself) + harness (composition layer; `create_harness()` returns a finished agent, released 2026-09-21) |
| [AG2](https://ag2.ai/) (formerly AutoGen) | Community fork, open-source AgentOS |
| [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/) | AutoGen successor, GA 2026.04 |

:::note[The three Strands layers]
- **SDK** — a library for assembling agent building blocks yourself.
- **harness** — a thin composition layer on top of the SDK. It returns a standard Strands Agent wired with tools, context, session, memory, hooks, and a system prompt; every default is overridable.
- **Bedrock AgentCore** — a separate runtime layer that hosts agents in a managed environment.

The harness runs locally or on any cloud.
:::

---

## Coding Agents

| Product | Provider | Characteristics |
| --- | --- | --- |
| [Kiro](https://kiro.dev/) | AWS | Spec-driven, Hooks, IDE/CLI/Web |
| [Claude Code](https://github.com/anthropics/claude-code) | Anthropic | Agent Teams, 29 hooks, plugins |
| [Codex](https://openai.com/codex/) | OpenAI | Parallel agents, Computer Use |
| [Grok Build](https://x.ai/news/grok-build-cli) | xAI | 8 parallel sub-agents, Git worktree isolation |
| [GitHub Copilot](https://github.com/features/copilot) | Microsoft | Agent Mode, Agent Merge, Cloud Sessions |
| [Antigravity](https://antigravity.google/) | Google | Agent-first IDE, Managed Agents, [`/swarm`](https://antigravity.google/docs/swarm/) (Preview, multiple agents divide the work from a single prompt) |
| [OpenCode](https://opencode.ai/) | Anomaly | Open-source, model-agnostic |

:::note
Claude Code supports a 1M-token context window (GA in March 2026). On the Max, Team, and Enterprise plans it can work across an entire large codebase in a single session; check the [official docs](https://claude.com/blog/1m-context-ga) for supported models and conditions.
:::

---

## Deployment and Operations

| Area | Details |
| --- | --- |
| **Cost** | Measure per-task costs and set budgets and iteration limits for repeated model and tool calls |
| **Evaluation** | Task success rate, tool selection accuracy, hallucination rate. Use provider evaluation tools |
| **Observability** | OpenTelemetry-based tracing. Agent-specific metrics in [LLMOps](../../ai/llmops/) |
| **Security** | Prompt injection, privilege escalation, data exfiltration, infinite loops. Details in [AI Security](../../security/ai-security/) |

### Desktop Agent Risks

| Risk | Mitigation |
| --- | --- |
| Long-running session cost explosion | Session budgets, auto-termination |
| Cross-app injection | Connector allowlists, input sanitization |
| Autonomous agent drift | Checkpoints, kill switch, diff review |
| Shadow AI | Provide equivalent experience via official Desktop Agent |

---

## Checklist

- [ ] Determined whether an agent is actually needed (vs. simple prompting)
- [ ] Least-privilege + allowlist per tool
- [ ] Guardrails (input/output/execution limits)
- [ ] Human-in-the-Loop policy defined
- [ ] Tracing & monitoring (OpenTelemetry)
- [ ] Cost budgets and circuit breakers
- [ ] When operating many agents: inventory (registry) of agents, tools, and MCP servers plus a publish-approval process — apply execution control separately via gateway and runtime policies
- [ ] Adoption strategy per [Agent Adoption Guide](../../ai/agent-adoption/)

## Related Documents

- [Agent Adoption Guide](../../ai/agent-adoption/) — AX strategy, rollout, governance
- [AI Platform and Model Comparison](../../ai/ai-ml/) — model catalog
- [LLMOps](../../ai/llmops/) — agent observability, evaluation, cost
- [AI Security](../../security/ai-security/) — guardrails, prompt injection
- [LLM Channel Selection Guide](../../ai/1p-vs-3p/) — seat vs. API, channel patterns
- [Field Deployment](../../about-cloud/field-deployment/) — the role that lands agents in production in a customer environment and makes go-live / human-in-the-loop decisions

## References

- [Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/)
- [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-get-started.html) · [Google Agent Registry](https://docs.cloud.google.com/agent-registry/overview) · [Microsoft Entra Agent Registry](https://learn.microsoft.com/entra/agent-id/identity-platform/what-is-agent-registry)
- [Microsoft Foundry Agents](https://learn.microsoft.com/azure/ai-foundry/agents/)
- [Gemini Agent Platform](https://cloud.google.com/products/agent-builder)
- [MCP](https://modelcontextprotocol.io/) · [MCP 2026-07-28 Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) · [A2A](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/)
- [Kiro](https://kiro.dev/) · [Claude Code](https://github.com/anthropics/claude-code) · [Codex](https://openai.com/codex/)
- Proactive agents: [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [Microsoft Scout](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) · [Microsoft Copilot (Home, Code, Autopilot)](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) · [AWS Quick](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) · [Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [OpenAI DevDay 2026](https://openai.com/devday/2026/) · [Claude Duet](https://claude.com/resources/articles/claude-duet)
