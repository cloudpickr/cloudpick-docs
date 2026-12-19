---
title: "Technical Support and Advisors"
description: "Compares CSP technical support plans, MSP partner roles, advisor services, and response time SLAs across vendors."
---

> Last reviewed: September 2026

## Overview

When operating in the cloud, you may need vendor technical support for incidents, architecture questions, or cost optimization advice. Support generally comes through two paths: **direct CSP (cloud vendor) support** and **MSP (partner) support**.

## CSP support plans

All vendors offer paid plans in addition to free basic support, and response time, support scope, and dedicated staff (TAM) assignment vary by plan.

| Vendor | Plan tiers | Notes |
| --- | --- | --- |
| AWS | Basic → Business Support+ → Enterprise Support → Unified Operations | [Legacy Developer, Business, and Enterprise On-Ramp discontinued January 1, 2027](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html) |
| Azure | Basic → Developer → Standard → Professional Direct → Unified Enterprise | Unified Enterprise covers Microsoft 365 and Dynamics 365 |
| Google Cloud | Basic → Standard → Enhanced → Premium | |
| OCI | Free Tier (community) → Paid account (Oracle Cloud Support included) | Dedicated support via separate Customer Success Services contract |

If you run production workloads, a paid plan is recommended. Response times during incidents differ significantly, and you also gain access to architecture reviews and cost optimization advice.

### TAM (Technical Account Manager)

Higher-tier plans assign a dedicated Technical Account Manager (TAM). A TAM's role goes beyond simple incident response — they continuously support the organization's overall cloud operations.

**What a TAM does:**

- Regular architecture reviews and improvement recommendations
- Cost optimization analysis and commitment strategy advice
- Internal escalation and priority response during incidents
- Sharing the vendor's internal roadmap and supporting adoption of new services
- Operational maturity assessments and Well-Architected reviews

| Vendor | Plan with TAM | Title |
| --- | --- | --- |
| AWS | Enterprise Support / Unified Operations | Technical Account Manager |
| Azure | Unified Enterprise | Customer Success Account Manager (CSAM) |
| Google Cloud | Premium | Technical Account Manager |
| OCI | Customer Success Services (separate contract) | Technical Account Manager (TAM) |

:::note
A TAM serves as a channel into the vendor's internal organization. For large-scale adoption or entry into regulated markets, having a TAM enables faster access to the vendor's internal resources (security team, compliance team, service team).
:::

### Response time SLA

The biggest difference between paid plans is the response time during incidents.

| Severity | Description | AWS Enterprise Support | Azure Professional Direct | Google Cloud Enhanced | OCI Cloud Support (paid accounts) |
| --- | --- | --- | --- | --- | --- |
| **Critical** | Production down | < 15 min (business-critical) / < 1 hour (production) | < 1 hour (Sev A) | Within 1 hour (P1) | Within 15 min (Sev 1, 24x7) |
| **Urgent** | Partial production impact | < 4 hours | < 2 hours (Sev B) | Within 4 hours (P2) | Within 2 hours (Sev 2, business hours) |
| **Normal** | Non-production impact | < 12 hours | < 4 business hours (Sev C) | Within 8 hours (P3) | Within 3 hours (Sev 3, business hours) |
| **Low** | General questions | < 24 hours | — (3-tier scale) | Within 8 hours (P4) | Within 8 hours (Sev 4, business hours) |

:::note
Table values are official vendor initial response targets (including reasonable-effort targets) and may vary by plan or contract. Top-tier plans provide faster responses (e.g., AWS Unified Operations < 5 min, Azure Unified Enterprise Sev 1 < 15 min, Google Cloud Premium P1 15 min).
:::

## Advisor / recommendation services

Each vendor offers a service that automatically analyzes your environment and recommends cost savings, security improvements, and performance optimizations.

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | Trusted Advisor | Checks cost optimization, performance, security, fault tolerance, service limits, and operational excellence. Full checks require Business Support+ or higher |
| Azure | Azure Advisor | Recommendations for cost, security, reliability, operational excellence, and performance. Available on all plans |
| Google Cloud | Recommender / Active Assist | Recommendations for cost, security, performance, reliability, manageability, and sustainability. Mostly free (some premium features and BigQuery export have separate requirements) |
| OCI | Cloud Advisor | Recommendations for cost optimization, security, performance, and availability. Available on all tenancies |

Checking these services regularly and applying their recommendations can improve both cost and security.

:::caution
Some recommendations are only fully exposed on paid support plans. For example, AWS Trusted Advisor provides only core checks on the Basic plan, while full checks (such as cost optimization) are enabled only on Business Support+ or higher.
:::

