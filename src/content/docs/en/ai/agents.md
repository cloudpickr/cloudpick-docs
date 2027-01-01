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

Through 2026, the major vendors all moved in the same direction — from **chatbots that answer requests** to **always-on, proactive agents that act on their own**. Here, "always-on" means the agent keeps running in the background even after you close the app, and "proactive" means it suggests and performs work first, without waiting for a command.

These products share four traits.

- **Background execution** — work continues even when you step away.
- **Dedicated runtime** — each agent runs on its own cloud computer or VM.
- **Proactive checks** — it periodically checks connected apps (mail, calendar, etc.) and surfaces suggestions first.
- **Control over sensitive actions** — it supports human approval and an audit trail for actions like sending, paying, or deleting (whether approval is required depends on the product and the organization's settings).

The representative product from each vendor is below. "Category" indicates consumer vs. enterprise.

| Product | Vendor | Released | Category | Governance & security notes |
| --- | --- | --- | --- | --- |
| [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) | Meta | 2026.09 | Consumer | Runs on a dedicated Secure VM. A separate Sentinel agent approves outbound traffic, and credentials are used without being exposed |
| [Scout / Autopilot](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) | Microsoft | 2026.06–09 | Enterprise | New "Autopilots" category. Per-agent Entra identity, credentials redacted from logs, Purview DLP enforced in the moment. Approval for sensitive actions follows the organization's settings |
| [Quick always-on agents](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) | AWS | 2026.09 | Enterprise | Scheduled and monitoring agents run always-on in the cloud. Admin controls (MDM, permissions), Purview DLP integration |
| [Gemini Spark / Daily Brief](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) | Google | 2026.05 (I/O) | Consumer | 24/7 proactive, daily brief. The macOS app operates on the local machine |
| [dots](https://openai.com/devday/2026/) | OpenAI | 2026.09 (DevDay) | Consumer | Always-on agent introduced at DevDay 2026 |
| [Claude Duet](https://claude.com/resources/articles/claude-duet) | Anthropic | 2026.10 | Consumer/Pro | Built on Opus 5.5, daily brief. Checks with the user before sensitive actions. US Pro/Max research preview (waitlist) |

:::note
The crux of this shift is not model performance but **action boundaries and governance**. The enterprise products (Scout/Autopilot, Quick) all emphasize governed identity, in-the-moment DLP, and configurable approval for sensitive actions. For the action boundaries, approval policies, and auditing to apply at adoption, see the [Agent Adoption Guide](../../ai/agent-adoption/); for non-human identity management, see the "Agent identity" item in the same document.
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
| [MCP](https://modelcontextprotocol.io/) | Agent → Tools/Data | **2026-07-28 spec**: stateless core, Extensions framework, Tasks, MCP Apps. 400M+ monthly SDK downloads |
| [A2A](https://github.com/google-a2a/A2A) | Agent → Agent (cross-vendor) | v1.0 (March 2026 GA). Multi-protocol bindings, signed Agent Cards, 150+ participating orgs. IBM's ACP merged into A2A in August 2025 (Linux Foundation) |

All protocols are under [AAIF (Linux Foundation)](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) governance.

### MCP 2026-07-28 Key Changes

The largest revision of MCP since launch. Key changes:

- **Stateless core** — Protocol-level sessions (`Mcp-Session-Id`) and `initialize` handshake removed. Serverless/edge deployment now possible
- **Extensions framework** — Reverse-DNS identifiers with independent versioning. Tasks and MCP Apps graduated as official Extensions
- **Tasks** — Standard lifecycle for async long-running operations
- **MCP Apps** — Server-rendered interactive UI sandboxed at the host
- **Authorization hardening** — OAuth 2.1-based authorization improvements
- **Formal deprecation policy** — Roots, Sampling, and Logging marked deprecated

Already supported by AgentCore Gateway and Claude products.

---

## Vendor Agent Platforms

| Vendor | Platform | Strengths |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | Framework-agnostic, Harness (managed; distinct from the open-source Strands harness), Memory, Gateway (tool connect & invoke), MCP |
| Azure | [Microsoft Foundry Agents](https://learn.microsoft.com/azure/ai-foundry/agents/) | Responses API, MCP, [Agent 365](https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753) governance |
| Google | [Gemini Enterprise Agent Platform](https://cloud.google.com/products/agent-builder) | ADK (open-source), A2A native, Agent Runtime |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/iaas/Content/generative-ai/agents.htm) | RAG agents, Oracle DB integration, AI Guardrails. [Autonomous AI Database Serverless](https://docs.oracle.com/iaas/releasenotes/autonomous-database-serverless/2026-11-support-mcp-server.htm) — built-in A2A and MCP servers (released on 2026-11-10). The MCP server supports [external IdP sign-in](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-12-extauth-support-mcp.htm) (2026-12-10). |

- Bedrock AgentCore: [Payments](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/) (GA on 2026-08-18), [e-commerce checkout added on 2026-11-29](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/).
- Bedrock AgentCore: [Connections](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/) (Preview, external tool integration for Harness), [agent and fleet cost visibility](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/) (Preview).
- Bedrock AgentCore: [Claude Managed Agents for Amazon Bedrock](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) (Preview, charges apply only to model and AWS resource usage).
- Gemini Enterprise Agent Platform: [IAM Agent Identity](https://docs.cloud.google.com/iam/docs/release-notes#November_23_2026) (GA, agents authenticate to external services and Cloud Run or GKE workloads with their own identity). [Regional and multi-regional endpoints](https://docs.cloud.google.com/iam/docs/release-notes#December_08_2026) are GA (2026-12-08).
- Gemini Enterprise Agent Platform: [GKE](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes-new-features) — Agent Sandbox (GA), Agent Substrate (GA), Agent Identity for GKE (GA), Agent Gateway (Preview, Rapid channel).
- Gemini Enterprise Agent Platform: [CEL policies](https://docs.cloud.google.com/gemini/platform/govern/policies/configure-cel-policies) (Preview, rules check MCP tool call arguments to allow or deny calls; by default, an AI model still checks calls that pass a CEL policy against user intent).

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
| **Cost** | Loop execution consumes 10–100× tokens. Per-task budgets, loop limits, model tiering required |
| **Evaluation** | Task success rate, tool selection accuracy, hallucination rate |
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
- [MCP](https://modelcontextprotocol.io/) · [MCP 2026-07-28 Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) · [A2A](https://github.com/google-a2a/A2A)
- [Kiro](https://kiro.dev/) · [Claude Code](https://github.com/anthropics/claude-code) · [Codex](https://openai.com/codex/)
- Proactive agents: [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [Microsoft Scout](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) · [Microsoft Copilot (Home, Code, Autopilot)](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) · [AWS Quick](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) · [Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [OpenAI DevDay 2026](https://openai.com/devday/2026/) · [Claude Duet](https://claude.com/resources/articles/claude-duet)
