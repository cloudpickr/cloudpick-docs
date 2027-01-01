---
title: "HIPAA/HITECH"
description: "An overview of HIPAA/HITECH, the US regulation protecting healthcare data — the definition of PHI, the BAA structure, the relationship with HITRUST CSF, and encryption/audit log requirements."
---

> Last reviewed: October 2026

## Overview

:::note[Prerequisites and related documents]
For US cloud regulation overall, see the [US Guide](../../us/); for general data protection principles, see [Data Protection](../../security/data-protection/) first. This document focuses on HIPAA/HITECH, the US healthcare information protection laws.
:::

HIPAA (Health Insurance Portability and Accountability Act, 1996) is the US federal law protecting healthcare information, enforced by the Office for Civil Rights (OCR) under the Department of Health and Human Services (HHS). HITECH (Health Information Technology for Economic and Clinical Health Act), enacted in 2009, strengthened HIPAA's enforcement power in response to the spread of electronic health records and introduced a data breach notification requirement (the Breach Notification Rule). The two laws are commonly referred to together as "HIPAA/HITECH."

HHS does not operate a HIPAA certification program. Covered entities and business associates share responsibility for compliance.

On November 16, 2026, HHS OCR issued a Privacy Rule final rule. The Privacy Rule history lists publication on November 19, 2026. The effective date is January 19, 2027, and the compliance date is July 19, 2027. As of January 1, 2027, the rule is issued but not yet effective. It reduces the access-request response period from the current 30 days to as soon as practicable, but no more than 15 calendar days after receipt, with one extension of no more than 30 calendar days.

## Definition of PHI (Protected Health Information)

PHI is individually identifiable health information held or transmitted by a covered entity or business associate, in electronic, paper, or oral form.

- It relates to a person's past, present, or future physical or mental health or condition, the provision of care, or payment for care.
- It identifies the person or can reasonably be used to identify the person.
- Employer-held employment records and FERPA education records are excluded from PHI.

In the cloud, ePHI is the primary form stored, transmitted, and processed.

## Covered Entity, Business Associate, and the BAA Structure

HIPAA divides regulated parties into two groups.

- **Covered Entity**: A health plan, a clearinghouse, and a provider that transmits health information electronically for a HIPAA standard transaction
- **Business Associate**: A person that creates, receives, maintains, or transmits PHI for a covered entity. A cloud provider that processes or stores ePHI may be a business associate.

When a covered entity outsources PHI processing, it must obtain assurances in a **Business Associate Agreement (BAA)** or other written arrangement. A business associate needs a downstream BAA before giving PHI to a subcontractor.

:::note
A cloud service provider engaged to process or store electronic PHI may be a business associate. In that case, a BAA is a prerequisite for the PHI engagement.
:::

## How to Verify Vendor-Specific BAA Coverage

Major cloud vendors offer a BAA, but **a BAA does not automatically allow every service or every use.**

- **AWS**: Accept the BAA in AWS Artifact. Use PHI only in HIPAA-eligible services defined in the BAA.
- **Azure**: The HIPAA BAA is in the Microsoft Product Terms (formerly Online Services Terms) for in-scope services.
- **Google Cloud**: The BAA includes the entire Google Cloud infrastructure. Disable unsupported services when working with PHI.

Check each vendor's latest official scope page. HHS says a cloud provider that is a business associate must safeguard ePHI under the Security Rule. Encryption and access-control duties depend on the service and the BAA, and the customer must still perform its own risk analysis and configuration.

## Relationship with HITRUST CSF

HITRUST CSF is a security framework operated by HITRUST. It harmonizes 60+ authoritative sources into one certifiable framework.

- HIPAA is a law, while HITRUST CSF is a practical framework for complying with that law along with several other standards.
- HITRUST CSF certification does not automatically mean HIPAA compliance. HIPAA has no official certification program.
- Customers may require HITRUST certification, so confirm the target customer's requirements before selling.

## Encryption and Audit Log Requirements

The current Security Rule requires every standard and divides some implementation specifications into required and addressable. Addressable does not mean optional. If reasonable and appropriate, the specification must be used; otherwise an equivalent alternative must be used and the reason documented. Documentation is retained for six years from creation or last effective date, whichever is later.

HHS OCR issued the Security Rule NPRM on December 27, 2024. It was published in the Federal Register on January 6, 2025.

:::caution
This proposal is **not finalized** as of January 1, 2027. Comments were due March 7, 2025. The 2026 Unified Agenda lists RIN 0945-AA22 as Long-Term Actions, with Final Action 07/00/2027. The current Security Rule remains in effect. The items below are proposals and must be reconfirmed from HHS.
:::

Key proposed changes:

- Remove the required/addressable distinction and make all implementation specifications required, with limited exceptions
- Require encryption of ePHI at rest and in transit, with limited exceptions
- Require multi-factor authentication, with limited exceptions
- Require technical controls that monitor relevant system activity in real time. Review activity records as often as reasonable and appropriate for the type of record
- Retain activity records for a reasonable and appropriate period by record type. The current six-year retention applies to documentation
- Conduct vulnerability scans per the risk analysis or at least every six months, whichever is more frequent
- Perform penetration testing at least every 12 months or per the risk analysis, whichever is more frequent

Whether or not the proposal is finalized, encryption at rest and in transit and access logging should be built into new architectures.

## Implications for Healthcare SaaS Architecture

- **Check vendor BAA scope**: Confirm that each service handling PHI is in that vendor's official BAA scope. For AWS, check HIPAA-eligible services; for Azure, in-scope services; for Google Cloud, the BAA infrastructure scope and disable unsupported services.
- **Make encryption the default**: Adopt encryption at rest and in transit as a baseline requirement, separately from the current rule's addressable specifications.
- **Access control and audit logging**: Implement least-privilege PHI access, MFA, centralized audit logging with a SIEM, and a retention policy. See [Data Protection and Workload Security](../../security/data-protection/) and [Security Incident Response](../../security/incident-response/).
- **Consider HITRUST certification**: Confirm early whether the target customer requires HITRUST CSF certification.
- **Manage the subcontractor BAA chain**: Track, as part of contract management, whether a BAA has been executed with every downstream cloud/SaaS vendor your company uses.

## References

- [HHS HIPAA official page](https://www.hhs.gov/hipaa/)
- [HHS Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [AWS HIPAA compliance](https://aws.amazon.com/compliance/hipaa-compliance/)
- [Microsoft Azure HIPAA/HITECH](https://learn.microsoft.com/azure/compliance/offerings/offering-hipaa-us)
- [Google Cloud HIPAA compliance](https://docs.cloud.google.com/docs/security/compliance/hipaa)
- [HITRUST regulatory compliance](https://hitrustalliance.net/regulatory-compliance)