## MSP (Managed Service Provider) partners

### CSP vs. MSP role differences

| Item | CSP (direct from vendor) | MSP (partner) |
| --- | --- | --- |
| **Role** | Provides infrastructure + technical support | Operates the customer's environment on their behalf + consulting |
| **Support scope** | Limited to vendor services | Covers architecture design, operations, cost optimization, migration, and more |
| **Cost** | Support plan fee (usage-based) | See below |

### MSP cost structure

MSPs generally **do not charge an additional margin on cloud usage fees**. The CSP provides the partner with a reseller discount (base discount), and the MSP earns revenue from that discount. So from the customer's perspective, paying through an MSP typically costs the same as or similar to paying the CSP directly.

Cases where additional costs arise:

- **Managed operations services** — Operations on behalf of the customer such as 24/7 monitoring, incident response, and patch management
- **Consulting** — Architecture design, migration planning, cost optimization projects
- **Security monitoring** — SOC operations, incident response

### What you can gain additionally through an MSP

- Unified multicloud management (a single point of contact for AWS + Azure, etc.)
- Local invoicing and local-currency payment
- Cost reporting and FinOps consulting
- Support for country-specific certifications and regulations (see country guides)

## Community support

Even without a paid plan, you can get answers to technical questions through the community. Other users or vendor employees respond, and this is useful for general usage questions or troubleshooting. However, response time is not guaranteed, so it is not suitable for production incident response.

| Vendor | Community | Notes |
| --- | --- | --- |
| AWS | [re:Post](https://repost.aws/) | Q&A community. Prioritized responses and support case escalation for paid support plans |
| AWS | [re:Post Knowledge Center](https://repost.aws/knowledge-center) | Collection of frequently asked questions |
| Azure | [Microsoft Q&A](https://learn.microsoft.com/answers/) | Product-specific Q&A |
| Azure | [Tech Community](https://techcommunity.microsoft.com/) | Blogs, forums, events |
| Google Cloud | [Google Developer Forums (Google Cloud)](https://discuss.google.dev/) | Official developer discussion forum |
| Google Cloud | [Stack Overflow (google-cloud tag)](https://stackoverflow.com/questions/tagged/google-cloud-platform) | Development-related Q&A |
| OCI | [Cloud Customer Connect](https://community.oracle.com/customerconnect/) | Official Oracle community forum |

:::note
The list above only highlights representative communities. Many other vendor-specific, topic-specific, and regional communities also exist.
:::

## Common mistakes

- **"A free plan is enough for incident response"** — The Basic plan has no response time SLA. You could wait days for a production incident.
- **"A support plan alone solves every problem"** — CSP support is limited to that vendor's own services. Architecture design or operations on your behalf falls under MSP territory.
- **"Community answers can be used for production incident response"** — The community does not guarantee response time. Production environments need a paid support plan.

## Checklist

- [ ] Have you defined target response times by incident severity for production workloads, and selected a support plan that matches them?
- [ ] Do you have a process to regularly review recommendations from advisor services (Trusted Advisor, Azure Advisor, etc.)?
- [ ] Have you evaluated whether you need an MSP (operations on your behalf, unified multicloud management, local-currency payment, etc.)?

## Related Documents

- [Well-Architected Framework](../../about-cloud/well-architected/) — operational excellence and reliability pillars and support structures
- [Getting Started with Cloud](../../about-cloud/getting-started/) — operational readiness for initial adoption
- [FinOps](../../governance/finops/) — including support plan and MSP costs in cost governance
- [Monitoring](../../devops/monitoring/) — linking incident response and support escalation

## References

### AWS

- [AWS Support Plans](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html)
- [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [AWS Partner Program](https://aws.amazon.com/partners/)

### Azure

- [Azure Support Plans](https://azure.microsoft.com/support/plans/)
- [Azure Advisor](https://learn.microsoft.com/azure/advisor/)
- [Azure Partners](https://partner.microsoft.com/)

### Google Cloud

- [Google Cloud Support](https://docs.cloud.google.com/support/docs)
- [Recommender](https://docs.cloud.google.com/recommender/docs)
- [Google Cloud Partners](https://cloud.google.com/find-a-partner/)

### OCI

- [OCI Support](https://www.oracle.com/support/)
- [OCI Cloud Advisor](https://docs.oracle.com/en-us/iaas/Content/CloudAdvisor/Concepts/cloudadvisoroverview.htm)
- [OCI Partners](https://www.oracle.com/partner/)
