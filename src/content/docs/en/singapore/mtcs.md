---
title: "MTCS (Multi-Tier Cloud Security Standard)"
description: "Covers the tier system, operating bodies, hyperscaler certification status, and additional financial-sector requirements of Singapore's MTCS (SS 584) cloud security standard."
---

> Last reviewed: October 2026

## Overview

MTCS (Multi-Tier Cloud Security) is a cloud security certification scheme enacted as Singapore Standard **SS 584**. It was developed under the IT Standards Committee (ITSC) for cloud service providers (CSPs) and, when published in 2013, was presented as the world's first cloud security standard covering multiple tiers of security. The Infocomm Media Development Authority (IMDA) provides guidance on the certification scheme and the list of certified services.

After its first publication in 2013 and later revisions, the current standard is **SS 584:2026**. The Singapore Standards eShop lists SS 584:2026 with status Current, and names the Information Technology Standards Committee as the responsible committee. IMDA states that SS 584:2020 has been superseded by SS 584:2026, and advises CSPs certified to SS 584:2020 to check with their certification body on when and how to transition. The 2026 edition incorporates developments in cloud technology and recent security and resilience risks.

Certification is assessed by certification bodies accredited by the Singapore Accreditation Council (SAC) for the MTCS Certification Scheme. IMDA states that MTCS certification is valid for three years, with a surveillance audit each year.

:::note
Rather than being a legally mandated single barrier to entry, MTCS is better understood as a national standard-based framework (SS 584) that **may be required in public procurement and financial-sector vendor due diligence**. The government cloud hosting platform, GCC (Government on Commercial Cloud), is operated by GovTech. Required certifications and scope can differ by tender, so the conditions of the individual bid should be checked.
:::

## Tier Structure (Level 1–3)

| Level | Target | Characteristics |
| --- | --- | --- |
| **Level 1** | Cloud services with basic security requirements | A tier covering basic security requirements |
| **Level 2** | Organisations that require more stringent security controls | A tier requiring more stringent security controls |
| **Level 3** | Organisations with specific requirements for high levels of security and business criticality | A tier covering high security levels and business criticality |

The three levels are granted together with a service type (for example, IaaS). A vendor may have only some of its services certified at a given level, so evaluation should check not only the level but also the **certification scope (which services and regions are included)**.

## IMDA Operating Framework

- SS 584 is developed and revised under the **ITSC**, and IMDA provides guidance on the MTCS certification scheme and the list of certified services.
- The **SAC** accredits the certification bodies that assess services for the MTCS Certification Scheme.
- After certification, status is maintained through a **three-year validity period and an annual surveillance audit**.
- IMDA publishes a list of MTCS-certified cloud services and certificates issued by SAC-accredited certification bodies. IMDA advises CSPs that wish to be listed to submit a copy of the certificate and a completed, signed MTCS CSP Self-Disclosure Form.

## Hyperscaler Certification Status (as of January 2027)

| Vendor | Certified level | Notes |
| --- | --- | --- |
| AWS | Level 3 | The IMDA list publishes Amazon Web Services IaaS, PaaS, and SaaS at Level 3. AWS states that it was the first global CSP to achieve MTCS Level 3 for Singapore. The published certificate is against SS 584:2020, and the certification scope includes the Asia Pacific (Singapore), Asia Pacific (Seoul), and selected US regions |
| Microsoft Azure | Level 3 | The IMDA list publishes Microsoft Azure services using the IaaS model and Dynamics 365 services using the SaaS model at Level 3. The current list has no Azure PaaS row and no standalone Microsoft 365 (Office 365) row |
| Google Cloud | Level 3 | The IMDA list publishes IaaS, PaaS, and SaaS certificates for Google Cloud Services and Google Workspace. Google states that it received Level 3 certification for a subset of Google Cloud and Google Workspace services and data center sites |
| Oracle Cloud Infrastructure (OCI) | Level 3 | The IMDA list publishes Oracle Cloud Infrastructure and Oracle Cloud Applications at Level 3. The OCI certificate scope regions are Japan Central (Osaka), Japan East (Tokyo), Singapore, and Singapore West. The Oracle Cloud Applications certificate was issued on 28 October 2025, expires on 27 October 2028, and covers Fusion, HCM, SCM, ERP, Sales and Service, and EPM |

All four major hyperscalers have Level 3 certified services published on the IMDA list. Certification scope differs by vendor, and currently published certificates are in some cases against SS 584:2020, so before contracting it is necessary to confirm that the intended service and region fall within the certificate scope and to check the SS 584:2026 transition status.

## Additional Financial-Sector Requirements

Adopting cloud in Singapore's financial sector requires more than MTCS certification alone — a separate framework set by the Monetary Authority of Singapore (MAS) must also be satisfied.

