---
title: "Network Separation and Isolation (Korea)"
description: "Covers network separation (mang-bunri) regulation in Korea's financial and public sectors, and cloud network isolation strategy."
---

> Last reviewed: September 2026

## Overview

Network separation (mang-bunri, 망분리) is a security regulation that physically or logically separates the business network from the internet to block external intrusion and information leakage. In finance, the Electronic Financial Supervision Regulation requires internal business systems and data centers to be separated from external networks. The public sector has applied a network separation policy since 2006. The National Cybersecurity Basic Guidelines, as amended in May 2026, deleted the article on separating internal and internet networks and introduced tier-based security controls (N²SF).

However, as cloud, SaaS, and generative AI have become essential to daily operations, uniform physical separation has increasingly been criticized as an obstacle to efficiency and innovation, and **regulatory easing has been underway in earnest on both the financial and public-sector fronts since 2024**. This document covers the latest roadmap on both tracks, the impact on cloud/AI adoption, and how regulatory requirements map to architecture.

:::note
For **how to think about** network separation — the essential distinction between "separation" and "controlled connection," why the assumption "we did network separation, so we're safe" is dangerous, the trade-offs between physical and logical separation, and cloud isolation implementation patterns — see the general document [Network Segregation and Isolation](../../../security/network-isolation/). This document is the **Korea regulatory layer** that sits on top of those principles.
:::

## Easing Network Separation in Finance — The Financial Sector Network Separation Improvement Roadmap

### Background and Announcement

On August 13, 2024, the Financial Services Commission (FSC) announced the "Financial Sector Network Separation Improvement Roadmap." Its three core directions are:

1. Allowing financial companies to use **generative AI**
2. Substantially expanding the scope of permitted **cloud-based SaaS** usage
3. Improving financial companies' **research and development (R&D) environments** (easing physical restrictions and permitting pseudonymized data)

### Phased Implementation

The roadmap first permits use through a regulatory sandbox and then writes proven items into the rules.

- **Phase 1 sandbox** — permits generative AI and broader SaaS use, including processing of pseudonymized data
- **Phase 2 sandbox** — announced as a plan to extend to direct processing of personal credit information once Phase 1 results and safety are verified
- **April 20, 2026** — amended enforcement rules of the Electronic Financial Supervision Regulation took effect, **recognizing SaaS use as an exception to network separation** when no unique identifiers or personal credit information are processed

### Conditions and Exceptions

The easing is not unconditional; it applies to institutions that put substitute controls in place. Since June 2026, financial companies selected through review can use AI and SaaS for security purposes under a no-action letter. In November 2026, the FSC announced a task force on fully lifting network separation rules. As of January 1, 2027, the network separation obligation itself remains in force.

- SaaS must pass a **security assessment** by an incident response body such as the Financial Security Institute.
- Companies must run their own risk assessment, obtain information security committee approval, apply substitute controls, and **assess implementation every six months**, reporting to the committee chaired by the CISO.
- **The SaaS exception does not apply when unique identifiers or personal credit information are processed.** Using pseudonymized data requires a separate innovative financial service designation.

:::caution
Easing network separation in the financial sector does not mean "SaaS and generative AI can now be used freely." The SaaS exception applies only to services that have passed assessment and to work that does not process unique identifiers or personal credit information. For generative AI at work, confirm at the design stage whether it falls under this exception or needs a sandbox designation.
:::

## Restructuring Network Separation in the Public Sector — The National Network Security Framework (N²SF)

### Concept

The National Network Security Framework (N²SF) is a public-sector security framework led by the NIS. Rather than uniform physical network separation, it **applies differentiated protection levels according to information sensitivity**. It classifies work information into Classified (C), Sensitive (S), and Open (O) tiers and applies security controls by tier so that cloud and external AI can be used. Remote Browser Isolation (RBI), Data Loss Prevention (DLP), and Zero Trust technologies can be considered as means of implementing these controls.

The NIS published version 1.0 of the security guidelines in September 2025. The National Cybersecurity Basic Guidelines, as amended on May 1, 2026, deleted Article 40 (separation of internal and internet networks) and added articles on classifying work information and on N²SF security controls. Institutions may block or separate communication between domains or systems of different tiers.

### Structure of Guideline 1.0

- **Classification tiers**: Class C (classified), Class S (sensitive), Class O (open). Institutions classify work information by business function
- **Security controls**: 6 major domains (authorization / authentication / separation-isolation / control / data / information assets), covering 274 items
- **Application process**: preparation → C/S/O classification → threat identification → establishing security measures → adequacy assessment and adjustment (5 stages)
- **Information service models**: provides security design frameworks for 11 scenario types, including generative AI use, external cloud use, and wireless work environments

This represents a shift in the underlying policy question — from the binary "separated or not" to "what level of control is required."

### Pilot Programs and Rollout Schedule

- **2025**: Pilot projects covered areas such as public-private partnership cloud environments and work environments based on large-scale AI. The Korea Internet & Security Agency (KISA) published a casebook of the pilots in April 2026.
- **2026**: In a KRW 4.5 billion adoption support program (6 projects), KISA selected six consortia of public institutions and security companies. Support was planned to run through December 2026. KISA also announced a separate pilot for central administrative agencies.

### Differences from the Existing Network Separation Model

| Category | Existing network separation | N²SF |
| --- | --- | --- |
| Separation method | Uniform physical separation | Tailored security by information tier (C/S/O) |
| Trust model | Trust based on the internal network | Tier-based controls, oriented toward Zero Trust |
| Cloud/generative AI use | Restricted in principle | Enabled with tier-specific security controls |
| Transition approach | — | Gradual transition based on each institution's system scale and budget |

