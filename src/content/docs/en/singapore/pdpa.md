---
title: "PDPA (Personal Data Protection Act)"
description: "Covers the overview of Singapore's PDPA, the Transfer Limitation Obligation and the April 2026 guide revision, implications for ASEAN region design, and practical considerations such as DNC."
---

> Last reviewed: October 2026

## Overview

The PDPA (Personal Data Protection Act) is Singapore's general personal data protection law, enacted in 2012. The Personal Data Protection Commission (PDPC) is responsible for administering the Act; under the law, the Infocomm Media Development Authority (IMDA) is designated as the PDPC.

The PDPA sets out obligations including Consent, Purpose Limitation, Notification, Access and Correction, Accuracy, Protection, Retention Limitation, the **Transfer Limitation Obligation**, Accountability, and Breach Notification. The **Data Portability Obligation**, introduced by the 2020 amendments, takes effect when the relevant regulations are issued, according to PDPC guidance, and as of 1 January 2027 it is not yet in force as a compliance obligation.

:::note
The breach notification obligation applies if either of the following is met: (1) the breach is likely to result in significant harm to individuals, or (2) the breach affects 500 or more individuals. Notification to the PDPC must be made no later than three calendar days after determining that the breach is notifiable. Affected individuals are notified at the same time as, or after, the PDPC notification.
:::

For a contravention of the data protection obligations, the PDPC may impose a financial penalty on an organisation. The maximum is 10% of annual turnover in Singapore for an organisation whose annual turnover in Singapore exceeds S$10 million, and S$1 million in any other case. The PDPC describes this as up to S$1 million or 10% of annual turnover, whichever is higher.

## Transfer Limitation Obligation

The Transfer Limitation Obligation in section 26 of the PDPA prohibits an organisation from transferring personal data outside Singapore unless it complies with requirements prescribed under the Act so that the recipient provides a standard of protection comparable to the PDPA. The core point is that protection comparable to the PDPA must continue after the data crosses a border.

The PDPC guide of 14 April 2026 sets out the following methods for meeting the Transfer Limitation Obligation:

- Contracts: contractual terms that impose protection comparable to the PDPA on the recipient
- Specified Certifications: where the recipient organisation holds a certification recognised by the PDPA
- Laws: ascertaining that the recipient is bound by comparable data protection laws
- Binding Corporate Rules (BCRs)

The Personal Data Protection Regulations 2021 and the advisory guidelines revised on 29 April 2026 also state that the transferring organisation is taken to have satisfied the Transfer Limitation Obligation in certain circumstances, including the individual's consent, a transfer reasonably necessary for concluding or performing a contract with the individual, a transfer necessary for the vital interests of individuals or the national interest, data in transit, and personal data that is publicly available in Singapore. The advisory guidelines recommend relying on these circumstances only if legally enforceable obligations or specified certifications cannot be used. The 2026 guide does not present a ministerial list of prescribed countries as a current transfer method.

### 2026 Transfer Guide and Specified Certifications

The PDPC published its guide on cross-border data transfers on **14 April 2026**. The advisory guidelines revised on **29 April 2026** state that specified certifications under the Personal Data Protection Regulations 2021 include Global CBPR and Global PRP. The APEC CBPR and PRP pathway was already in the Personal Data Protection Regulations 2021; the 2026 revision of the guidelines includes the global certifications among the specified certifications.

- A recipient that receives personal data as an organisation (in a controller role) is taken to meet the specified-certification requirement if it holds **Global CBPR or APEC CBPR** certification.
- A recipient that receives personal data as a data intermediary may hold any of **Global CBPR, APEC CBPR, Global PRP, or APEC PRP**.
- Instead of renegotiating contract terms for every transaction, specified certification can be used as one pathway for the Transfer Limitation Obligation. Certification is not the only method that replaces contracts, laws, or BCRs.

:::caution
APEC CBPR and PRP are certification systems operated among participating APEC economies. Global CBPR and PRP are certifications under the Global CBPR and PRP systems and are included among the specified certifications under Singapore's Personal Data Protection Regulations 2021. If the recipient organisation does not hold a specified certification, other methods such as contracts, laws, or BCRs should be considered. The economies participating in the APEC CBPR system are the United States, Mexico, Japan, Canada, Singapore, the Republic of Korea, Australia, Chinese Taipei, and the Philippines.
:::

## Practical Implications for ASEAN Region Design

