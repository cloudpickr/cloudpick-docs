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

## Definition of PHI (Protected Health Information)

PHI is individually identifiable health information held or transmitted by a covered entity or business associate, in electronic, paper, or oral form.

- It relates to past, present, or future health, care, or payment for care.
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

Check each vendor's latest official scope page. A BAA covers vendor duties; configuration, access limits, and encryption remain the customer's responsibility.

## Relationship with HITRUST CSF

HITRUST CSF is a security framework operated not by a government body but by a private organization (the HITRUST Alliance), consolidating over 40 security and regulatory standards, including HIPAA, into a single framework.

- HIPAA is a law, while HITRUST CSF is a practical framework for complying with that law along with several other standards.
- Obtaining HITRUST CSF certification does not automatically mean "HIPAA compliance" (since HIPAA has no official certification program to begin with), but HITRUST certification, which involves a third-party audit, is widely used as strong circumstantial evidence of meeting HIPAA requirements.
- A significant portion of US hospitals and many health insurers have adopted HITRUST as a means of vendor evaluation and self-compliance demonstration, so for companies seeking to sell healthcare SaaS to US enterprise customers, HITRUST CSF certification often functions as a de facto market requirement.

## Encryption and Audit Log Requirements

The current HIPAA Security Rule has historically divided safeguards into "Required" and "Addressable" (allowing alternative measures). However, HHS announced a proposed rule (NPRM) in December 2024 (published in the Federal Register in January 2025) that would eliminate this distinction and make most safeguards mandatory.

:::caution
This proposed rule is **not finalized** as of September 2026. After the public comment period closed in March 2025, the target date for the final rule has been pushed back to July 2027, per the OMB Unified Agenda. The items below remain at the proposal stage; whether and when they will actually take effect must be reconfirmed through official HHS announcements.
:::

Key proposed changes:

- Encryption of ePHI at rest and in transit would generally become mandatory (with only limited exceptions)
- Multi-factor authentication (MFA) for access to PHI systems would become mandatory
- Near-real-time automated audit log monitoring, with strengthened log protection controls
- Stronger long-term log retention — the existing six-year retention requirement applies to documentation such as policies and procedures, and the proposal would extend it to cover logs as well
- Vulnerability scans at least every six months, and penetration testing at least annually

Regardless of whether the proposed rule is finalized, encryption at rest and in transit and access logging have already become established industry-standard practices, so it is prudent to build them into new architectures proactively.

## Implications for Healthcare SaaS Architecture

- **Use only eligible services**: Confirm at the design stage that every service through which PHI flows is included on the vendor's BAA-eligible services list.
- **Make encryption the default**: Adopt encryption at rest and in transit as a baseline architectural requirement even where current rules classify it as "addressable." This prepares you for future mandatory requirements.
- **Access control and audit logging**: Implement least-privilege access to PHI, MFA, centralized audit logging (integrated with a SIEM), and a long-term retention policy. For related architecture, see [Data Protection and Workload Security](../../security/data-protection/) and [Security Incident Response](../../security/incident-response/).
- **Consider HITRUST certification**: Since HITRUST CSF certification often becomes a de facto requirement when selling to US healthcare enterprise customers, build a certification roadmap in from the start.
- **Manage the subcontractor BAA chain**: Track, as part of contract management, whether a BAA has been executed with every downstream cloud/SaaS vendor your company uses.

## References

- [HHS HIPAA official page](https://www.hhs.gov/hipaa/)
- [HHS Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [AWS HIPAA compliance](https://aws.amazon.com/compliance/hipaa-compliance/)
- [Microsoft Azure HIPAA/HITECH](https://learn.microsoft.com/azure/compliance/offerings/offering-hipaa-us)
- [Google Cloud HIPAA compliance](https://cloud.google.com/security/compliance/hipaa)
- [HITRUST Alliance](https://hitrustalliance.net/)
