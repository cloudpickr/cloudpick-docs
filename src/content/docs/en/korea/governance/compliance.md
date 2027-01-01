---
title: "Compliance (Korea)"
description: "A rundown of Korea's cloud compliance certifications and requirements, including ISMS-P, CSAP, and financial-sector regulations."
---

> Last reviewed: September 2026

## Overview

:::note[Prerequisites and related documents]
For the **general principles of compliance** — the shared responsibility model, automating compliance operations, and so on — see global [Compliance](../../../governance/compliance/) first. This document focuses on the **Korea regulatory layer** (ISMS-P, CSAP, etc.) that sits on top of them.
:::

Adopting cloud in Korea requires meeting Korea-specific certifications and regulations in addition to international ones such as ISO 27001 and SOC 2. The **general principles of compliance** — the shared responsibility model, automating compliance operations, and so on — are covered in [Compliance](../../../governance/compliance/); this document is the **Korea regulatory layer** that sits on top of those principles.

## ISMS-P (Personal Information & Information Security Management System)

- **Legal basis**: Network Act, Personal Information Protection Act
- **Operated by**: [KISA (Korea Internet & Security Agency) ISMS-P Portal](https://www.isms-p.or.kr/)
- **Scope**: Information and communications service providers with annual ICT-sector revenue of KRW 10 billion or more, or an average of 1 million or more daily users, among other criteria (the KRW 150 billion revenue or revenue-equivalent threshold applies separately to categories such as tertiary general hospitals and universities with 10,000 or more students; mandatory entities may choose between ISMS and ISMS-P)
- **Validity**: 3 years, with annual follow-up audits
- **Cloud impact**: When storing or processing sensitive information in the cloud, organizations must use regions within the vendor's ISMS-P certification scope

Official vendor pages:

- [AWS K-ISMS](https://aws.amazon.com/compliance/k-isms/)
- [Azure K-ISMS](https://learn.microsoft.com/azure/compliance/offerings/offering-korea-k-isms)
- [Google Cloud K-ISMS](https://cloud.google.com/security/compliance/k-isms)
- OCI: check Korea ISMS (formerly K-ISMS) and current certification status on the [Oracle Compliance page](https://www.oracle.com/corporate/cloud-compliance/)

### Key differences: ISMS-P vs. ISO 27001

| Category | ISMS-P | ISO 27001 |
| --- | --- | --- |
| **Scope** | Must fully satisfy all 80+21 (101 total) criteria | Organizations can choose their scope (Statement of Applicability allows "not applicable") |
| **Privacy** | Included (21 requirements across personal data processing stages) | Not included (requires separate ISO 27701) |
| **Nature** | Legally mandatory in Korea for certain entities (may choose ISMS or ISMS-P) | Voluntary international certification |
| **Common ground** | Both audit business processes (policy, personnel, change management), not just technology | ← Same |

## CSAP (Cloud Security Assurance Program)

- **Legal basis**: Article 23-2 of the Cloud Computing Act
- **Operated by**: [KISA CSAP Portal](https://www.isms-p.or.kr/sysm/intro/selectSysmVrtlDetail.do) ([KISA overview](https://www.kisa.or.kr/1050603))
- **Scope**: Any CSP seeking to provide cloud services to Korean public sector agencies
- **Tier system** (three-tier High/Medium/Low system fully in effect since 2024):

| Tier | Target systems | Requirements |
| --- | --- | --- |
| **High** | Systems related to national security, diplomacy, and other critical national interests; internal administrative systems of government agencies | Strict — physical network separation, domestic region, domestic personnel operation |
| **Medium** | General public-sector systems that process personal information or important information | Relaxed compared to High tier — e.g., logical network separation |
| **Low** | Public data systems that contain no personal information (accessible to global CSPs) | Minimum security requirements |

**Global CSP CSAP certification status (as of January 2027):**

| Vendor | Tier | Region | Reference |
| --- | --- | --- | --- |
| AWS | Low-tier | Seoul `ap-northeast-2` | [AWS CSAP announcement](https://aws.amazon.com/blogs/security/aws-achieves-cloud-security-assurance-program-csap-low-tier-certification-in-aws-seoul-region/) |
| Azure | Low-tier | Korea Central / South | [Azure CSAP](https://learn.microsoft.com/azure/compliance/offerings/offering-korea-csap) |
| Google Cloud | Low-tier | Seoul `asia-northeast3` | [Google Cloud CSAP](https://cloud.google.com/security/compliance/csap) |
| OCI | — (check official page) | Seoul, Chuncheon | [Oracle Compliance](https://www.oracle.com/corporate/cloud-compliance/) |

:::note
Following the release of N²SF (National Network Security Framework) 1.0 in September 2025, CSAP is undergoing integration with its tiered security system, and a unified public cloud verification system led by the NIS — jointly announced by MSIT and NIS in April 2026, while honoring the 5-year validity of existing CSAP certifications — is scheduled for full implementation in the second half of 2027. Check the [KISA ISMS-P & CSAP Portal](https://www.isms-p.or.kr/) and [NCSC](https://www.ncsc.go.kr) for the latest status before adoption.
:::

:::note
Detailed requirements per CSAP tier, hyperscaler and domestic CSP certification status, and developments toward the National Intelligence Service's unified verification system planned for 2027 are covered in depth in [CSAP (Cloud Security Assurance Program)](../../../korea/security/csap/).
:::

## Financial Sector Regulations

The financial sector is subject to additional regulations.

- **Electronic Financial Transactions Act / Electronic Financial Supervision Regulation** — safety requirements for financial institutions using cloud services
- **Financial Security Institute (FSI)** — publishes cloud usage guidelines for the financial sector and provides security consulting
- **Network separation (mang-bunri) regulation** — internal business networks must in principle be separated from external internet networks. Following the Financial Sector Network Separation Improvement Roadmap (August 2024), the amended Enforcement Rules of the Regulation on Supervision of Electronic Financial Activities took effect on April 20, 2026, allowing SaaS services evaluated by FSI on internal business networks, while workloads processing unique identification information or personal credit information remain excluded from this exception (see [Network Separation and Isolation](../../security/network-isolation/))

Official resources:

- [FSI Cloud Usage Guide](https://www.fsec.or.kr/) (use the consolidated index)
- [Financial Services Commission (FSC)](https://www.fsc.go.kr/)

## References

- [KISA ISMS-P & CSAP Portal](https://www.isms-p.or.kr/) / [KISA CSAP Overview](https://www.kisa.or.kr/1050603)
- [MSIT and NIS Plan to Streamline Entry Procedures for Public Cloud Market](https://msit.go.kr/eng/bbs/view.do?bbsSeqNo=42&mId=4&mPid=2&nttSeqNo=1249&sCode=eng&searchOpt=ALL)
- [FSC Press Release on Amended Electronic Financial Supervision Enforcement Rules (Apr 20, 2026)](https://www.fsc.go.kr/no010101/86745)
- [Personal Information Protection Commission](https://www.pipc.go.kr/)
- [Financial Security Institute](https://www.fsec.or.kr/)
- [AWS K-ISMS](https://aws.amazon.com/compliance/k-isms/) / [AWS CSAP](https://aws.amazon.com/compliance/csap/)
- [Azure K-ISMS](https://learn.microsoft.com/azure/compliance/offerings/offering-korea-k-isms) / [Azure CSAP](https://learn.microsoft.com/azure/compliance/offerings/offering-korea-csap)
- [Google Cloud K-ISMS](https://cloud.google.com/security/compliance/k-isms) / [Google Cloud CSAP](https://cloud.google.com/security/compliance/csap)
