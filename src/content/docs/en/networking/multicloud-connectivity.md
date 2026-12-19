---
title: "Multicloud Network Architecture"
description: "Explains transit architectures such as Hub-and-Spoke, Cross-Cloud Interconnect, egress cost optimization, and multicloud DNS integration strategy."
---

> Last reviewed: September 2026

:::note[Prerequisites and related documents]
For an overview of connectivity methods and CIDR design, read [Multicloud Network Design Fundamentals](../../networking/multicloud-networking/) first. Building on that, this document focuses on advanced design such as hub-and-spoke and transit architectures, Cross-Cloud Interconnect, and egress cost optimization.
:::

## Overview

When workloads are spread across multiple clouds, simple 1:1 connections quickly become complex to manage, cost, and secure. This document covers transit architectures that connect many clouds, accounts, and regions at scale, along with the egress cost and DNS integration strategies they entail.

## Transit Architecture Patterns

### Hub-and-Spoke

A pattern that places a central hub and connects each cloud as a spoke.

```mermaid
flowchart TD
    Hub[Hub VPC · Transit] --> AWS[AWS Spoke]
    Hub --> Azure[Azure Spoke]
    Hub --> GCP[Google Cloud Spoke]
    Hub --> OCI[OCI Spoke]
```

- **Hub location:** the vendor with the most traffic, or on-premises
- **Advantages:** security policy managed centrally at the hub, simplified routing
- **Disadvantages:** the hub can become a bottleneck/single point of failure

### Service Mapping by Inter-Cloud Connection Type