- **Singapore permits overseas transfers subject to comparable protection.** Indonesia in principle requires in-country management, processing, and storage for public-scope electronic systems, and allows management, processing, or storage outside Indonesia if the storage technology is not available domestically. Vietnam requires domestic companies to store data in Vietnam, and requires foreign companies in specified sectors to store data and establish a branch or representative office if they do not comply after being notified that their service was used for a cybersecurity-law violation and receiving a written request for cooperation. Even if Singapore is used as an ASEAN data hub, storage and transfer rules of each market entered should be checked separately.
- **Determine the transfer method up front when designing region architecture.** In a multi-region structure where data moves among a headquarters, a Singapore region, and affiliates in third countries, deciding at the data-flow stage which method — contract, specified certification, law, BCR, or consent — applies to each leg makes audit response easier.
- **Review a certification schedule early.** CBPR and PRP require verification by an Accountability Agent, so obtaining them needs preparation time. If expansion into multiple ASEAN markets is planned, it is useful to consider certification alongside a contract-based approach.
- **The PDPA definition of organisation does not depend on incorporation or residence in Singapore.** The PDPA defines an organisation whether or not it is formed or recognised under Singapore law, or resident or having an office or place of business in Singapore. The PDPA can apply to activities of collecting, using, or disclosing personal data in Singapore, so it should not be assumed that not placing a region in Singapore takes an organisation outside the Act.

## Practical Considerations: DNC (Do Not Call) and More

Separate from its personal-data-processing obligations, the PDPA includes **DNC (Do Not Call) provisions**. Individuals can register their Singapore telephone number with one or more of three registers to opt out of certain types of marketing contact.

- No Voice Call Register
- No Text Message Register
- No Fax Message Register

Before sending marketing voice calls, text messages, or faxes to a Singapore telephone number (mobile, fixed-line, residential, or business), an organization must check the DNC registers to confirm whether the recipient is registered — **unless it has obtained explicit consent or an exemption/exclusion under the PDPA applies**. Contacting a registered number can be treated as a violation and reported to the PDPC.

:::note
The DNC check obligation is a practical item frequently overlooked by foreign companies (especially in e-commerce, fintech, and SaaS) that run marketing channels targeting Singapore customers — B2C marketing campaigns, outbound call centers, and SMS-based promotions in particular. It is advisable to integrate a DNC check step into CRM and marketing automation pipelines.
:::

## Demonstrating Accountability — DPTM (Data Protection Trustmark) Certification

**DPTM (Data Protection Trustmark)**, developed by the PDPC and IMDA, is a voluntary certification for demonstrating an organisation's accountable personal-data protection practices. IMDA describes it as an **enterprise-wide certification**. In 2025 it was incorporated into Singapore Standard **SS 714:2025**.

- It is not a statutory requirement. The PDPC states that DPTM can be an accountability tool for showing responsible practices to customers, business partners, and the regulator, and that it may serve as a mitigating factor in enforcement after a data breach.
- An organisation that processes personal data in Singapore may consider obtaining DPTM as one way of meeting the PDPA Accountability obligation.
- Certification is carried out by certification bodies appointed by IMDA, and those bodies are overseen by the Singapore Accreditation Council (SAC). Annual surveillance audits apply to maintain certification. The current IMDA guidance does not offer an option to scope certification to a specific business unit only.

## References

- [Individual's Guide to the Do Not Call (DNC) Registry — PDPC](https://www.pdpc.gov.sg/individuals/e-services/how-to-register-with-the-do-not-call-dnc-registry-for-individuals/individuals-guide-to-the-do-not-call-dnc-registry)
- [Organisation's Guide to Singapore's Do Not Call (DNC) Provisions — PDPC](https://www.pdpc.gov.sg/about/do-not-call-registry/do-not-call-registry-for-organisations/organisations-guide-to-singapores-do-not-call-dnc-provisions)
- [The Transfer Limitation Obligation — PDPC](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/the-transfer-limitation-obligation---ch-19-(270717).pdf)
- [Data Protection Trustmark (DPTM) Certification — IMDA](https://www.imda.gov.sg/how-we-can-help/data-protection-trustmark-certification)
- [Accountability Within Industry — PDPC](https://www.pdpc.gov.sg/help-and-resources/2021/09/accountability/accountability-within-industry)
- [Fintech Singapore: PDPA Cross-border Data Transfers (2026) — Global Law Experts](https://globallawexperts.com/pdpa-crossborder-data-transfers-fintech-singapore-2026/)
- [Data Protection & Privacy 2026 - Singapore — Chambers and Partners](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/singapore/trends-and-developments)
- [Data Protection Laws and Regulations 2026 | Singapore — ICLG](https://iclg.com/practice-areas/data-protection-laws-and-regulations/singapore/)
