---
title: LLM Licensing and Cost Management
description: FM provider license tiers (Seat/API), 3P reserved capacity, and cost management tools and patterns.
---

> Last reviewed: September 2026

## Seat Plans vs API Tiers

:::note[Prerequisites and related documents]
For foundation model and platform basics, see [Getting Started with AI](../../ai/getting-started/); for where to consume the same FM (1P direct vs 3P via cloud), see the [LLM Channel Selection Guide](../../ai/1p-vs-3p/) first. This document focuses on FM license tiers and cost management.
:::

Seat (per-user) and API (per-token) are separate billing models. Most enterprises use both.

### OpenAI — Seat Plans

| Plan | Price | Audience | Difference from Business |
| --- | --- | --- | --- |
| **Business** (formerly Team) — Standard seat | $25/seat/mo ($20 billed annually) | 1–200 seats | — |
| **Business** — Premium seat | $125/seat/mo ($100 billed annually) | High-usage users | More usage than Standard, no 5-hour usage limit; seat types can be mixed within one workspace |
| **Enterprise** | Custom pricing (contact sales) | Large orgs | SCIM, RBAC, EKM, Compliance API, data residency, SLA |

**When to upgrade Business → Enterprise:**
- More than 200 seats, or when SCIM, RBAC, EKM, or data residency is required
- HIPAA-covered data: ChatGPT for Enterprise with Regulated Workspace and a BAA are required, and Business has no BAA
- Org-wide governance (role-based access control)

### OpenAI — API Tiers

API usage tiers auto-upgrade based on cumulative credit purchases. ([Official Rate Limits](https://developers.openai.com/api/docs/guides/rate-limits))

| Tier | Condition | Monthly Limit | RPM/TPM Level |
| --- | --- | --- | --- |
| Free | Allowed region | $100/mo | Low |
| Build | $5 credit purchase | $500/mo | Medium |
| Launch | $100 credit purchase | $5,000/mo | High |
| Grow | $500 credit purchase | $200,000/mo | Maximum |

:::note
For exact per-model RPM/TPM limits, check Settings > Organization > Limits, as the Rate Limits document describes.
:::

### Anthropic — Seat Plans

| Plan | Price | Audience | Difference from Team |
| --- | --- | --- | --- |
| **Team Standard** | $25/seat/mo, $20 billed annually ([official pricing](https://claude.com/pricing)) | Small teams (2–150 seats) | — |
| **Team Premium** | $125/seat/mo, $100 billed annually ([official pricing](https://claude.com/pricing)) | High-usage teams | 5x the usage of Standard |
| **Enterprise** | $20/seat/mo billed annually, 20-seat minimum, API usage separate ([official info](https://claude.com/pricing)) | Large orgs | SCIM, audit logs, Compliance API, CMEK for eligible organizations, HIPAA-ready, org-level spend limits |

**When to upgrade Team → Enterprise:**
- When a HIPAA-ready offering is required
- SCIM-based user provisioning
- Audit logs + Compliance API
- Direct management of encryption keys (CMEK)

### Anthropic — API Tiers

| Tier | Level | Notes |
| --- | --- | --- |
| **Start** | Entry | Monthly spend cap $500 |
| **Build** | Dev/Test | Monthly spend cap $1,000 |
| **Scale** | Production | Monthly spend cap $200,000. Above that, contact sales. The Custom tier has no monthly spend cap |

Official Rate Limits: [platform.claude.com/docs/en/api/rate-limits](https://platform.claude.com/docs/en/api/rate-limits)

---

## 3P Reserved Capacity

| Vendor | Method | When to Use |
| --- | --- | --- |
| **Azure PTU** (Provisioned Throughput Unit) | Hourly billing or a 1-month or 1-year reservation, guaranteed throughput | When steady traffic and guaranteed throughput are required |
| **Bedrock Provisioned Throughput** | Reserved model units (no commitment, 1 month, 6 months) | Throughput for high-volume steady workloads |
| **Bedrock On-demand** | Per-token billing, no reservation | Burst/experimental/irregular workloads |

:::note
Reserved capacity (PTU, Provisioned) incurs cost even when idle. Gemini platform Provisioned Throughput has 1-week, 1-month, 3-month, and 1-year terms. OCI Generative AI dedicated mode uses a Dedicated AI Cluster. Check vendor pricing pages for exact prices and break-even points.
:::

---

## Cost and Usage Management

### Tools by Channel

| Channel | Cost Tracking | Budget/Alerts | Team Allocation |
| --- | --- | --- | --- |
| **OpenAI** | Analytics Usage | Monthly spend limits per organization, project, and API key | Projects + API Keys |
| **Anthropic** | Claude Console Usage and Cost | Monthly workspace spend limits | Workspaces |
| **Azure Foundry** | Microsoft Cost Management | Azure Budgets + alerts | `project` tag (models sold by Azure, Preview) |
| **Bedrock** | AWS Cost Explorer + CUR 2.0 | AWS Budgets + Cost Anomaly Detection | Application inference profiles (InvokeModel and Converse) + cost allocation tags |

### Enterprise Cost Management Patterns

| Pattern | Description |
| --- | --- |
| **Showback** | Visualize team usage without actual chargeback. Awareness building |
| **Chargeback** | Deduct from team budgets. Effective at preventing agent cost runaway |
| **Model Routing** | Simple tasks → lightweight model; complex tasks → frontier model |
| **Token Budgets** | Daily/monthly token caps per project/team/user |
| **AI Gateway** | LiteLLM virtual keys and the Portkey Model Catalog control budgets and model access |

:::note
The table above focuses on organization-level **billing models and procurement governance** (who spends how much, and how it is allocated/charged). For runtime controls that enforce per-request budgets (budget guardrails) and switch models on failure (fallback), see [LLMOps](../../ai/llmops/); for per-model inference unit-cost reduction (prompt caching, batch, model routing), see [AI Platforms and Model Comparison — Inference Cost Optimization](../../ai/ai-ml/#inference-cost-optimization).
:::

---

## Related Documents

- [LLM Channel Selection Guide](../../ai/1p-vs-3p/) — Channel patterns, Seat vs API
- [AI Platforms and Model Comparison](../../ai/ai-ml/) — Model catalog, inference cost optimization
- [LLMOps](../../ai/llmops/) — Runtime cost operations (budget guardrails, fallback, cost per request)
- [FinOps](../../governance/finops/) — Cloud cost governance
- [Agent Adoption Guide](../../ai/agent-adoption/) — Agent cost management

## References

Seat/API pricing, minimum seats, and tier limits change frequently. Verify against the official pages below.

### Model Providers

- [OpenAI Business/Enterprise Pricing](https://openai.com/business/pricing/)
- [OpenAI API Pricing](https://openai.com/business/pricing/#api)
- [Anthropic (Claude) Plans](https://claude.com/pricing)
- [Anthropic API Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Upstage Console](https://console.upstage.ai/)

### Cloud Channels

- [Amazon Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/)
- [Azure OpenAI Pricing](https://azure.microsoft.com/en-us/pricing/details/azure-openai/)
- [Gemini platform pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)
- [OCI Enterprise AI cost estimator](https://www.oracle.com/artificial-intelligence/enterprise-ai/cost-estimator/)