| Vendor | Internal transit | Direct inter-cloud connection |
| --- | --- | --- |
| AWS | AWS Transit Gateway / AWS Cloud WAN | AWS Interconnect – multicloud |
| Azure | Virtual WAN / VNet Peering | [Azure Multicloud Interconnect](https://learn.microsoft.com/azure/multicloud-interconnect/overview) (AWS GA, Google Cloud preview), Oracle Interconnect for Azure |
| Google Cloud | Network Connectivity Center (NCC) | Cross-Cloud Interconnect / Partner Cross-Cloud Interconnect |
| OCI | DRG (Dynamic Routing Gateway) | Oracle Interconnect (Azure, Google Cloud, AWS) |

## Direct Inter-Vendor Connections (Cross-Cloud Interconnect)

Major CSPs, despite being competitors, provide dedicated inter-vendor networks in response to customer demand for multicloud. This lets you connect clouds privately without going over the internet.

At AWS re:Invent in December 2025, AWS and Google Cloud announced a joint multicloud interconnect based on an **open interoperability spec**. Microsoft Azure has also confirmed participation in this spec, and Oracle announced integration as well (April 2026). This is not a single vendor's initiative — it's an industry-wide movement toward standardizing multicloud interoperability.

| Service | Connection segment | Status |
| --- | --- | --- |
| [**AWS Interconnect – multicloud**](https://aws.amazon.com/interconnect/multicloud/) | AWS ↔ Google Cloud / OCI / Azure | GA. Google Cloud (April 2026), OCI (July 2026, us-east-1). Azure GA (Nov 2026, AWS us-east-1, ap-southeast-2, eu-central-1) |
| [**Cross-Cloud Interconnect**](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/cci-overview) | Google Cloud ↔ AWS/Azure/OCI | Dedicated connection GA. [Partner connectivity](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/partner-cci-for-csp-overview) is GA for AWS (including NCC integration) and in public preview for Azure (1 Gbps) |
| [**Oracle Interconnect for Azure**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-azure.htm) | OCI ↔ Azure | GA. No OCI transfer fee. Azure charges depend on the ExpressRoute plan |
| [**Oracle Interconnect for AWS**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-aws.htm) | OCI ↔ AWS | GA (July 2026). us-east-1. AWS bills hourly by bandwidth and tier |
| [**Oracle Interconnect for Google Cloud**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-gcp.htm) | OCI ↔ Google Cloud | GA. Cross-cloud data transfer is free |

### Availability Matrix

> ✅ GA = Generally Available, 🔶 Preview = in preview, Planned = not yet released

| | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **AWS** | — | ✅ GA | ✅ GA | ✅ GA |
| **Azure** | ✅ GA | — | ✅ Dedicated GA / 🔶 Partner preview | ✅ GA |
| **Google Cloud** | ✅ GA | ✅ Dedicated GA / 🔶 Partner preview | — | ✅ GA |
| **OCI** | ✅ GA | ✅ GA | ✅ GA | — |

### Cross-Cloud Interconnect vs Dedicated Connection + IX

| Comparison item | Cross-Cloud Interconnect | Dedicated connection + IX (Direct Connect + ExpressRoute, etc.) |
| --- | --- | --- |
| **Path** | Private inter-provider connection | Via an IX or colocation facility |
| **Setup complexity** | Managed partner connections integrate provisioning. Dedicated connections require setup on both sides | Dedicated connections on both sides + IX port + BGP configuration |
| **Latency** | Varies by provider connection location and traffic path | Varies by IX location and traffic path |
| **Cost structure** | Port, circuit, and transfer charges vary by service | Both-side dedicated connection cost + IX port cost |
| **Available segments** | Only segments supported by the providers | Segments supported by the exchange and both providers |

**Selection criteria:**

- A supported managed inter-provider connection can reduce provisioning steps
- Consider an IX for segments without managed connectivity. For on-premises connectivity, consider an IX or dedicated connection

## Egress Cost Comparison

Estimate inter-cloud transfer costs using egress (outbound), port, and circuit charges.

| Segment | Pricing structure or example | Notes |
| --- | --- | --- |
| AWS → internet | Rates vary by region and usage tier | First 100 GB/month free across services and regions, excluding China and GovCloud |
| Azure → internet | $0.087/GB (North America and Europe, Premium Global Network, next 10 TB after free tier) | First 100 GB/month free ([Bandwidth pricing](https://azure.microsoft.com/pricing/details/bandwidth/)) |
| Google Cloud → internet | Standard Tier example: $0.085/GiB after the free tier up to 10,240 GiB | Standard Tier includes the first 200 GiB/month per account |
| OCI → internet | First 10 TB/month free | Overage rate varies by source geography |
| AWS → Direct Connect | Rates vary by source region and Direct Connect location | Separate port-hour charges |
| Azure → ExpressRoute | Metered Data charges for outbound transfer. Unlimited Data includes transfer | Separate fixed port fee |
| Google Cloud → Interconnect | About $0.05/GiB | Circuit cost separate |
| OCI → FastConnect | No data transfer volume charge (private peering) | Port and circuit costs separate |

> Google Cloud Interconnect transfer rates depend on the connection location and VLAN attachment region. The table rounds the $0.0484/GiB rate for connections within Indonesia. Connection or VLAN attachment charges are separate. Check each vendor’s official pricing for current rates.

### Cost Optimization Tips

- **Data locality:** place frequently-communicating workloads in the same cloud
- **Dedicated connections:** compare usage-based charges and fixed circuit costs with VPN costs
- **Compression/caching:** compress data before transferring it across cloud boundaries
- **Asynchronous batching:** move data that doesn't require real-time delivery in a nightly batch

## DNS Integration Strategy

DNS is at the core of service discovery in a multicloud environment. Since each vendor's private DNS is separate, an integration strategy is needed.

### Each Vendor's Private DNS

| Vendor | Service | Characteristics |
| --- | --- | --- |
| AWS | Route 53 Private Hosted Zone | VPC association. Conditional forwarding uses Route 53 VPC Resolver rules |
| Azure | Azure Private DNS Zone | VNet link |
| Google Cloud | Cloud DNS Private Zone | VPC binding |
| OCI | OCI DNS Private View | VCN association |

### Integration Pattern: Conditional Forwarding

Forward to each cloud's private DNS endpoint based on the domain suffix.

| Domain pattern | Forwarding target |
| --- | --- |
| `*.aws.internal` | Route 53 VPC Resolver inbound endpoint |
| `*.azure.internal` | Azure DNS Private Resolver inbound endpoint |
| `*.gcp.internal` | Entry point created by a Cloud DNS inbound server policy |
| `*.oci.internal` | OCI Private DNS Resolver listening endpoint |
| `*.corp.internal` | On-premises DNS |

**Implementation steps:**
1. Create an inbound DNS endpoint in each cloud
2. Set up conditional forwarding rules (based on domain suffix)
3. Use the on-premises DNS server or the hub VPC's DNS as the central forwarder

:::note
**Tip:** Using the Route 53 VPC Resolver outbound endpoint as the hub lets AWS look up private records in Azure/Google Cloud.
:::

## Common Mistakes

- **Not estimating egress cost in advance** — Inter-cloud data movement can reach thousands of dollars a month. Calculate data flow and cost together during architecture design.
- **Not configuring DNS conditional forwarding, causing cross-cloud name resolution to fail** — Each cloud's private DNS is isolated by default. Always configure an inbound endpoint + forwarding rules.
- **Configuring only a single VPN tunnel with no hub network redundancy** — A hub failure stops all inter-cloud communication. Secure Active-Active or an alternate path.

## Checklist

- [ ] Is the monthly inter-cloud egress cost estimated, with threshold alerts configured?
- [ ] Can every cloud's private records be resolved mutually via DNS conditional forwarding?
- [ ] Has the alternate path (failover) been tested for a hub failure?

## References

### AWS

- [AWS — Hybrid Connectivity](https://docs.aws.amazon.com/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html)
- [AWS Direct Connect](https://aws.amazon.com/ko/directconnect/)
- [AWS Interconnect](https://aws.amazon.com/interconnect/)

### Azure

- [Azure — Hub-spoke Network Topology](https://learn.microsoft.com/azure/architecture/networking/architecture/hub-spoke)
- [Azure ExpressRoute](https://azure.microsoft.com/ko-kr/products/expressroute/)

### Google Cloud

- [Google Cloud — Hybrid and Multi-cloud Network Architectures](https://cloud.google.com/architecture/network-hybrid-multicloud)
- [Google Cloud Interconnect](https://cloud.google.com/network-connectivity/docs/interconnect)

### OCI

- [OCI FastConnect](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/fastconnect.htm)
- [Oracle Interconnect for Azure](https://docs.oracle.com/iaas/Content/multicloud/interconnect-azure.htm)

### Standards and Community

- [Megaport](https://www.megaport.com/) — a global Cloud Exchange
- [Equinix Fabric](https://www.equinix.com/interconnection-services/equinix-fabric) — a global Cloud Exchange. For country-specific IX, see the country guides
- [NIST Multi-Cloud Security Public Working Group](https://csrc.nist.gov/projects/mcspwg)
- [RFC 1918 — Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)
