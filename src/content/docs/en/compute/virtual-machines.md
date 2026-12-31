---
title: "Virtual Machines"
description: "Compares general-purpose, Arm, and GPU virtual machine products and images (OS templates) across vendors."
---

> Last reviewed: December 2026

## Overview

To run servers in your own datacenter, you have to purchase hardware, install it, configure the OS, and set up networking yourself. Equipment procurement takes weeks, and changing specifications requires physical replacement.

A **virtual machine** (VM) replaces this process with software. You can create a server with your desired specifications in minutes and delete it immediately when no longer needed. It is the most fundamental cloud service that solved the flexibility problem of physical servers.

However, with VMs users must still manage OS patching, security configuration, and failure recovery themselves. To reduce this management burden, higher-level abstractions like containers and serverless emerged.

## Product comparison

### General-purpose VM

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | EC2 (M/C/R instances: latest M8/M9g, C8/C9g, R8/R9g, etc.) | Widest variety of instance types. Per-second billing |
| Azure | Virtual Machines (D/F/E series: latest v7/v6, etc.) | Strength in Windows workloads (license savings with Azure Hybrid Benefit) |
| Google Cloud | Compute Engine (N/C/E/M machine series: latest N4/N4D, C4/C4D, M4, etc.) | Custom Machine Type (freely configure CPU/memory ratio) |
| OCI | OCI Compute (Standard4/Standard3, E6/E5, Ampere A4/A2/A1, etc.) | Flexible Shape allows freely combining CPU/memory. Ampere A1 free tier |

### Arm-based VM

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | EC2 Graviton (latest m9g/c9g/r9g, m8g, t9g (burstable, GA), t4g, etc.) | In-house designed Arm processors (latest Graviton5; earlier Graviton4/3/2 still offered). Better price-performance than x86. Graviton5 I9g/I9ge/X9g/X9gd are GA. C9gn (based on Nitro v7) and X9gdz are in preview. |
| Azure | Cobalt 200 VMs (Dpsv7/Epsv7, etc., GA) / Cobalt 100 (Dpsv6, etc.) / Dpsv5 series | Based on in-house Cobalt 200/100 and Ampere Altra. Cobalt 200 is available in select regions, with expansion planned by the end of 2026. |
| Google Cloud | Axion (C4A, N4A) / Tau T2A | In-house designed Axion and Arm-based general purpose |
| OCI | Ampere A4 / A2 / A1 Compute | Based on AmpereOne M (A4), AmpereOne (A2), and Ampere Altra (A1). Ampere A1 free tier available |

### GPU / AI accelerators

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | P7 (GA, through EC2 Capacity Blocks for ML), P6 (P6-B200/B300, P6e-GB200/GB300), P5/P5en, G7/G7e, G6/G6e, G5, Inf2, Trn1/Trn2, Trn3 (GA) | NVIDIA (Rubin, GB300/GB200, B300/B200, H200/H100, RTX PRO 4500/6000 Blackwell, L40S/L4) + in-house chips (Inferentia, Trainium). G7 is the first major cloud offering of RTX PRO 4500 Blackwell |
| Azure | ND (GB300-v6, GB200-v6, H200 v5, H100 v5, MI300X v5, etc.), NC (RTX PRO 6000 BSE v6, H100 v5, etc.), NV series | NVIDIA (GB300, GB200, H200, H100, A100, RTX PRO 6000 Blackwell) and AMD Instinct MI300X |
| Google Cloud | A5X, A4X Max/A4X, A4, A3 (Ultra, etc.), A2, G4, G2 series + TPU (v5p/v6e/Ironwood) | NVIDIA (Vera Rubin, GB300/GB200, B200, H200/H100, RTX PRO 6000 Blackwell, L4) + in-house TPU (7th-generation Ironwood/TPU7x is GA, with 8th-generation TPU 8t/8i families coming soon) |
| OCI | GPU Instances (GB300, GB200, B300, B200, H200, H100, RTX PRO 6000 Blackwell, L40S, A100, A10 / AMD MI355X, MI300X) | NVIDIA and AMD Instinct GPUs. Bare Metal option available |

:::note
To combine multiple GPU instances into one cluster for large-scale training/inference, you need to design the network, placement, distributed training, and capacity. See the [GPU Infrastructure](../../ai/gpu-infra/workload-and-architecture/) document set.
:::

### Images (OS templates)

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | AMI (Amazon Machine Image) | 3rd-party images available on Marketplace. [Allowed AMIs](https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-allowed-ami-org/) supports allowlisting by organization or OU using organization path stamping (Dec 2026; not backfilled for AMIs created before enabling) |
| Azure | VM Image / Azure Compute Gallery | |
| Google Cloud | Image / Image Family | |
| OCI | Custom Image / Platform Image | 3rd-party images available on Marketplace |

:::note
VMs are the **compute service with the greatest management burden**. You have to handle OS patching, security configuration, and high-availability setup yourself. If you want to reduce operational burden, consider a managed container service or serverless.
:::

## Key differences

