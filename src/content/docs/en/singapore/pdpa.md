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

### April 2026 Guide Revision — Streamlining the CBPR/PRP Certification Pathway

On **April 14, 2026**, the PDPC issued a revised guide on cross-border data transfers. This reflects the regulator's expectations in line with the concurrently effective PDPA Amendment Regulations 2026, and its key feature is a **reorganization of the full set of recognized transfer mechanisms** to align with the latest regulations. The CBPR/PRP certification pathway itself **has already existed since it was first recognized in June 2020 and reflected in regulations in February 2021**, and this revision reorganizes the overall framework, including that pathway.

- A recipient organization (acting as a controller) holding **APEC CBPR (Cross-Border Privacy Rules) certification** is deemed to satisfy the Transfer Limitation Obligation.
- A recipient organization (acting as a data intermediary) holding **APEC PRP (Privacy Recognition for Processors) certification** is likewise deemed to satisfy the requirement. A data intermediary need hold either CBPR or PRP, or both.
- Instead of negotiating and reviewing individual contracts (similar to SCC-style clauses) for every transaction, a route where **certification alone establishes the legal basis for a cross-border transfer** is clearly laid out.

:::caution
CBPR and PRP are certification schemes recognized only among APEC member economies. Where the destination country or company does not participate in the APEC CBPR/PRP certification system, existing mechanisms such as contractual clauses or BCRs still need to be used. Major economies including the US, Korea, and Japan participate in the APEC CBPR system, so it is worth evaluating the practical benefit of this certification route when designing cross-border data transfers with these jurisdictions.
:::

## Practical Implications for ASEAN Region Design

- **Singapore takes an open transfer policy.** Unlike neighboring countries such as Indonesia and Vietnam, which are strengthening data localization (mandatory domestic storage), Singapore maintains a principles-based approach of "transfers are permitted once comparable protection is confirmed." It is therefore worth using Singapore as an ASEAN data hub while separately verifying the localization rules of each individual market you enter.
- **Determine the transfer mechanism up front when designing region architecture.** If you operate a multi-region structure where data moves between a headquarters, a Singapore region, and third-country affiliates, deciding in advance — at the data-flow-diagram stage — which mechanism (contractual clauses, CBPR/PRP certification, or consent) applies to each leg makes audit response far easier.
- **Review a certification roadmap early.** CBPR/PRP are not self-certifications; they require assessment by an APEC-accredited Accountability Agent, so obtaining them takes considerable lead time. If you plan to expand into multiple ASEAN markets, it is advantageous to pursue certification early alongside a contract-based approach.
- **The PDPA has extraterritorial reach.** A foreign company that is not based in Singapore but collects or processes the personal data of individuals in Singapore (for example, a SaaS offering targeted at Singapore customers) can still be subject to the PDPA, so it should not be assumed that simply "not placing a region in Singapore" removes you from its scope.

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
