---
title: "Understanding the Cost Structure"
description: "Compares on-demand, reserved, and spot pricing models, plus hidden cost items such as egress, across vendors."
---

> Last reviewed: September 2026

## On-Premises vs. Cloud Cost Structure

Running your own data center incurs costs before you even purchase a server. Server purchase costs, rack space rental, power and cooling costs, network equipment, and the personnel costs to manage all of it arise before you launch a service. This is called **capital expenditure** (CapEx). It is similar to buying a house — you pay a large sum upfront, then continue to bear maintenance costs afterward.

Cloud shifts this structure to **OpEx** (Operational Expenditure). You pay for what you use without buying the hardware yourself. If you prepay a commitment, the committed cost accrues whether or not you use the capacity. It is similar to living in a rental — you move in when you need to, and move out when you don't.

| Item | On-Premises (CapEx) | Cloud (OpEx) |
| --- | --- | --- |
| **Upfront investment** | Purchasing servers and network equipment | Can start without buying hardware |
| **Billing method** | Depreciation after purchase | Usage-based pay-as-you-go |
| **Scaling up** | Purchasing additional equipment (weeks to months) | Instant scaling |
| **Scaling down** | Difficult to dispose of equipment | Instant scale-down, cost savings |
| **Maintenance** | Requires your own staff | Managed by the vendor |

That said, cloud isn't always cheaper. Workloads that run at a constant load 24/7/365 may be more economical on-premises. The cost advantage of cloud is maximized with **elastic usage patterns**.

## Core Pricing Models

| Model | Discount Rate | Commitment | Interruption Risk | Suitable Workloads |
| --- | --- | --- | --- | --- |
| **On-Demand** | None (base price) | — | None | Dev/test, services with unpredictable traffic |
| **Reserved/Committed** | Varies by vendor and commitment type | Typically 1 or 3 years | None (contract-guaranteed) | Stable production, 24/7 operations |
| **Spot/Preemptible** | Varies by vendor | — | **Yes** (vendor can reclaim) | Batch, CI/CD, data analytics |
| **Free Tier** | 100% (within free limits) | — | Billed or stopped once free limits are exceeded | Learning, PoCs, small-scale experiments |

### On-Demand (Pay-As-You-Go)

The most basic pricing method. You pay only for what you use, with no commitment. Because you can start and stop freely, it suits dev/test environments or workloads with unpredictable traffic.

### Reserved/Committed Discounts

Committing usage can earn a lower rate than on-demand. AWS Standard Reserved Instances use 1-year or 3-year terms and discount up to 72% compared with On-Demand. Compute Savings Plans save up to 66%, and EC2 Instance Savings Plans save up to 72%. Azure Reserved VM Instances reduce cost up to 72% compared with pay-as-you-go, and Azure savings plan for compute saves up to 65%. Google Cloud resource-based CUDs use a 1-year or 3-year plan, with up to 70% for memory-optimized machine series and up to 55% for other machine series. OCI Universal Credits have a minimum term of 12 months and apply to eligible IaaS and PaaS usage. Costs accrue during the commitment period regardless of actual usage. It suits stably operated production workloads, and can actually be a loss for workloads with uncertain usage. For commitment strategy and detailed comparisons, see [FinOps](../../governance/finops/).

### Spot/Preemptible Instances

You can use a vendor's idle resources below the on-demand price. AWS Spot Instances are up to 90% off On-Demand, and Azure Spot Virtual Machines up to 90% off pay-as-you-go. Google Cloud Spot VMs offer up to 91% off for many machine types. OCI preemptible capacity costs 50% less than on-demand in all regions. The vendor can reclaim these resources, so they can be interrupted at any time. They suit batch processing, data analytics, and CI/CD builds.

Handling interruptions:

- **Interruption notice** — AWS warns two minutes before it stops or terminates a Spot Instance. Azure gives 30 seconds' notice before evicting a Spot VM. A Google Cloud Spot VM defaults to a 0-second preemption notice, and you can set 120 seconds at creation. The following shutdown period is up to 30 seconds. OCI emits a preemption event two minutes before termination begins. Detect the signal, checkpoint in-progress work, and shut down gracefully.
- **State recovery** — Periodically save job state to external storage (S3, Blob, and so on) as a checkpoint, and resume from the last checkpoint when a new instance starts.
- **Automatic retry** — An Auto Scaling Group or Managed Instance Group automatically replaces interrupted instances. Combined with a job queue (SQS, and so on), failed jobs are automatically reprocessed on another instance.

