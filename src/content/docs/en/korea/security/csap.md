---
title: "CSAP (Cloud Security Assurance Program)"
description: "An overview of Korea's CSAP (Cloud Security Assurance Program), its tier system, and vendor-by-vendor certification status."
---

> Last reviewed: September 2026

## Overview

CSAP (Cloud Security Assurance Program, 클라우드서비스 보안인증제) is a certification program that verifies the security level of private cloud services supplied to Korean public institutions. The Korea Internet & Security Agency (KISA) is the certifying body, and assessments are performed by KISA and designated evaluation bodies. Under the National Cybersecurity Basic Guidelines as amended in May 2026, public institutions must use private cloud services registered on the National Intelligence Service's (NIS) list of cloud services eligible for adoption (schools excepted).

Certification is categorized by service type: IaaS, SaaS (standard/simplified), and DaaS. It is valid for five years, with a follow-up assessment every year. A January 2023 amendment to the MSIT notice introduced a **three-tier High/Medium/Low system**, but the current notice contains only the Low-tier criteria. Until the High and Medium tiers take effect, providers can still apply for the existing type-based certifications.

:::caution
In April 2026, the Ministry of Science and ICT (MSIT) and the NIS jointly announced that they would restructure the CSAP system into a unified, NIS-led verification framework. The tier system and certification status below were checked on January 1, 2027. Procedures will change after full implementation, planned for the second half of 2027. See [2026 Restructuring — Toward a Unified NIS Verification System](#2026-restructuring--toward-a-unified-nis-verification-system) for details.
:::

## Tier System (High/Medium/Low)

| Tier | Target systems | Key requirements |
| --- | --- | --- |
| **High** | Systems containing information on major national interests (security, defense, diplomacy) or sensitive information such as investigations and trials, and systems running internal administrative work | Physical zone separation. Certification criteria not yet in the notice |
| **Medium** | Systems that contain or operate non-public work data | Physical zone separation. Certification criteria not yet in the notice |
| **Low** | Systems operating open public data that contains no personal information | Physical or logical zone separation. Introduced in January 2023, 64 controls (30 for SaaS) |

The target systems and zone separation methods in the table follow the system criticality criteria (Annex 4) of the National Cybersecurity Basic Guidelines. For private clouds used by public institutions, **data and administrative personnel must be located in Korea** regardless of tier. CSAP also requires **validated national-standard cryptography** for encrypting important data. Because the High and Medium tiers need physical zone separation, a configuration that uses shared global region infrastructure as-is is unlikely to meet them.

## Vendor Certification Status

### Hyperscalers

| Vendor | Certified tier | Date obtained | Notes |
| --- | --- | --- | --- |
| Microsoft Azure | Low (IaaS) | November 20, 2024 | First global CSP to obtain certification |
| Google Cloud | Low | January 22, 2025 | Covers IaaS and PaaS in the Seoul region |
| AWS | Low | March 28, 2025 | Covers the Seoul region. Valid until March 27, 2030 |
| OCI (Oracle) | No certification found | — | Not in KISA's list of issued certificates (checked January 1, 2027) |

AWS, Azure, and Google Cloud all obtained Low-tier certification between November 2024 and March 2025. The Low tier targets open data systems that contain no personal information. Note that it cannot be applied to systems handling non-public work data.

### Domestic CSPs

| Vendor | Status |
| --- | --- |
| Naver Cloud | Holds IaaS certification (valid until February 23, 2027), plus SaaS and DaaS certifications |
| KT Cloud | Holds IaaS certification for public institutions (valid until October 19, 2031), plus DaaS certification |
| NHN Cloud | Holds two IaaS certifications (valid until December 12, 2027 and February 26, 2030), plus DaaS certification |
| Samsung SDS | Holds IaaS certification for Samsung Cloud Platform (valid until August 27, 2029), plus DaaS certification |
| Kakao Cloud | Holds IaaS certification for public institutions (valid until June 8, 2031) |

:::note
The status above reflects KISA's list of issued certificates as checked on January 1, 2027. CSAP certificates are issued **per service and certification scope**, not for a provider as a whole. Before signing a contract, check that the service you plan to use is in scope and whether the certificate expires during the contract term.
:::

## 2026 Restructuring — Toward a Unified NIS Verification System

On April 20, 2026, MSIT and the NIS jointly announced a restructuring of the public-sector cloud security verification system. The key points are as follows.

- The process of obtaining CSAP and then undergoing a separate NIS security verification will be merged into **a single NIS-led verification**.
- For the private sector, MSIT plans to fold cloud security certification into its ISMS certification system and run it as a **voluntary certification**.
- A Public-Private Verification Review Committee of agency staff and industry, academic, and research experts will review the fairness of verification results. The expertise of existing CSAP evaluation bodies will also carry over into the new system.
- After a revision of the National Cloud Computing Security Guidelines and a one-year grace period, **full implementation is planned for the second half of 2027**. CSAP certifications obtained before implementation **keep their full validity period**.

The joint announcement targeted the first half of 2026 for the guideline revision. Check NIS and MSIT notices for the final revision and detailed procedures. The current CSAP notice (MSIT Notice No. 2023-4) remains in force as of January 1, 2027.

## Considerations for Public-Sector Adoption

- **Tier selection is based on system criticality.** Because Low-tier certified services cannot be used for systems handling personal data or non-public work data, organizations should finalize their data classification and target tier early in adoption.
- **Physical zone separation requirements** (High/Medium tiers) directly affect architecture design. Since it is often difficult to port a hyperscaler's standard global architecture as-is, confirm domestic-region and dedicated-infrastructure options in advance.
- **Check SaaS together with its underlying IaaS.** In addition to the SaaS's own certification, review the certification scope and validity period of the IaaS it runs on.
- **In anticipation of post-2027 procedural changes**, when planning new procurement contracts or long-term certification roadmaps, it is safer to also factor in the transition timeline toward the unified NIS verification system.
- CSAP certification does not replace a procurement contract. Services selected as digital services can be found in the [Digital Service Support System](https://www.digitalmarket.kr) and contracted directly, or purchased by catalog contract on the Public Procurement Service's Digital Service Mall.

## References

- [Notice on Security Certification of Cloud Computing Services — Korean Law Information Center](https://www.law.go.kr/%ED%96%89%EC%A0%95%EA%B7%9C%EC%B9%99/%ED%81%B4%EB%9D%BC%EC%9A%B0%EB%93%9C%EC%BB%B4%ED%93%A8%ED%8C%85%EC%84%9C%EB%B9%84%EC%8A%A4%EB%B3%B4%EC%95%88%EC%9D%B8%EC%A6%9D%EC%97%90%EA%B4%80%ED%95%9C%EA%B3%A0%EC%8B%9C)
- [CSAP certificates issued — KISA](https://www.isms-p.or.kr/sttus/vrtl/selectVrtlCrtfctList.do)
- [Joint announcement on unified public cloud security verification — MSIT](https://msit.go.kr/eng/bbs/view.do?bbsSeqNo=42&mId=4&mPid=2&nttSeqNo=1249&sCode=eng)
- [National Cybersecurity Basic Guidelines (amended May 2026, PDF, Korean) — NIS](https://www.ncsc.go.kr/template/resources/file/nis_guide_lines_2023_1_31.pdf)
- [Cloud Security Assurance Program (CSAP) — Korea Internet & Security Agency (KISA)](https://www.kisa.or.kr/1050603)
