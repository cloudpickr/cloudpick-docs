---
title: "Getting Started with Cloud Governance"
description: "Explains why cloud governance matters, its core areas, and a reading guide for this section."
---

> Last reviewed: September 2026

## Why Governance

On-premises, buying a server meant submitting a request, getting approval, placing an order, and installing it. This process itself acted as a control — not just anyone could create a server.

In the cloud, one API call creates a resource. This speed is an advantage, but without control, cost spikes, security blind spots, and regulatory violations accumulate quickly. **Governance is the structure that preserves this speed while keeping the organization in control.**

:::caution
Governance is not about "slowing things down." Well-designed governance lets teams move fast and autonomously within guardrails. Moving fast without governance only makes things slower later.
:::

## Core Areas

| Area | Question | What Happens Without It |
| --- | --- | --- |
| **Account/Organization Structure** | Who can create what? | Resource sprawl, untrackable costs → solved with a [landing zone](../../governance/landing-zone/) |
| **[Cost Management (FinOps)](../../governance/finops/)** | How much are we spending, and is it reasonable? | Budget overruns, zombie resources, wasted commitments |
| **[Compliance](../../governance/compliance/)** | Do we meet our industry's regulations? | Audit findings, certification failures, service suspension orders |
| **[Disaster Recovery (DR)](../../governance/dr/)** | How quickly can we recover from an outage? | Prolonged service disruption during a regional outage |
| **[Vendor Lock-in and Exit Strategy](../../governance/exit-strategy/)** | Can you leave when you need to switch vendors? | Loss of negotiating power, exposure to price hikes |

:::note[AI governance is a separate axis]
Generative AI governance addresses hallucinations and prompt injection, and assesses risks such as bias and exposure of personal data. The governance entry point for AI adoption is the [problem framing & governance](../../ai/lifecycle/#1-problem-framing--governance) stage of the [AI system lifecycle](../../ai/lifecycle/); organizational rollout control is covered in the [Agent adoption guide](../../ai/agent-adoption/), and the technical security boundary in [AI security](../../security/ai-security/).
:::

## Where to Start

Trying to build governance perfectly all at once delays adoption. A realistic approach is to expand incrementally in the following order.

1. **Account structure and landing zone** — start with organizational structure, environment separation, and basic guardrails
2. **Cost visibility** — make it visible who is spending how much (tagging policy, dashboards)
3. **Compliance foundation** — verify industry-required certifications, centralize audit logs
4. **DR strategy** — define RPO/RTO per workload, establish a minimal recovery plan
5. **Exit strategy** — build a dependency inventory, secure portability

## Common Mistakes

- **Rolling out every policy at once** — start with the highest-priority guardrails and expand based on feedback from teams.
- **Starting without a cost tagging policy** — teams must backfill tags on existing resources and define how to allocate untagged costs.
- **Treating governance as something that "slows things down"** — moving fast without guardrails accumulates cost spikes, security incidents, and regulatory violations that make things slower later

## Checklist

- [ ] Have you decided on an account/organization structure and environment separation (dev/staging/prod) strategy?
- [ ] Have you defined a cost allocation tagging policy and applied it to all resources?
- [ ] Have you set up centralized audit logging and minimal security guardrails (restricted regions, blocked public access)?

## References

### Frameworks

- [AWS Cloud Adoption Framework](https://aws.amazon.com/cloud-adoption-framework/)
- [Azure Cloud Adoption Framework](https://learn.microsoft.com/azure/cloud-adoption-framework/)
- [Google Cloud Well-Architected Framework — Regulatory, compliance, and privacy needs](https://docs.cloud.google.com/architecture/framework/security/meet-regulatory-compliance-and-privacy-needs)
- [OCI Cloud Adoption Framework — Governance](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/governance.htm)
- [FinOps Foundation](https://www.finops.org/)