:::note
Transitioning to N²SF is not a single switch to flip but a phased effort following each institution's own roadmap. It is advisable to settle the purpose of use, target systems, and budget plan before adoption.
:::

## Mapping Regulatory Requirements

| Regulation/standard | Requirement | Cloud approach |
| --- | --- | --- |
| **Electronic Financial Supervision Regulation** (finance) | Separation of internal business systems from external networks, physical separation of data centers (cloud data centers are exempt once procedures are completed) | Complete the cloud-use procedures + VPC separation + Private Subnet + dedicated line |
| **CSAP High tier** (public sector) | Physical zone separation | Use dedicated public-sector infrastructure |
| **CSAP Medium tier** (public sector) | Physical zone separation + access control | A CSP with a physically separated public-sector zone |
| **ISMS-P** (all industries) | Network separation, access control, encryption | Security Group + NACL + VPC Endpoint + TLS |
| **N²SF 1.0 (National Network Security Framework)** | Tiered security by C/S/O classification, 274 security control items | Tiered VPC separation + controlled inter-tier communication + mapping to the 6 major domains |

## Where Should Your Organization Start

The right starting point depends on your regulatory requirements.

| Your situation | First step | Target architecture |
| --- | --- | --- |
| **CSAP High tier (physical separation)** | Review dedicated public-sector infrastructure | High-tier criteria not yet in the notice; confirm requirements through the NIS security review |
| **CSAP Medium tier (physical separation)** | Identify CSPs with a physically separated public-sector zone | Public-sector zone + Private Link + dedicated line |
| **CSAP Low tier / ISMS-P** | Public cloud that holds the required certification | Apply standard cloud security best practices |
| **N²SF Class C (confidential)** | Dedicated public-sector infrastructure or an air-gapped environment | Complete internet blocking, domestic personnel operation |
| **N²SF Class S (sensitive)** | VPC isolation + dedicated line + enhanced access control | Meets the security controls for the Sensitive tier |
| **N²SF Class O (open)** | Public cloud with baseline security | Meets minimum security requirements |

:::note
Most organizations don't have all systems at the same tier. The core of N²SF is classifying systems by tier and applying a proportional isolation level to each. Rather than "everything at the highest tier" or "everything public," a mixed configuration is the realistic outcome. For implementation patterns by isolation level (VPC separation, private subnets, dedicated lines, air-gaps), see [Network Segregation and Isolation](../../../security/network-isolation/).
:::

## Impact on Cloud, SaaS, and Generative AI Adoption

- **Financial sector**: before using SaaS within the internal business network, first confirm that the service has been assessed by an incident response body such as the Financial Security Institute. For generative AI, also check whether a sandbox designation is needed. Systems that process unique identifiers or personal credit information in the cloud must in principle be located in Korea, so the architecture should be split based on data classification.
- **Public sector**: the article on separating internal and internet networks has been deleted from the basic guidelines, but blocking or separating domains of different tiers remains an available control. Finish classifying work information first, then plan the transition order by system and the period of parallel operation with the existing separated networks.
- **Common thread**: both tracks are conditional easing, not "full openness." Finance presupposes assessment and substitute controls, while the public sector presupposes classification and security controls. Checking CSAP certification status (see the [CSAP document](../csap/)) alongside eligibility for network separation easing is a practical checkpoint.

## References

- [Electronic Financial Supervision Regulation (Financial Services Commission)](https://www.law.go.kr/%ED%96%89%EC%A0%95%EA%B7%9C%EC%B9%99/%EC%A0%84%EC%9E%90%EA%B8%88%EC%9C%B5%EA%B0%90%EB%8F%85%EA%B7%9C%EC%A0%95)
- [CSAP Cloud Security Assurance Program (KISA)](https://www.isms-p.or.kr/sysm/intro/selectSysmVrtlDetail.do)
- [National Cybersecurity Basic Guidelines (amended May 2026, PDF, Korean) — NIS](https://www.ncsc.go.kr/template/resources/file/nis_guide_lines_2023_1_31.pdf)
- [Enforcement Rules of the Electronic Financial Supervision Regulation (Financial Supervisory Service)](https://www.law.go.kr/%ED%96%89%EC%A0%95%EA%B7%9C%EC%B9%99/%EC%A0%84%EC%9E%90%EA%B8%88%EC%9C%B5%EA%B0%90%EB%8F%85%EA%B7%9C%EC%A0%95%EC%8B%9C%ED%96%89%EC%84%B8%EC%B9%99)
- [[Press release] "Financial Sector Network Separation Improvement Roadmap" announced — Financial Services Commission](https://www.fsc.go.kr/no010101/82885)
- [[Press release] SaaS permitted in internal business networks (April 20, 2026) — Financial Services Commission](https://www.fsc.go.kr/no010101/86745)
- [Financial Cloud Guide A to Z Part 2 – R&D network exceptions and the network separation improvement roadmap — AWS Tech Blog](https://aws.amazon.com/ko/blogs/tech/financial-cloud-guide-a-to-z-part2/)
- [[Press release] Financial security overhaul including the task force on lifting network separation (November 5, 2026) — Financial Services Commission](https://www.fsc.go.kr/no010101/88086)
- [[Press release] Consortia selected for the 2026 N²SF adoption support program — KISA](https://www.kisa.or.kr/402/form?postSeq=2600)
- [N2SF pilot casebook — KISA](https://www.kisa.or.kr/20604/form?lang_type=KO&postSeq=23171)