### Free Tier

Every vendor offers a free usage allowance for new users. It's a structure designed to let users try out the service directly and, once familiar, naturally transition to paid usage. It lets you learn and experiment without cost concerns when first starting out with cloud.

## Comparison by Vendor

| Pricing Model | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **On-demand** | On-Demand | Pay-As-You-Go | On-Demand | Pay-As-You-Go |
| **Committed discount (instance)** | Reserved Instances | Reserved VM Instances | Resource-based CUD | Continuous Consumption Discounts (self-service from 2026-10-19) |
| **Committed discount (flexible)** | Savings Plans | Azure savings plan for compute | Compute flexible CUD | Universal Credits |
| **Spot** | Spot Instances | Spot Virtual Machines | Spot VMs | Preemptible Instances |
| **Automatic discount** | — | — | SUD (Sustained Use) | — |
| **Free egress** | 100GB/month | 100GB/month | Premium default 1 GiB/month; Standard 200 GiB/month | **10TB/month** |
| **Free tier** | Up to $200 credit, Free plan up to 6 months, Always Free | 12-month free amounts + Always Free; $200 credit for 30 days | $300 credit for 90 days + Always Free | $300 credit for 30 days + Always Free |
| **Billing unit** | Per second (60-second minimum) | VMs billed per minute | 1-minute minimum, then per second | VMs per second (1-minute minimum) |

### Key Differences

**Google Cloud's SUD (Sustained Use Discounts)** — Applied automatically from monthly usage with no commitment. The maximum monthly discount is 20% or 30%, depending on the resource and machine type.

**OCI's egress policy** — Always Free resources include 10 TB per month of outbound data. Frequent multi-cloud data movement can create a cost difference.

**OCI Universal Credits** — Annual commitment credits apply to eligible Oracle IaaS and PaaS usage. The minimum term is 12 months. The [Oracle Cloud Universal Credits](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/oracle-cloud-universal-credits-subscriptions.htm) program launched globally in December 2026 and lets eligible customers purchase OCI services (including Oracle AI Database), Fusion Cloud, and selected industry cloud services under one contract.

## Watch Out for Hidden Costs

These are the most commonly overlooked items in cloud costs. Because these costs don't arise on-premises, they warrant particular attention.

### Data Transfer (Egress) Costs

Sending data out of the cloud (egress) is billed beyond the free allowance. Azure, Google Cloud, and OCI document inbound data transfer as free. Egress cost can be substantial for workloads that frequently transfer large volumes externally.

| Vendor | Free Allowance | Rate Beyond That | When Switching to Another Cloud |
| --- | --- | --- | --- |
| AWS | 100GB/month (except China and GovCloud; aggregated across services and Regions) | Varies by Region and tier | Free when moving all data off AWS or off one service (eligibility check) |
| Azure | 100GB/month | Varies by source continent and routing | Free (credit request) |
| Google Cloud | Premium default 1 GiB/month; Standard 200 GiB/month | Varies by tier and destination | Free (submit an Exit Notice) |
| OCI | **10TB/month** | Varies by origin region group | — |

:::note
AWS, Azure, and Google Cloud provide a process that waives egress charges or returns them as credit when moving data to another cloud or on-premises. This does not apply to routine data transfer.
:::

### Multi-Cloud Data Movement — Cost and Latency

The biggest practical barriers when considering multi-cloud are **inter-cloud data transfer costs** and **latency caused by physical distance**.

**Data gravity:** Compute resources inevitably gravitate toward where data has accumulated. Moving large volumes of data to another vendor can increase egress cost.

**Latency when distributing across clouds:** Splitting tiers across clouds — for example, Web (AWS) and DB (OCI) — adds round-trip latency (RTT). Latency on a cross-cloud connection can be higher than inside one region. For services with heavy API call volume, this difference can affect perceived performance.

**Decision criteria for multi-cloud distribution:**

