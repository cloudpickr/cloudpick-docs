---
title: "ITAR/EAR"
description: "What ITAR/EAR, the export control regulations for defense/aerospace technical data, mean for cloud architecture, and how they differ from FedRAMP."
---

> Last reviewed: October 2026

## Overview

ITAR (International Traffic in Arms Regulations) and EAR (Export Administration Regulations) are US export control regulations that govern the transfer of defense, aerospace, and dual-use technology outside the United States.

- **ITAR**: Administered by the Directorate of Defense Trade Controls (DDTC) under the State Department, governing defense articles, services, and technical data listed on the United States Munitions List (USML).
- **EAR**: Administered by the Bureau of Industry and Security (BIS) under the Commerce Department, classifying and controlling commercial and dual-use items and technology (advanced semiconductors, encryption software, etc.) through the Export Control Classification Number (ECCN) system.

A given item or technology is classified under either ITAR or EAR, but not both, and ITAR is generally far stricter than EAR. Willful ITAR violations can carry criminal fines of up to $1 million and up to 20 years of imprisonment per violation, and civil penalties run up to $1,271,078 per violation or twice the value of the transaction, whichever is greater. EAR criminal penalties are at the same level — up to $1 million and up to 20 years of imprisonment per violation — while administrative (civil) penalties run up to approximately $370,000 per violation (inflation-adjusted; $374,474 as of 2025, retained for 2026 with no adjustment per OMB Memorandum M-26-11) or twice the value of the transaction, whichever is greater.

| Category | ITAR | EAR |
| --- | --- | --- |
| **Administering agency** | State Department DDTC | Commerce Department BIS |
| **Items covered** | Defense articles, services, and technical data (USML) | Commercial and dual-use items and technology (ECCN) |
| **Registration requirement** | Mandatory prior registration for manufacturers/exporters | No separate prior registration requirement |
| **License exceptions** | Very limited | Relatively more exceptions available |

:::note
Determining whether an item or technology falls under ITAR or EAR (jurisdiction/classification) is itself a specialized area of legal judgment. When self-determination is difficult, it is safer to go through DDTC's Commodity Jurisdiction (CJ) process or seek advice from an export control attorney.
:::

## What US Persons Access Restrictions Mean for the Cloud

Technical data controlled under ITAR may, in principle, only be accessed by a **US Person** (a US citizen, a lawful permanent resident, a protected individual such as a refugee, an entity incorporated to do business in the United States, or a government entity); a Foreign Person seeking access requires separate DDTC authorization (a license, TAA, etc.). Applied to a cloud environment, this means:

- Absent a separate exception, the default assumption is that servers storing the technical data are located within the United States (CONUS) and that operations/maintenance personnel are likewise restricted to US Persons. However, data protected by end-to-end encryption meeting the §120.54 requirements is not considered an "export" even when transferred to or stored outside the United States, so physical storage within the US is not a uniform legal obligation (see the end-to-end encryption carve-out below).
- Even actions such as a foreign national logging into a cloud console, uploading a file, or viewing a shared screen without authorization can be considered an "export" of the data. Releasing technical data to a foreign person who is inside the United States is called a "deemed export."
- As a result, nationality-based access control cannot be fully implemented through IAM policy alone; effective control requires designing organizational structure (a dedicated US Person team or subsidiary) together with the choice of cloud environment.
- **The 2020 encryption carve-out (End-to-End Encryption Carve-out)**: Under an amended rule effective March 25, 2020 (now 22 CFR §120.54), sending or storing data that meets all of the following conditions is not considered an "export." The technical data must be unclassified; it must be end-to-end encrypted with cryptographic modules compliant with FIPS 140-2 or its successors (or other means at least comparable to AES-128); and the means of decryption (keys) must not be provided to any third party other than the originator and the intended recipient (the originator, a U.S. person in the United States, or a person otherwise authorized to receive the data), and the cloud vendor counts as a third party. The carve-out does not apply to data sent from a §126.1 country such as China, Russia, Iran, or North Korea, or intentionally sent to a person in or stored in one. Server-side encryption where the vendor holds the keys does not qualify, and access to plaintext data by an unauthorized foreign person is considered an export. The EAR has a similar carve-out (15 CFR §734.18).

## Differences from FedRAMP

ITAR and FedRAMP are distinct requirements of a different nature.

- FedRAMP is a **certification program** that evaluates and authorizes the security controls of cloud services, whereas ITAR is a **legal regulation** governing the export of specific technical data. There is no official credential called "ITAR certification"; compliance responsibility rests with the company (the exporter) handling the data itself.
- **Holding FedRAMP authorization does not mean ITAR compliance.** For example, even meeting the CUI-handling requirements of FedRAMP Moderate may not satisfy ITAR requirements without additional measures such as end-to-end encryption.
- In practice, regions designed as ITAR-ready environments, such as AWS GovCloud and Azure Government, often also hold FedRAMP High (now Class D) authorization, so the two are frequently mentioned together — but this is because the vendor designed its infrastructure to meet both requirements, not because FedRAMP authorization itself guarantees ITAR compliance. ITAR compliance must ultimately be demonstrated by the company handling the data itself.