- **AWS** — Has the widest variety of instance types, and its in-house Arm processor (Graviton) enables cost savings.
- **Azure** — Hybrid Benefit lets you leverage existing Windows licenses to reduce cost.
- **Google Cloud** — Offers Custom Machine Type for freely combining CPU and memory.
- **OCI** — Flexible Shape lets you freely combine CPU/memory, and offers an Ampere A1 free tier.

## What to choose when

| In this situation | Choose this |
| --- | --- |
| Windows workload + leveraging an existing license | Azure VM (Hybrid Benefit) |
| You need the widest selection of instance types | AWS EC2 |
| You want to flexibly combine CPU and memory | Google Cloud Compute Engine (Custom Machine Type) or OCI (Flexible Shape) |
| Your goal is Arm-based cost savings | AWS EC2 Graviton |
| You want to use an Arm VM on the free tier | OCI Ampere A1 |
| You need GPU/AI accelerators + in-house chips (Inferentia, Trainium) | AWS EC2 (P7/P6/P5, Inf2, Trn1/Trn2/Trn3) |
| You need a bare metal server | OCI Bare Metal, AWS Bare Metal, or Google Cloud C4D bare metal (GA). Local SSD `*-lssd-metal` machine types and support for up to 10 NICs per instance are GA as of 2026-12-15. A bare metal instance requires a dedicated host server. |

## Purchasing options (pricing models)

For the same VM, price can vary greatly depending on the commitment model.

| Option | Description | Discount rate | Risk |
| --- | --- | --- | --- |
| **On-Demand (Pay-As-You-Go)** | Billed by the second/hour based on usage | 0% (baseline) | None |
| **Reserved** | 1- or 3-year commitment | Up to 72% | Charged even if unused |
| **Savings Plans / Savings Plan / CUD** | Commit to a spending amount per hour | Up to 72% (Azure up to 65%) | Flexible, but requires a usage commitment |
| **Spot / Preemptible** | Use spare capacity at a low price | Up to 90% | Can be reclaimed at any time |
| **Reserved Capacity** | Reserve capacity in a specific AZ/zone | — | Guarantees capacity availability |

### Purchasing options comparison

| Vendor | On-demand | Long-term commitment | Spot |
| --- | --- | --- | --- |
| AWS | On-Demand | Reserved Instance + Savings Plans | Spot Instance |
| Azure | Pay-As-You-Go | Reserved VM Instance + Savings Plan | Spot VM |
| Google Cloud | On-Demand | Committed Use Discount (CUD). When creating an on-demand reservation in the Google Cloud console, you can purchase and attach a hardware resource-based commitment matching the reserved resources (GA). | Preemptible / Spot VM |
| OCI | Pay-As-You-Go | Monthly Flex / Annual Flex / Universal Credits | Preemptible Instance |

> The figures above are as of the time this document was written and are subject to change. Check each vendor's official pricing page for the latest prices.

:::note
For details on cost structure, see [Understanding the Pricing Model](../../about-cloud/pricing-model/).
:::

## Placement groups and dedicated hosts

You can physically control VM placement to meet high-performance/compliance requirements.

| Feature | Description | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- | --- |
| **Same-rack placement** | Low-latency communication (HPC, distributed DBs) | Placement Group (Cluster) | Proximity Placement Group | Compact Placement | Cluster Network |
| **Spread placement** | Eliminate a single point of failure | Placement Group (Spread) | Availability Set | Spread Placement | Fault Domain |
| **Dedicated physical server** | Licensing/compliance | Dedicated Host | Dedicated Host | Sole-tenant Node | Dedicated VM Host |

## Common mistakes

- **Running everything on-demand and then complaining about cost** — For stable, predictable workloads, Reserved Instances or Savings Plans can save up to 72%. Analyze your usage pattern.
- **Choosing an instance type once and never revisiting it** — Vendors continuously release new generations. You can get higher performance for the same cost, so review regularly.
- **Manual configuration every time, without a golden image** — Repeating package installs and configuration every time you create an instance breaks consistency and wastes time. Manage AMIs/images through a build pipeline.

## Checklist

- [ ] Have you chosen an instance family that fits the workload's characteristics (CPU/memory/GPU)?
- [ ] Have you applied Reserved Instances or Savings Plans to stable, steady-state workloads?
- [ ] Is OS patching and security update automation (SSM, Azure Update Manager, etc.) configured?

## References

### AWS

- [Amazon EC2 documentation](https://docs.aws.amazon.com/ko_kr/ec2/)
- [Amazon EC2 instance types](https://docs.aws.amazon.com/ko_kr/ec2/latest/instancetypes/)

### Azure

- [Azure Virtual Machines documentation](https://learn.microsoft.com/ko-kr/azure/virtual-machines/)
- [Azure VM sizes](https://learn.microsoft.com/ko-kr/azure/virtual-machines/sizes/)

### Google Cloud

- [Google Compute Engine documentation](https://cloud.google.com/compute/docs)
- [Google Compute Engine machine types](https://cloud.google.com/compute/docs/machine-types)

### OCI

- [OCI Compute documentation](https://docs.oracle.com/en-us/iaas/Content/Compute/home.htm)
- [OCI Compute Shapes](https://docs.oracle.com/en-us/iaas/Content/Compute/References/computeshapes.htm)