| Question | Yes → | No → |
| --- | --- | --- |
| Is real-time data exchange between clouds frequent? | Keep with the same vendor | Distribution possible |
| Is egress cost 10% or more of the monthly budget? | Reconsider data placement | Keep as-is |
| Would adding 10ms of latency affect the SLA? | Keep with the same vendor/region | Distribution possible |

:::caution
Weigh the benefits of multi-cloud (avoiding vendor lock-in, combining best-of-breed services) against cost/performance constraints. Layers with little data (frontend, static assets) are generally easy to distribute, while layers with a lot of data (DB, analytics) are generally consolidated in one place.
:::

### Storage API Call Costs

Beyond the cost of storing data, costs also arise from the API calls used to read and write it. This is negligible at small scale, but becomes a significant amount for workloads generating millions of API calls.

### Logging/Monitoring Costs

The costs of log collection and storage in monitoring services such as CloudWatch (AWS), Azure Monitor (Azure), and Cloud Logging (Google Cloud) are also easy to overlook. Failing to appropriately configure log retention periods and collection scope can result in unexpected costs.

## Cost Management Tools

Each vendor provides tools for monitoring and optimizing costs.

| Vendor | Cost Dashboard | Pricing Calculator |
| --- | --- | --- |
| AWS | [Cost Explorer](https://aws.amazon.com/ko/aws-cost-management/aws-cost-explorer/) | [Pricing Calculator](https://calculator.aws/) |
| Azure | [Cost Management](https://azure.microsoft.com/ko-kr/products/cost-management/) | [Pricing Calculator](https://azure.microsoft.com/ko-kr/pricing/calculator/) |
| Google Cloud | [Cost Management](https://cloud.google.com/cost-management) | [Pricing Calculator](https://cloud.google.com/products/calculator) |
| OCI | [Cost Analysis](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costanalysisoverview.htm) | [Cost Estimator](https://www.oracle.com/cloud/costestimator.html) |

## Common Mistakes

- **"Cloud only costs what you use"** — There are hidden cost items such as egress, API calls, and log storage. You need to identify the major cost items in advance.
- **"A committed discount is always a good deal"** — Committing for a workload with uncertain usage can actually result in a loss. Commit only after confirming a stable usage pattern.
- **"The free tier is completely free"** — Charges apply automatically once you exceed the free limits. Set up budget alerts and monitor usage.

## Checklist

- [ ] Have you set up budget alerts to be notified when estimated costs are exceeded?
- [ ] Have you simulated your expected monthly cost, including egress, using the vendor's pricing calculator?
- [ ] Have you established a policy to stop dev/test environment resources outside of business hours?

## References

### Standards and Frameworks

- [FinOps Foundation — FinOps Framework](https://www.finops.org/framework/) — Cloud cost management framework
- [FinOps Foundation — FOCUS Specification](https://focus.finops.org/) — Standardization spec for multi-cloud cost data
- [Flexera State of the Cloud Report](https://info.flexera.com/CM-REPORT-State-of-the-Cloud) — Annual report on cloud cost/adoption trends

### AWS

- [AWS Pricing](https://aws.amazon.com/ko/pricing/)
- [AWS Pricing Calculator](https://calculator.aws/)
- [AWS Cost Explorer](https://aws.amazon.com/ko/aws-cost-management/aws-cost-explorer/)
- [AWS Free Tier](https://aws.amazon.com/ko/free/)

### Azure

- [Azure Pricing](https://azure.microsoft.com/ko-kr/pricing/)
- [Azure Pricing Calculator](https://azure.microsoft.com/ko-kr/pricing/calculator/)
- [Azure Cost Management](https://azure.microsoft.com/ko-kr/products/cost-management/)
- [Azure Free Account](https://azure.microsoft.com/ko-kr/pricing/purchase-options/azure-account)

### Google Cloud

- [Google Cloud Pricing](https://cloud.google.com/pricing)
- [Google Cloud Pricing Calculator](https://cloud.google.com/products/calculator)
- [Cost Management](https://cloud.google.com/cost-management)
- [Google Cloud Free Program](https://cloud.google.com/free)

### OCI

- [OCI Pricing](https://www.oracle.com/kr/cloud/pricing/)
- [OCI Cost Estimator](https://www.oracle.com/cloud/costestimator.html)
- [OCI Free Tier](https://www.oracle.com/cloud/free/)