- **MAS TRM Guidelines (Technology Risk Management Guidelines)** — the January 2021 revision explicitly calls for stronger oversight of third-party (outsourced) providers in response to financial institutions' growing use of cloud, APIs, and agile development. Though a non-binding guideline, it functions as a de facto compliance benchmark during MAS inspections.
- **MAS Notice 655 (Cyber Hygiene)** — a legally binding notice, separate from the TRM Guidelines, that sets minimum security baselines.
- **OSPAR (Outsourced Service Provider's Audit Report)** — an audit framework established by the Association of Banks in Singapore (ABS), under which an external auditor verifies a cloud or other outsourced service provider's controls against ABS guidelines. Financial institutions use the resulting OSPAR report as part of their own vendor due diligence. **OSPAR v2.0**, published in March 2024, requires annual audits starting January 1, 2025, and adds supplementary control criteria specific to cloud service providers (IaaS/PaaS/SaaS).

Major hyperscalers publish OSPAR audit reports annually for use by their Singapore financial-sector customers, and the scope of services covered by these reports has been expanding each year.

## Gatekeeping Role in Public Sector and Financial Sector Entry

- **Public procurement**: within IMDA's government cloud procurement framework, MTCS Level 3 certification functions as a de facto condition of participation. Vendors or services without certification may be barred from bidding altogether.
- **Financial sector**: MTCS certification is only the starting point — actual adoption decisions are often determined by compliance with the MAS TRM Guidelines and possession of an OSPAR audit report. It is advisable to request a vendor's latest OSPAR report early in the adoption process to review its audit scope and any exceptions.
- **Global enterprise entry implications**: Architects already familiar with international frameworks such as ISO/IEC 27001 or SOC 2 in their home markets should note that Singapore operates its own cloud security certification scheme (MTCS) and a separate financial-sector audit framework (OSPAR). Because international standards do not grant automatic full mutual recognition, organizations must plan a dedicated certification and audit roadmap when entering Singapore's public and financial sectors.

## Pre-Adoption Checklist

- **Verify both level and scope**: confirm that the certificate a vendor presents matches, in both level and the list of certified services/regions, what you actually intend to adopt. Certificates (including QR codes) published on the official IMDA website can be used to cross-check validity.
- **Track the renewal cycle**: MTCS certification runs on a 3-year cycle with annual surveillance audits. For long-term contracts, it is advisable to reflect a vendor's recent renewal and surveillance history in contract terms or SLA annexes.
- **Request OSPAR separately for financial-sector use**: MTCS Level 3 certification alone does not complete MAS regulatory compliance. Obtain a vendor's latest OSPAR report (v2.0 baseline) separately and reflect its audit scope, exceptions, and any control gaps in your internal risk assessment.
- **Coordinate public procurement in advance**: if targeting government procurement participation, it is best to confirm the exact certification level and scope required through prior consultation with IMDA or the procuring agency, as requirements can vary by tender.

## References

- [Cloud Computing and Services — Infocomm Media Development Authority (IMDA)](https://www.imda.gov.sg/regulations-and-licensing-listing/ict-standards-and-quality-of-service/it%20standards%20and%20frameworks/cloud%20computing%20and%20services)
- [MTCS Tier 3 — AWS Compliance](https://aws.amazon.com/compliance/aws-multitiered-cloud-security-standard-certification/)
- [AWS renews MTCS Level 3 certification under the SS584:2020 standard — AWS Security Blog](https://aws.amazon.com/blogs/security/aws-renews-mtcs-level-3-certification-under-the-ss5842020-standard)
- [Multi-Tier Cloud Security (MTCS) Standard for Singapore — Microsoft Learn](https://learn.microsoft.com/en-us/compliance/regulatory/offering-mtcs-singapore)
- [MTCS — Compliance | Google Cloud](https://cloud.google.com/security/compliance/mtcs)
- [Oracle's MTCS certification creates new opportunities for customers in Singapore — Oracle Cloud Infrastructure Blog](https://blogs.oracle.com/cloud-infrastructure/oracle-mtcs-certification-creates-new-opportunities-for-customers-in-singapore)
- [MAS Enhances Guidelines to Combat Heightened Cyber Risks — Monetary Authority of Singapore](https://www.mas.gov.sg/news/media-releases/2021/mas-enhances-guidelines-to-combat-heightened-cyber-risks)
- [OSPAR (Singapore) — Microsoft Azure Compliance](https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-ospar-singapore)
- [OSPAR — Compliance | Google Cloud](https://cloud.google.com/security/compliance/ospar)
- [ABS OSPAR Guidelines v2.0 — Association of Banks in Singapore](https://abs.org.sg/docs/library/abs-ospar-guidelines-v2-0.pdf)
