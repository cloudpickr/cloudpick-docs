---
title: "Japan Government Cloud (ガバメントクラウド)"
description: "Covers the registration status of providers on Japan's Digital Agency-led shared government/local-government cloud platform, its relationship with ISMAP, and the progress of local government system standardization."
---

> Last reviewed: October 2026

## Overview

Government Cloud (ガバメントクラウド) is a shared cloud platform that Japan's Digital Agency (デジタル庁) develops for national and local government use. Government information systems follow the cloud-by-default principle (クラウド・バイ・デフォルト原則), which makes cloud services the first option to consider.

The Digital Agency provides selected cloud services along with shared functions and templates for building and operating systems. Local government systems for 20 functions, including resident records, taxation, and welfare, are also subject to a standardization policy.

:::note
The Digital Agency issues calls for proposals and evaluates Government Cloud services. The Act on Standardization of Local Government Information Systems and its basic policy govern local government system standardization separately.
:::

AWS and Google Cloud were selected first in FY2021. Microsoft Azure and OCI were added in FY2022. Sakura Internet's Sakura Cloud (さくらのクラウド) was conditionally selected in November 2023 and selected for FY2026 in March 2026.

## Selected Services (FY2026)

The Digital Agency selected five services in its FY2026 Government Cloud procurement.

| Service | Selection status | Notes |
| --- | --- | --- |
| Amazon Web Services (AWS) | Selected | First selected in FY2021 |
| Microsoft Azure | Selected | Added in FY2022 |
| Google Cloud | Selected | First selected in FY2021 |
| Oracle Cloud Infrastructure (OCI) | Selected | Added in FY2022 |
| Sakura Cloud (さくらのクラウド, Sakura Internet) | Selected (March 27, 2026) | Conditionally selected in FY2023 |

:::note
Sakura Cloud is the only service from a Japan-based provider among the Digital Agency's FY2026 selections. The agency confirmed that it had met all technical requirements set at the time of its conditional selection in FY2023.
:::

## Relationship with ISMAP — A Dual-Gate Structure

The FY2026 Government Cloud procurement specification requires the cloud services offered to be registered on the [ISMAP](../ismap/) Cloud Service List.

- The Digital Agency separately assesses technical requirements in the call for proposals. ISMAP registration is one of the basic requirements for this procurement.
- In general government cloud procurement, agencies normally choose services from the ISMAP or ISMAP-LIU list. See the ISMAP guide for the scope of each list and the exceptions.

## Provider Selection Method — Open Call and Review

The Digital Agency publishes the requirements and contract period for each call.

1. **Call for proposals** — review the procurement scope, eligibility criteria, and application documents for the round. The FY2026 call also permitted joint proposals combining services from multiple providers.
2. **Technical review** — the Digital Agency evaluates the proposals against the technical specifications for that round.
3. **Conditional selection example** — in the FY2023 call, the Digital Agency selected Sakura Cloud on the condition that it meet all technical requirements by the end of FY2025.
4. **Contract period** — the FY2026 notice sets a maximum end date of March 31, 2031 for providers registered or notified under Japan's Telecommunications Business Act. Contracts with other providers run until March 31, 2027.

## Status of Local Government System Standardization (標準化)

Under the Act on Standardization of Local Government Information Systems, local governments must use systems that meet national standards for 20 functions, including resident records, taxation, and welfare. Article 10 calls for efforts to use cloud technology in the environment provided by the national government.

| Timing | Details |
| --- | --- |
| 2021 | The Standardization Act took effect |
| December 24, 2024 | The basic policy was revised. The national government supports systems designated for migration assistance (特定移行支援システム) so they can migrate within about five years of the principal deadline |
| End of March 2026 | Principal deadline for migration to standards-compliant systems. 24,353 of 34,366 systems (70.9%) completed migration |
| End of March 2026 | 10,013 of 34,366 systems (29.1%) were designated for migration assistance |
| End of FY2026 projection | November 2026 Digital Agency materials projected about 90% migration completion |

:::caution
These figures track migration to standards-compliant systems. For schedules for individual local governments and systems, check materials from the [Digital Agency](https://www.digital.go.jp/policies/local_governments) and the Ministry of Internal Affairs and Communications.
:::

## Practical Implications

- **Check procurement-specific requirements** — when bidding for Government Cloud, review both the ISMAP list and the Digital Agency's procurement specification.
- **Domestic provider option** — if data location or the operator is a constraint, compare regions and available capabilities across candidates, including Sakura, for each workload.
- **Design around migration schedules** — plan integration, migration, and cutover around each local government’s schedule.
- **Check contract periods and eligibility** — review the contract term and provisions for registration changes.
- **Supplying global SaaS and platforms** — confirm the regions required and services available for the procurement. For local government work, plan around target system migration.

## References

- [ISMAP Portal](https://www.ismap.go.jp/)
- [Basic Policy on Standardization of Local Government Information Systems (Digital Agency, September 2023)](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/c58162cb-92e5-4a43-9ad5-095b7c45100c/f6ea9ca6/20230908_policies_local_governments_outline_03.pdf)
- [Materials on Local Government Information System Standardization and Government Cloud (Ministry of Internal Affairs and Communications, submitted to the Local Fiscal Affairs Council, February 13, 2026)](https://www.soumu.go.jp/main_content/001063741.pdf)
- [Materials on Unification and Standardization of Core Operational Systems (Digital Agency, submitted to the National/Local System Working Group, November 18, 2025)](https://www5.cao.go.jp/keizai-shimon/kaigi/special/reform/wg6/2025/shiryou3-2.pdf)
- [Sakura Internet Government Cloud Full Accreditation Press Release (March 27, 2026)](https://www.sakura.ad.jp/corporate/information/newsreleases/2026/03/27/1968224087/)
- [Sakura Internet Government Cloud Full Accreditation — Nikkei (March 2026)](https://www.nikkei.com/article/DGXZQOUF274430X20C26A3000000/)
- [Sakura Becomes First Domestic Company Fully Selected for Government Cloud in FY2026 — Jiji Press (March 27, 2026)](https://www.jiji.com/jc/article?k=2026032700944&g=pol)
- [Local Government System Standardization Migration Deadlines and Progress (Nikkei xTECH)](https://xtech.nikkei.com/atcl/nxt/column/18/00001/10106/)
- [What Is Government Cloud — NEC Column](https://jpn.nec.com/government/solution04/col_g.1/index.html)
- [Latest Migration Status of Local Government System Standardization (Digital Agency)](https://www.digital.go.jp/policies/local_governments)
