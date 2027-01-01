---
title: "Korea Overview"
description: "Guides specific to the Korean market — CSAP, network separation, sovereign AI policy, and domestic FM providers"
---

> Last reviewed: September 2026

## Overview

This section covers the regulations and ecosystem you encounter when adopting and operating cloud in the Korean market. Where the earlier vendor-neutral documents covered common global architecture, this guide focuses on the laws, institutions, and supplier landscape unique to Korea.

It is organized to help enterprise architects who are adopting cloud in the public or financial sector, or bringing generative AI into line with Korea's domestic regulatory environment.

## Status of Korea Regions

| Vendor | Region code | AZs / Zones | Launched |
| --- | --- | --- | --- |
| AWS | `ap-northeast-2` (Seoul) | 4 AZs | 2016 |
| Azure | `koreacentral` (Seoul), `koreasouth` (Busan) | 3 AZs (Central) | 2017 |
| Google Cloud | `asia-northeast3` (Seoul) | 3 Zones | 2020 |
| OCI | `ap-seoul-1` (Seoul), `ap-chuncheon-1` (Chuncheon) | 1 AD per region (3 FDs) | Seoul 2019, Chuncheon 2020 |

:::note
Azure (Seoul–Busan) and OCI (Seoul–Chuncheon) each have two regions in Korea, so you can design DR without data leaving the country. Note that Azure `koreasouth` does not support availability zones. For AWS and Google Cloud, Tokyo and Osaka are the nearest DR candidates. For the region concepts themselves, see [Regions and Availability Zones](../about-cloud/regions-and-zones/).
:::

### DR Configuration Based on Korean Regions

| Vendor | Primary | Secondary candidate | Latency | Notes |
| --- | --- | --- | --- | --- |
| AWS | `ap-northeast-2` (Seoul) | `ap-northeast-1` (Tokyo), `ap-northeast-3` (Osaka) | Measure yourself | Cross-border transfer |
| Azure | `koreacentral` (Seoul) | `koreasouth` (Busan) | ~8ms (P50) | **In-country DR possible** |
| Azure | `koreacentral` (Seoul) | `japaneast` (Tokyo) | ~30ms (P50) | Cross-border transfer |
| Google Cloud | `asia-northeast3` (Seoul) | `asia-northeast1` (Tokyo), `asia-northeast2` (Osaka) | Measure yourself | Cross-border transfer |
| OCI | `ap-seoul-1` (Seoul) | `ap-chuncheon-1` (Chuncheon) | Measure yourself | **In-country DR possible** |
| OCI | `ap-seoul-1` (Seoul) | `ap-tokyo-1` (Tokyo) | Measure yourself | Cross-border transfer |

:::caution
If you use an overseas region for DR, you must meet the cross-border transfer requirements in Article 28-8 of Korea's Personal Information Protection Act. Under the Electronic Financial Supervision Regulation, systems through which financial companies process unique identifiers or personal credit information in the cloud must in principle be located in Korea. For DR strategy types, see [Disaster Recovery (DR)](../governance/dr/).
:::

### Dedicated connectivity and community in Korea

Access points in Korea for dedicated connections (Direct Connect / ExpressRoute / Interconnect / FastConnect) differ by vendor, and KINX and LG U+ data centers are used by several of them. For multicloud Cloud Exchange, consider [KINX Cloud Hub](https://www.kinx.net/service/cloud/) and Equinix Fabric (Seoul). For the concepts, see [Multicloud Networking](../networking/multicloud-networking/).

Local user communities: [AWSKRUG](https://www.awskr.org/), [GDG Cloud Korea](https://gdg.community.dev/gdg-cloud-korea/).

In large public-sector and financial projects, local SIs such as Samsung SDS, LG CNS, and SK AX commonly build the overall system, while the product company's FDE handles that company's AI/SaaS integration.

## Topics Covered

### Security and Regulation

- **[Compliance (Korea)](../korea/governance/compliance/)** — a consolidated overview of Korea's certification and regulatory landscape, including ISMS-P, CSAP, and financial-sector regulations, with pointers to each detailed document.
- **[CSAP (Cloud Security Assurance Program)](../korea/security/csap/)** — Korea's security certification for cloud services supplied to public institutions, covering the tier system, hyperscaler and domestic CSP certification status, and the unified NIS-led verification system planned for the second half of 2027.
- **[Network Separation and Isolation](../korea/security/network-isolation/)** — the easing of network separation rules in finance, the public sector's shift to the National Network Security Framework (N²SF) written into the National Cybersecurity Basic Guidelines in May 2026, and how both affect cloud, SaaS, and generative AI adoption.

### AI and Sovereign Policy

- **[Sovereign FM Policy](../korea/ai/sovereign-fm-policy/)** — the Ministry of Science and ICT's (MSIT) independent AI foundation model project, the progress of its elite-team selection process, and the implications for enterprise architects.
- **[FM Provider Comparison](../korea/ai/fm-providers/)** — a comparison of the latest models, licenses, and delivery channels from domestic foundation model providers such as Naver, LG AI Research, Kakao, KT, Upstage, and NC AI.

:::note
This section covers policy and regulatory developments that change quickly. We recommend checking the sources in the "References" section at the bottom of each document to confirm the latest official announcements.
:::

## Related Documents

- [Data Protection and Workload Security](../security/data-protection/)
- [Sovereign Landing Zone](../governance/landing-zone/#sovereign-landing-zone)

## References

- For international certifications and the vendor hub, see [Compliance](../governance/compliance/).
