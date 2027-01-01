---
title: "FedRAMP"
description: "An overview of FedRAMP, the security authorization program for US federal cloud procurement, covering the status of the 2026 FedRAMP 20x overhaul, isolated government regions, and CMMC/DoD SRG."
---

> Last reviewed: September 2026

## Overview

:::note[Prerequisites and related documents]
For US cloud regulation overall, see the [US Guide](../../us/); for the shared responsibility model and general compliance principles, see [Compliance](../../governance/compliance/) first. This document focuses on FedRAMP, the US federal cloud procurement authorization program.
:::

FedRAMP is a government-wide program for assessing and authorizing cloud services used by US federal agencies. GSA operates the FedRAMP PMO. In May 2023, FedRAMP released baselines aligned with NIST SP 800-53 Revision 5. Official guidance says a security package can be reviewed once and reused across government.

FedRAMP requirements apply to covered federal cloud services. They are not a general obligation on private companies.

## The Moderate/High Baselines (Traditional Framework)

FIPS 199 classifies the potential impact of a loss of confidentiality, integrity, or availability as Low, Moderate, or High. FedRAMP Rev5 has used baselines aligned to those impact levels.

| Tier | Potential impact | Baseline |
| --- | --- | --- |
| **Low** | Limited adverse effect | Low and LI-SaaS |
| **Moderate** | Serious adverse effect | Moderate |
| **High** | Severe or catastrophic adverse effect | High |

Certification Classes loosely align with these impact levels. There is no direct Class-to-impact correlation.

## Status of the 2026 FedRAMP 20x Overhaul (per official fedramp.gov guidance)

