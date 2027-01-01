---
title: "FinOps"
description: "A vendor-by-vendor comparison of the FinOps lifecycle, cost management tools, practical rollout order, and the FOCUS spec."
---

> Last reviewed: October 2026

## What Is FinOps

FinOps is an operating framework in which engineering, finance, and business teams collaborate to increase the business value of technology investments. This guide applies the [FinOps Foundation framework](https://www.finops.org/framework/) to cloud usage.

The three-phase FinOps lifecycle:

| Phase | Description |
| --- | --- |
| **Inform** | Establish cost visibility — understand who is spending what, and how much |
| **Optimize** | Optimize costs — rightsizing, reservations, spot usage, removing unused resources |
| **Operate** | Ongoing operations — budget setting, anomaly detection, governance automation |

:::note
FinOps is not simply about cutting costs. It's an operating model that spends where needed while making the relationship between cost and business value transparent.
:::

### Unit Economics

Tracking "cost per user" or "cost per transaction" is more useful for business decisions than asking "what's the monthly bill?"

| Example metric | Calculation |
| --- | --- |
| Cost per active user | Monthly infrastructure cost / monthly active users (MAU) |
| Cost per transaction | Monthly cost / requests processed per month |
| Infrastructure share of revenue | Monthly infrastructure cost / monthly revenue |

Tracking unit economics lets you verify whether costs scale linearly with traffic growth and evaluate profitability by service.

## Comparing Major CSP Cost Management Tools

| Item | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| Cost analysis | [AWS Cost Explorer](https://aws.amazon.com/aws-cost-management/aws-cost-explorer/) | [Microsoft Cost Management](https://azure.microsoft.com/en-us/products/cost-management) | [Cloud Billing Reports](https://cloud.google.com/billing/docs/reports) | [OCI Cost Analysis](https://docs.oracle.com/iaas/Content/Billing/Concepts/costanalysisoverview.htm) |
| Budgets/alerts | [AWS Budgets](https://aws.amazon.com/aws-cost-management/aws-budgets/) | [Azure Budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | [Budget Alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets) | [OCI Budgets](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/budgetsoverview.htm) |
| Recommendations/advisor | [AWS Cost Optimization Hub](https://aws.amazon.com/aws-cost-management/cost-optimization-hub/) | [Azure Advisor](https://azure.microsoft.com/en-us/products/advisor) | [FinOps hub](https://docs.cloud.google.com/billing/docs/how-to/finops-hub) | [Cloud Advisor](https://docs.oracle.com/en-us/iaas/Content/CloudAdvisor/Concepts/cloudadvisoroverview.htm) |
| Cost allocation | Cost Allocation Tags | Cost Allocation (Tags + Subscriptions) | Projects + Labels + Tags | Cost Tracking Tags + Compartments |

### AI Cost Governance

AI costs depend on the deployment model. Rightsizing and commitments can apply to self-hosted GPUs. For managed LLM APIs, manage model rates, input and output tokens, and the number of agent calls.

| Item | Traditional cloud cost | AI cost |
| --- | --- | --- |
| Billing unit | Hours, GB, request count | Deployment-specific units, such as input/output tokens or GPU-hours |
| Forecast inputs | Resource count, usage, and unit prices | Model rates, prompt length, number of calls, or GPU usage |
| Optimization levers | Rightsizing, reservations, spot, removing unused resources | Model tiering, token budgets, prompt caching, circuit breakers |

**Practical responses:**

- **Per-task token budgets** — set maximum token limits per agent/API call
- **Model tiering** — start by evaluating lightweight models for classification and select models for complex reasoning based on task-level evaluations
- **Prompt caching** — cache recurring system prompts to reduce input token cost
- **Cost tags** — track AI workloads separately with dedicated tags (`ai:true`, `model:classifier`)
- **Per-model cost allocation** — AWS Cost Categories rules can allocate Amazon Bedrock costs to teams by model, model provider, inference type, and feature attributes (December 2026, no additional charge)
- **Platform-native cost controls** — set spending or token budgets per project, model deployment, agent, or hosted agent session and alert or block requests at thresholds, such as [Microsoft Foundry cost controls](https://learn.microsoft.com/azure/foundry/concepts/cost-controls) (Public Preview; preview scope is limited to model tokens for GPT and OpenAI o-series models, excluding third-party models, PTU deployments, and tool/compute charges)

:::note
Cost optimization specific to GPU training/inference infrastructure (capacity reservations, spot, right-sizing, idle reclamation, GPU-hour allocation) is covered in [GPU Infrastructure — Inference Serving, Reliability, and Cost](../../ai/gpu-infra/serving-reliability-cost/#cost-optimization).
:::

### AWS Ops Agent for FinOps [Preview]

[AWS Ops Agent for FinOps](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/) (formerly AWS FinOps Agent; in Preview per the [official documentation](https://docs.aws.amazon.com/finops-agent/latest/userguide/what-is.html)) is the FinOps specialty of [AWS Ops Agent](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/) (formerly AWS DevOps Agent). Configured once at the AWS Organization level from the management account or a delegated administrator account, it investigates cost anomalies across member accounts, answers natural-language cost questions, runs recurring cost reports, and can post task results to Slack or create Jira issues from findings.

Alongside it, [AWS Billing and Cost Management Data Hub](https://aws.amazon.com/about-aws/whats-new/2026/11/data-hub-billing-cost-management-preview/) (Preview) provides a managed data layer with 13 months of hourly, resource-level cost and usage data in the CUR 2.0 schema without requiring a separate cost data pipeline, enabling the FinOps agent to query cost and usage changes by resource or tag directly with SQL (available to the FinOps agent in preview).

| Feature | Description |
| --- | --- |
| Anomaly investigation & Q&A | Investigates cost anomalies from AWS Cost Anomaly Detection events, analyzes root causes, and answers natural-language cost questions |
| Organization-wide setup | Configured once across an entire AWS Organization from the management account or a delegated administrator account |
| Data Hub integration (Preview) | Queries 13 months of hourly, resource-level CUR 2.0 data via SQL to analyze cost changes by resource or tag |
| Delivery & integration | Runs recurring reports, posts results to Slack, creates Jira issues, and integrates with AWS Ops Agent chat |
| Status | Preview (reorganized as AWS Ops Agent for FinOps in 2026-12) |

## Practical Rollout Order

When starting FinOps, it's more important to first establish a minimum baseline for explaining costs than to adopt many tools at once.

| Step | What to do | Output |
| --- | --- | --- |
| 1 | Organize account/subscription/project structure | Cost ownership mapping |
| 2 | Define a tag/label standard | `service`, `env`, `owner`, `cost-center`, etc. |
| 3 | Set budgets and alerts | Monthly budgets, threshold alerts |
| 4 | Optimize the biggest cost items first | Unused resources, oversizing, storage class |
| 5 | Review reservations/commitment discounts | RI, Savings Plans, CUD, etc. |

---

## Inform — Establishing Visibility

Before cutting costs, you must first accurately understand **where and how much is being spent**.

- **Tag/label policy** — tag every resource with team, environment, and cost center to clarify cost attribution.
- **Cost dashboards** — visualize daily/weekly trends using vendor-specific cost analysis tools (AWS Cost Explorer, Azure Cost Management, Google Cloud Billing).
- **Cost alerts** — configure budget threshold alerts and cost anomaly alerts separately. Account for billing data delays when setting alert expectations.
- **Use the FOCUS spec** — in multi-cloud environments, use the FinOps FOCUS standard to unify cost data across vendors.

### Designing Tag/Label Policy

The starting point of FinOps is accurately attributing **who spent what, and how much**. Separation by account/subscription/project alone is often insufficient (for example, when multiple teams' resources share the same account), which is why tags/labels are essential.

### Standard Tag Set

A vendor-neutral, recommended minimum tag set.

| Tag key | Example values | Purpose |
| --- | --- | --- |
| `env` / `environment` | `prod`, `staging`, `dev` | Cost analysis by environment, deployment policy |
| `owner` | `team-payments@company.com` | Identify the responsible party, alert routing |
| `cost-center` | `CC-1001` | Link to accounting systems, chargeback |
| `project` / `workload` | `checkout-api`, `ml-pipeline` | Cost analysis by service unit |
| `service-tier` | `critical`, `standard`, `low` | Linked to SLO/DR policy |
| `data-classification` | `public`, `internal`, `confidential` | Security/audit requirements |
| `compliance` | `pci`, `hipaa` | Identify regulated resources |
| `managed-by` | `terraform`, `manual` | Whether managed via IaC, drift detection |

Organizations may add tags such as `business-unit`, `customer`, or `cost-allocation` depending on their needs.

### Tag Policy Principles

- **Consistent casing and naming** — `env` vs. `Env` vs. `environment` are treated as different keys. Standardize on one.
- **Restrict to an allow-list of values** — free-form input leads to aggregation failures from typos. Fix allowed values like `prod`/`staging`/`dev`.
- **Enforce required tags** — require tags at creation for resources that support tagging and allocate the remaining costs by account or project.
- **Inherit from higher levels** — inheriting tags from the organization/OU/folder/compartment level down to child resources reduces operational overhead.
- **Distinguish technical tags from cost tags** — `app=nginx` is technical, `cost-center=CC-1001` is cost-related. This reduces noise in cost reports.

### Vendor Tag Governance Tools

| Vendor | Tag enforcement/audit | Notes |
| --- | --- | --- |
| AWS | AWS Tag Policies, Resource Groups Tagging API, Cost Allocation Tags | Define tag policies at the Organization level, detect violations with Config Rules |
| Azure | [Azure Policy tag enforcement](https://learn.microsoft.com/azure/azure-resource-manager/management/tag-policies), [Cost allocation rules](https://learn.microsoft.com/azure/cost-management-billing/costs/allocate-costs) | Apply tag policies at the Management Group level, with inheritance policies |
| Google Cloud | [Resource Tags](https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview), [Labels](https://docs.cloud.google.com/resource-manager/docs/creating-managing-labels), [Organization Policy](https://docs.cloud.google.com/organization-policy/scope-policies) | Use Resource Tags for policy and cost allocation, and Labels for cost analysis |
| OCI | Tag Namespaces, Tag Defaults, Cost Tracking Tags | Manage keys via Tag Namespace, auto-tag at the Compartment level via Tag Defaults |

- **AWS** — enforcement and audit tool links: [policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html), [resource group tagging](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/Welcome.html), [cost allocation](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html).
- **OCI** — enforcement and audit tool links: [namespaces](https://docs.oracle.com/en-us/iaas/Content/Tagging/Tasks/managingtagsandtagnamespaces.htm), [defaults](https://docs.oracle.com/en-us/iaas/Content/Tagging/Tasks/managingtagdefaults.htm), [cost tracking](https://docs.oracle.com/en-us/iaas/Content/Tagging/Concepts/taggingoverview.htm).

### Enforcement in the Deployment Pipeline

Tags are easily missed when applied manually. Enforce them by codifying policy.

- **Standardize IaC modules** — enforce required tags as input variables in Terraform modules. Fail at the plan stage if missing.
- **Policy gates** — check whether resource creation supports required tags, then apply AWS SCPs, Azure Policy, Google Cloud Organization Policy, or IaC validation as appropriate.
- **CI/CD validation** — verify tag presence in PRs with `tflint`, `checkov`, or `opa`.
- **Continuous audit** — generate periodic reports via AWS Config, Azure Resource Graph, or Google Cloud Asset Inventory queries.

### Getting-Started Checklist

- [ ] Define a standard tag key set (start with 8–10, expand later)
- [ ] Document allowed tag values (e.g., `env` values limited to `prod`/`staging`/`dev`)
- [ ] Apply inheritance policy at the organization/OU/folder/compartment level
- [ ] Enforce required tags as inputs in IaC modules
- [ ] Check provider-specific billing data requirements, such as activating AWS cost allocation tags
- [ ] Plan to backfill missing tags on existing resources (bulk update script)
- [ ] Generate a monthly tag compliance report
- [ ] Verify tag-based fields in Showback/Chargeback reports

### Showback vs. Chargeback

A model for deciding how to allocate costs internally within an organization, as defined by the [FinOps Foundation's official framework](https://www.finops.org/framework/capabilities/allocation/).

| Model | Description | Suitable organization |
| --- | --- | --- |
| **Showback** | "Shows" cost usage by department/team without moving actual budget | Early-stage FinOps adoption, building cost awareness |
| **Chargeback** | Deducts department usage costs from actual budgets | Mature organizations with department-level P&L |

### Prerequisites for Implementation

Showback/Chargeback requires accurate cost attribution.

- **Standardize tags/labels** — apply `cost-center`, `project`, `owner`, and `env` tags to every resource
- **Separate accounts/subscriptions/projects** — department-level separation provides a clearer cost boundary than tags alone (see [Accounts and Organization Structure](../../about-cloud/accounts-and-organizations/))
- **Shared cost allocation policy** — define how to split shared costs such as networking and security services

### FOCUS Spec

[FOCUS (FinOps Open Cost and Usage Specification)](https://focus.finops.org/) is a multi-cloud cost data standardization spec led by the FinOps Foundation. It unifies the differing cost data formats across vendors into a single schema, enabling consistent cost analysis in multi-cloud environments.

[FOCUS 1.5 was ratified on December 3, 2026](https://focus.finops.org/what-is-focus/). Key changes include:

- The SKU Price dataset (Preview) lists public and negotiated prices for use before purchase.
- Properties in `SkuPriceDetails` support price comparisons by model, token direction, and prompt caching.
- `PrincipalId`, `CredentialId`, and `RequesterDetails` identify who made the request.

For column definitions and vendor export support coverage, refer to the [FOCUS spec](https://focus.finops.org/docs/specification/v1-5/) and each CSP's export documentation.

| Vendor | FOCUS support status |
| --- | --- |
| AWS | [Data Exports — FOCUS 1.2 with AWS columns](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-focus-1-2-aws-columns.html) (a separate export from CUR 2.0) |
| Azure | [Cost Management FOCUS export](https://learn.microsoft.com/en-us/azure/cost-management-billing/dataset-schema/cost-usage-details-focus) (1.0 and 1.2 Preview) |
| Google Cloud | [BigQuery FOCUS cost export](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables/focus-export) (Preview, read-only linked dataset) |
| OCI | [Cost Report (FOCUS supported)](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costusagereportsoverview.htm) |

---

## Optimize — Optimization

### Common Cost Optimization Items

- **Compute rightsizing** — scale down or terminate VMs with low CPU/memory utilization.
- **Scheduling** — automatically stop development/test environments outside business hours.
- **Storage lifecycle** — move old logs and backups to cheaper storage classes.
- **Egress cost** — review inter-region and inter-cloud data transfer paths.
- **VPC networking cost** — review hidden costs like NAT Gateway and cross-AZ traffic.
- **Commitment discounts** — apply reservations/commitments to stable baseline workloads.

:::caution
Cost optimization should proceed without compromising security, availability, or performance. In particular, cutting backup retention periods or DR configuration based on cost alone can lead to greater losses during an actual incident.
:::

### VPC Networking Cost Pitfalls

VPC-related costs are often hidden, making unexpected bills easy to incur.

| Cost item | Description | Response |
| --- | --- | --- |
| **NAT Gateway** | Hourly charge plus a per-GB processing charge | Bypass NAT with VPC endpoints for supported services |
| **Cross-AZ traffic** | Inter-AZ transfer charges depend on the service and path | Use AZ-aware routing where it meets availability requirements |
| **VPC Endpoint vs. internet routing** | Accessing S3 and similar services via NAT Gateway incurs processing costs | Gateway Endpoints (S3, DynamoDB) are free |
| **Transit Gateway** | Hourly cost + per-GB data processing cost | Compare against VPC peering (billed for data transfer only) |

**Vendor differences:**

- **AWS** — [NAT Gateway pricing](https://aws.amazon.com/vpc/pricing/) varies by Region. The AWS US East (Ohio) example is $0.045 per hour and $0.045 per GB processed.
- **Google Cloud** — [VM-to-VM transfers](https://cloud.google.com/vpc/network-pricing) using internal IPs are free within a zone. Transfers to another zone in the same region cost $0.01/GiB. Internet transfer pricing can apply depending on the path.
- **Azure** — [VNet peering](https://azure.microsoft.com/pricing/details/virtual-network/) charges for both inbound and outbound data transfers.

> The figures above reflect pricing at the time of writing and are subject to change. Check each vendor's official pricing page for the latest rates.

Related: [VPC and Subnets](../../networking/vpc-subnet/)

### Commitment Discount Strategy

Commitment terms and discounts vary by provider, offering, and usage conditions. Low utilization reduces the savings.

### Types of Commitment Offerings

| Type | Characteristics | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- | --- |
| **Instance or capacity reservation** | Rate discounts and capacity guarantees vary by offering | Reserved Instances / On-Demand Capacity Reservations | Azure Reservations / On-demand Capacity Reservation | Resource-based CUD / on-demand reservation | Capacity Reservations (capacity guarantee) |
| **Spend commitment** | Commit to spend, with coverage that varies by offering | Savings Plans | Azure savings plan for compute | Compute flexible CUD | Universal Credits (annual credits) |
| **Automatic discount** | Automatic discount based on usage, no commitment | — | — | SUD (Sustained Use Discount) | — |
| **Spot/Preemptible** | Use interruptible capacity at a discount | Spot Instances | Spot VMs | Spot VMs / Preemptible VMs | Preemptible Instances (50% below on-demand) |

In Google Cloud, when creating a Compute Engine on-demand reservation in the Google Cloud console, you can [purchase and attach a matching hardware resource-based CUD](https://docs.cloud.google.com/compute/docs/committed-use-discounts/purchase-commitments-with-reservations) sized to the reserved resource counts and types (GA, 2026-11-25, [release notes](https://docs.cloud.google.com/compute/docs/release-notes)).

### Application Strategy

- **70/30 principle** — commit 70% of stable baseline workload while keeping 30% on-demand for flexibility
- **Staged commitment** — start with a 1-year term instead of 3 years to validate usage patterns first
- **Use Spot** — move interruption-tolerant workloads (batch, CI, dev environments) to Spot
- **Periodic reevaluation** — check commitment utilization every quarter

:::note
**A commitment is a financial decision about confirmed usage.** Apply it only to workloads with certain usage. Committing beyond actual usage nets you the discount but costs you flexibility.
:::

## Operate — Operations

### Cost Anomaly Detection

A capability that uses machine learning to automatically detect abnormal cost increases without continuous human monitoring.

| Vendor | Service |
| --- | --- |
| AWS | [AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html) · [Prioritize timeliness](https://docs.aws.amazon.com/cost-management/latest/userguide/cost-data-delivery.html) (95% of a typical customer’s costs appear in detection within 24 hours of usage and in CUR/FOCUS exports within 14 hours) |
| Azure | [Microsoft Cost Management — Anomaly Detection](https://learn.microsoft.com/azure/cost-management-billing/understand/analyze-unexpected-charges) |
| Google Cloud | [Cloud Billing Cost Anomaly Detection](https://docs.cloud.google.com/billing/docs/how-to/manage-anomalies) |
| OCI | [OCI Cost Anomaly Detection](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costanomalydetectionoverview.htm) |

### What to Check on Detection

- Was this an intentional traffic increase (marketing, an event)?
- Was a resource left running by mistake (a large test instance, an unused NAT Gateway)?
- Is autoscaling misbehaving (not scaling back down after an event)?
- Is malicious usage from a security incident involved (crypto mining, external attack)?

## Common Mistakes

- **Creating resources without tags** — sharing accounts or projects across teams makes allocation by team or service harder.
- **Skipping budget alerts** — teams can miss the chance to respond when spend crosses a threshold.
- **Over-purchasing commitments** — buying large commitments without sufficiently analyzing usage patterns wastes the unused portion and loses flexibility.

## Checklist

- [ ] Are tag policies (env, owner, cost-center) applied to all resources?
- [ ] Have budget alerts been set (at 50%, 80%, 100% thresholds)?
- [ ] Are monthly cost reviews conducted regularly?
- [ ] Are unused resources (stopped VMs, unattached disks, empty load balancers) being cleaned up?

## References

### Frameworks

- [FinOps Foundation](https://www.finops.org/)
- [FOCUS spec](https://focus.finops.org/)

### AWS

- [AWS Cost Management documentation](https://docs.aws.amazon.com/cost-management/latest/userguide/what-is-costmanagement.html)
- [AWS Ops Agent for FinOps documentation (Preview)](https://docs.aws.amazon.com/finops-agent/latest/userguide/what-is.html)
- [AWS Billing and Cost Management Data Hub announcement (Preview)](https://aws.amazon.com/about-aws/whats-new/2026/11/data-hub-billing-cost-management-preview/)

### Azure

- [Microsoft Cost Management documentation](https://learn.microsoft.com/en-us/azure/cost-management-billing/)
- [Microsoft Foundry cost controls overview (Public Preview)](https://learn.microsoft.com/azure/foundry/concepts/cost-controls)

### Google Cloud

- [Cloud Billing documentation](https://docs.cloud.google.com/billing/docs)
- [Compute Engine: purchase a commitment while creating a reservation](https://docs.cloud.google.com/compute/docs/committed-use-discounts/purchase-commitments-with-reservations)

### OCI

- [OCI Billing documentation](https://docs.oracle.com/en-us/iaas/Content/Billing/home.htm)