## Compliant Environments: GovCloud, GCC High, and Others

| Environment | ITAR/EAR-relevant characteristics |
| --- | --- |
| **AWS GovCloud (US)** | Physically located within the United States; AWS operational personnel restricted to US citizens. Account owners must be a US Person, and customers that store or process ITAR data must maintain valid DDTC registration. However, GovCloud application users (IAM users) themselves are not necessarily required to be US Persons — data access control is designed by the customer |
| **Microsoft GCC High** | An environment deploying Microsoft 365 on top of Azure Government infrastructure. Data centers within the United States, accessible only by vetted US citizen personnel. Supports meeting DFARS, ITAR, and CMMC Level 2/3 requirements when configured appropriately. Among its Office 365 Government offerings, Microsoft agrees to ITAR contract language only for GCC High, and it states that standard GCC isn't suitable for holding ITAR data |
| **Google Cloud Assured Workloads (Data Boundary for ITAR)** | Data residency restricted to US regions, customer-managed encryption keys (CMEK) required for in-scope services, ITAR technical support routed to US Persons located in the United States (requires Enhanced or Premium Customer Care). Included in the Assured Workloads Premium tier |
| **Oracle US Government Cloud** | US government regions isolated from the commercial regions. Supported and managed by US Persons located in the United States, with data kept in the country unless the customer moves it. Holds FedRAMP High authorization |

## Practical Considerations for Defense/Aerospace Partnerships

- When a company exchanges technical data with a US defense/aerospace prime contractor, employees who are not US citizens, lawful permanent residents, or protected individuals are Foreign Persons and in principle cannot directly access ITAR technical data. This requires either obtaining DDTC authorization in advance — such as a Technical Assistance Agreement (TAA) or Manufacturing License Agreement (MLA) — or handling the data only through a separate organization or subsidiary staffed by US Persons within the United States.
- Because the act of uploading or downloading to the cloud can itself be considered an "export," it is essential to first confirm whether a collaboration or file-sharing service is ITAR-ready (e.g., GCC High) before selecting it. Standard commercial cloud services (standard GCC, general Microsoft 365, general Google Workspace, etc.) are not suitable for storing ITAR technical data unless the end-to-end encryption carve-out requirements are met.
- Leveraging the end-to-end encryption carve-out can create room for compliance without necessarily using US infrastructure, but implementation difficulty is high, since decryption keys must not reach the vendor or any other third party, and only the originator and an authorized intended recipient may hold them. Obtaining export control legal counsel before adoption is advisable.
- Contracts involving the same CUI (Controlled Unclassified Information) are often subject to CMMC/NIST SP 800-171 requirements in addition to and separately from ITAR. For details, see the CMMC 2.0 section in the [FedRAMP](../fedramp/) document.
- Dual-use technology subject to EAR (e.g., advanced semiconductor design data, certain encryption technologies) is relatively more flexible than ITAR but may still require a license, so it is essential to first determine whether the data is classified under ITAR or EAR. In addition, on November 19, 2026, BIS published an interim final rule (IFR) on remote access to advanced semiconductors, restricting exports and similar transfers to overseas data centers that remotely supply significant volumes of compute to companies headquartered in Country Group D:5 or Macau.
- Unlike pursuing FedRAMP authorization, which is a goal in itself, ITAR/EAR compliance is not a standalone "authorization acquisition" project — it must be approached as an ongoing compliance framework spanning the organization's entire data-handling process (contracts, personnel, access control, cloud architecture).

:::caution
ITAR/EAR violations are a serious legal risk that can lead to criminal penalties. This document is a general overview from an architectural perspective; before proceeding with any actual contract or project, you must obtain export control legal counsel.
:::

## Related Documents

- [Compliance](../../governance/compliance/)
- [Network Segregation and Isolation](../../security/network-isolation/)

## References

- [DDTC (agency overseeing ITAR)](https://www.pmddtc.state.gov/)
- [BIS EAR official page](https://www.bis.gov/)
- [AWS GovCloud ITAR compliance guide](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-itar.html)
- [AWS ITAR compliance](https://aws.amazon.com/compliance/itar/)
- [Google Cloud Assured Workloads — ITAR data boundary](https://docs.cloud.google.com/assured-workloads/docs/data-boundaries/itar)
- [Microsoft GCC High overview](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/office-365-us-government/gcc-high-and-dod)