:::caution
FedRAMP 20x is an overhaul still in progress as of January 1, 2027, and details are changing rapidly. The information below reflects what has been confirmed on the official [fedramp.gov](https://www.fedramp.gov/) pages and announcements; anyone evaluating actual adoption must re-verify the latest guidance directly on fedramp.gov.
:::

FedRAMP is changing baseline labels to Certification Classes and expanding the automation-based **FedRAMP 20x** certification path.

- **Certification Class framework**: A four-tier Class A/B/C/D Certification Class framework was introduced based on NTC-0004 (a policy document) published on February 25, 2026. Importantly, a Class is not a substitute for a security level. It is **a classification of the level of assurance information the cloud service provider supplies**. FedRAMP's official documentation says the baseline defines the scope of the assessment and certification, not the overall quality or security of the cloud service. NTC-0004 says Rev5 Class C includes the current Moderate baseline and Class D includes the current High baseline.
- **2026 Consolidated Rules (CR26)**: Mandatory adoption begins January 1, 2027, subject to applicability. Packages move from Word and Excel templates to JSON or optional OSCAL.
- **Current operational status (as of January 1, 2027)**: Class A opened August 3, 2026; Class B and C opened August 31. fedramp.gov lists 581 certified offerings and 51 FedRAMP 20x certified offerings.
- **Class D (High-equivalent)**: Class D is not yet available and will be available by August 2027. The pilot is scheduled to begin in January 2027 and run through June 2027. On October 27, 2026, Oracle announced plans to seek Class D certification for its multicloud AI Database services.
- **Rev5 sunset timeline**: New Rev5 certifications end June 11, 2027. Existing Rev5 certifications remain active until at least December 31, 2028.

:::note
In other words, as of January 1, 2027 the new 20x framework and the existing Rev5 framework still coexist. Which framework a given target agency or service was authorized under must be individually verified on the [FedRAMP Marketplace](https://marketplace.fedramp.gov/).
:::

## Isolated Regions: GovCloud, Azure Government, Assured Workloads, OCI Government

Workloads that need FedRAMP High and DoD requirements should review isolated government regions or regulatory data boundaries.

| Region | Characteristics |
| --- | --- |
| **AWS GovCloud (US)** | Supports FedRAMP High, DoD SRG IL2/4/5, ITAR/EAR, and CJIS. Isolated US regions; AWS administrative access is limited to US citizens. The account holder must be a US entity and a US Person (citizen or active Green Card holder) |
| **Azure Government** | Physically isolated from commercial Azure. Personnel who can access customer data undergo US citizenship verification. Supports FedRAMP High, DoD IL2/4/5, CJIS, and ITAR |
| **Google Assured Workloads** | Applies residency, access, and personnel controls on commercial Google Cloud rather than separate physical infrastructure. Regulatory data boundaries include FedRAMP Moderate and High, and IL2, IL4, and IL5 |
| **OCI Government Cloud** | US Gov East (Ashburn) and US Gov West (Phoenix) hold FedRAMP High and DISA Impact Level 4 authorizations. On October 27, 2026, Oracle announced plans to obtain FedRAMP Class D certification for its multicloud AI Database services; certification has not been confirmed |

## CMMC and DoD SRG Impact Levels

**CMMC** (Cybersecurity Maturity Model Certification) assesses how defense contractors protect FCI and CUI. 32 CFR Part 170 took effect on December 16, 2024, and defines Level 1 self-assessment, Level 2 self-assessment or C3PAO assessment, and Level 3 DIBCAC assessment.

- **Level 1**: 15 requirements in FAR 52.204-21 for FCI. Current guidance is an annual self-assessment.
- **Level 2**: 110 requirements in NIST SP 800-171 Revision 2 for CUI. Current guidance is a self-assessment every three years.
- **Level 3**: Selected NIST SP 800-172 requirements and a DIBCAC assessment. As of January 1, 2027, the program is paused in Phase 1, so Level 3 is not a current contract requirement.

DFARS 252.204-7021 took effect through the November 10, 2025 DFARS change. On July 13, 2026, the Department of War immediately suspended Phase II requirements. The program is paused in Phase 1 and may only require Level 1 and Level 2 self-assessments. **The exact implementation phase must be reconfirmed at the time of contracting.**

**DoD Cloud Computing SRG Impact Levels** classify cloud environments by the sensitivity of defense information. The June 30, 2026 overview uses Impact Levels 2, 4, 5, and 6.

| Impact Level | Information covered | Infrastructure and personnel |
| --- | --- | --- |
| **IL2** | Non-controlled unclassified information | FedRAMP Moderate is the minimum baseline for non-national-security systems |
| **IL4** | Controlled unclassified information (CUI) | Confirm personnel conditions in the current Cloud Computing SRG |
| **IL5** | CUI requiring additional protection, including unclassified national security systems | Confirm personnel conditions in the current Cloud Computing SRG |
| **IL6** | Classified information up to Secret | Only DoW private, DoW community, or federal government community clouds |

FedRAMP Moderate is the minimum security baseline for non-national-security systems, and publicly released unclassified information may be hosted on FedRAMP Moderate approved cloud services.

## Practical Implications

- For a covered federal cloud service, confirm the FedRAMP Certification path. As of January 1, 2027, Rev5 and 20x coexist, so choose the path from current fedramp.gov guidance.
- Confirm the submission path, agency customer requirements, and government-region account and personnel conditions in the contract and on fedramp.gov.
- Before pursuing certification directly, review whether the service can run on infrastructure that already holds a FedRAMP Certification or work with a certified partner.
- For defense supply-chain contracts, confirm at contracting whether CMMC is required separately from FedRAMP.

## References

- [FedRAMP official site](https://www.fedramp.gov/)
- [FedRAMP Marketplace](https://marketplace.fedramp.gov/)
- [FedRAMP 20x program](https://www.fedramp.gov/20x/)
- [FedRAMP update announcements](https://www.fedramp.gov/blog/)
- [AWS GovCloud (US) compliance](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-compliance.html)
- [Azure Government official page](https://azure.microsoft.com/en-us/explore/global-infrastructure/government/)
- [Google Cloud Assured Workloads overview](https://cloud.google.com/assured-workloads/docs/overview)
- [DoD Cloud Computing SRG document library](https://www.cyber.mil/dccs/dccs-documents/)
- [CMMC official information (DoD CIO)](https://dodcio.defense.gov/CMMC/About/)
- [Oracle — Plans to expand Multicloud AI Database services with FedRAMP Class D certification (October 2026)](https://www.oracle.com/news/announcement/ai-world-oracle-plans-to-expand-multicloud-ai-database-services-to-us-government-and-public-sector-workloads-2026-10-27/)
