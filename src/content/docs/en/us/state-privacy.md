---
title: "The State Privacy Law Landscape"
description: "Covers the absence of a federal comprehensive privacy law in the US, the common requirements shared across 20-plus state privacy laws, and multi-state compliance architecture."
---

> Last reviewed: September 2026

## Overview

The United States has **no federal comprehensive personal-data-protection law** comparable to the EU's GDPR. Instead, while sector-specific federal laws such as HIPAA (healthcare), GLBA (finance), and COPPA (children) operate individually, regulation of general consumer personal data has been left to each state to legislate independently. As a result, as of January 2027, more than 20 states are enforcing their own (though substantially similar) privacy laws, leaving companies in a "patchwork" structure where requirements must be checked individually for every state in which they do business. This document summarizes the background to this structure, the common requirements shared across the major state laws currently in effect, and the implications for designing a multi-state compliance architecture.

## The Absence of a Federal Comprehensive Law

Several attempts have been made to enact a federal comprehensive privacy law, but none has been enacted.

- **ADPPA (American Data Privacy and Protection Act, H.R.8152, introduced in the 117th Congress in 2022)**: passed the House Energy and Commerce Committee by a vote of 53–2 but was never brought to a floor vote, and died with the end of the 117th Congress.
- **APRA (American Privacy Rights Act, H.R.8818, introduced in the 118th Congress in 2024)**: was referred to the House Energy and Commerce Committee and died with the end of the 118th Congress without a committee vote.
- **SECURE Data Act (H.R.8413, introduced in the 119th Congress in April 2026)**: contains a provision preempting state laws that relate to its provisions, and was referred to the House Energy and Commerce and Judiciary Committees. It dies if not enacted before the 119th Congress ends on January 3, 2027.

As of January 1, 2027, no federal comprehensive law has been enacted, and state legislation and enforcement by state Attorneys General effectively remain the center of US privacy regulation.

:::note
The absence of a federal comprehensive law does not mean a regulatory vacuum. Sector-specific federal laws — healthcare ([HIPAA](../hipaa/)), finance (GLBA), children's online information (COPPA), and credit information (FCRA) — remain in effect and apply alongside state laws.
:::

## Status of State Privacy Laws in Effect (as of January 2027)

As of January 1, 2027, the **21 states** in the table below have comprehensive consumer privacy laws in effect. Alabama (May 1, 2027) and Vermont (January 1, 2028) have enacted laws whose effective dates have not yet arrived.

| State | Law | Effective date |
| --- | --- | --- |
| California | CCPA (2018) / CPRA amendment (2023) | 1/1/2020 / 1/1/2023 |
| Virginia | VCDPA | 1/1/2023 |
| Colorado | CPA | 7/1/2023 |
| Connecticut | CTDPA | 7/1/2023 |
| Utah | UCPA | 12/31/2023 |
| Oregon, Texas (TDPSA), Montana | Individual state laws | 7/1/2024 / 7/1/2024 / 10/1/2024 |
| Delaware, Iowa, Maryland, Minnesota, Nebraska, New Hampshire, New Jersey, Tennessee | Individual state laws | During 2025 |
| Indiana, Kentucky, Rhode Island / Oklahoma, Louisiana | Individual state laws | 1/1/2026 / 1/1/2027 |

:::caution
The exact number and list of states in effect varies slightly across law-firm trackers and organizations such as the IAPP, depending on when the count was taken and how "comprehensive law" is defined. State legislation continues — Oklahoma, Alabama, Louisiana, and Vermont enacted laws in 2026 — so the effective date should be reconfirmed with the relevant state Attorney General's office or a current tracker before entering a given state.
:::

## CCPA/CPRA — The De Facto Baseline

California was the first US state to enact a consumer privacy law (2018), and the 2023 CPRA amendment brought it requirements close to the GDPR (expanded rights, a new regulator), making it a reference model for other states' legislation. Its enforcement body, the **CPPA (California Privacy Protection Agency, publicly branded CalPrivacy)**, is a dedicated privacy regulator — a rarity among US states.

The latest amended regulations, effective January 1, 2026, include the following.

- **Expanded scope of Sensitive Personal Information**: includes neural data — though this addition stems not from the 2026 regulations but from a **statutory amendment effective January 1, 2025**
- **Regulation of Automated Decision-Making Technology (ADMT)**: since **January 1, 2027**, businesses that use ADMT for significant decisions about financial or lending services, housing, education, employment, or healthcare must comply with pre-use notice, opt-out, and access requirements (with certain exceptions)
- **Cybersecurity audits and risk assessments**: risk-assessment obligations apply from January 1, 2026, and ongoing processing that began earlier must be assessed by December 31, 2027. Cybersecurity audit certifications first fall due on April 1 of **2028, 2029, or 2030**, depending on revenue
- **Strengthened service-provider contract requirements**: contracts must prohibit use beyond the specified purpose and require CCPA compliance; the regulations cite assistance with audits, risk assessments, and ADMT requirements as examples of what a contract may require

California brought a series of large enforcement actions in 2026. In May, the **California Attorney General (Rob Bonta)**, together with several district attorneys, announced a **$12.75 million settlement with GM** over the sale of drivers' location and driving data, the largest CCPA penalty at the time of the announcement. The CPPA fined PlayOn Sports $1.10 million in March and FedEx $2.975 million in November. In December, the two agencies and seven other state Attorneys General launched a joint sweep targeting noncompliance with opt-out signals such as the GPC.

## Common Requirements

Specific provisions vary by state, but because many state laws are modeled on either the Virginia VCDPA or the California CPRA, the following requirements are broadly shared.

- **Consumer rights**: access, correction, deletion, portability, and opt-out — most require a response within 45 days (extendable by an additional 45 days)
- **Three categories of opt-out rights**: opt-out from targeted advertising, the sale of personal information, and profiling that produces legal or otherwise significant effects
- **Sensitive information handling**: race/ethnicity, religion, health diagnoses, sexual orientation, immigration status, biometric/genetic information, precise geolocation, and information about children under 13 are separately classified as "sensitive information." Many states — including VCDPA and CPA states — require **opt-in (prior consent)** for processing sensitive information, contrasting with the opt-out default that applies to general personal information
- **Prohibition of dark patterns**: consent obtained through interface designs that impede or distort consumer choice (dark patterns) is not valid consent, with explicit provisions in laws such as Texas's TDPSA
- **Duty to recognize Universal Opt-Out Mechanisms (UOOM)**: as of January 2027, 13 states — California, Colorado, Connecticut, Delaware, Maryland, Minnesota, Montana, Nebraska, New Hampshire, New Jersey, Oregon, Texas, and Louisiana — require automatic recognition and processing of browser-level opt-out signals, most notably the **Global Privacy Control (GPC)**. States whose laws are modeled on Virginia's, such as Virginia, Utah, Iowa, Kentucky, and Tennessee, do not have this requirement. California's Opt Me Out Act requires browsers to include a built-in opt-out signal from January 1, 2027
- **Cure period**: many states grant an initial cure period (e.g., 30 days) for early violations, but the mandatory cure periods have ended in Colorado (January 1, 2025) and Oregon (January 1, 2026), making immediate enforcement possible

## A Healthcare-Specific Case — Washington State's My Health My Data Act (MHMDA)

Washington's MHMDA (enacted 2023, with most provisions effective March 31, 2024) is a separate law regulating **health-related consumer data not covered by HIPAA**, and it differs in character from a general privacy law.

- Requires publishing a separate "Consumer Health Data Privacy Policy," as a standalone document free of marketing language
- Requires affirmative consent when collecting new categories of data or changing the purpose of use
- Prohibits using a geofence within 2,000 feet of in-person healthcare facilities to identify or track consumers, collect health data, or send related ads or notifications
- Recognizes a **private right of action** — violations are treated as violations of the Washington State Consumer Protection Act (CPA), so in addition to enforcement by the state Attorney General, consumers may sue directly. They can recover actual damages, which a court may increase up to threefold (with increased damages capped at $25,000). The figure of up to $7,500 per violation is a civil penalty paid to the state, not a cap on damages

Because MHMDA defines "health data" more broadly than HIPAA, it is risky to assume that HIPAA compliance alone is sufficient for healthcare and wellness apps.

## Structural Differences from GDPR

| Category | GDPR | Typical US state privacy law |
| --- | --- | --- |
| Scope | Extraterritorial application when offering goods or services to, or monitoring, data subjects in the EU, under a single law | Based on state-specific revenue/data-volume thresholds, with the law itself varying by state |
| Consent model | In principle requires a lawful basis for processing, with opt-in required in many situations | In principle **opt-out** — businesses may process after providing notice (with sensitive information as an exceptional opt-in case) |
| Regulator | Each member state's DPA plus the EDPB | Mostly enforced by state Attorneys General; only California has a dedicated agency (the CPPA) |
| Private right of action | Broadly recognized | Most states leave enforcement exclusively to the Attorney General; only a few, such as California (limited to data breaches) and Washington's MHMDA, recognize a private right of action |
| Penalty scale | Up to €20 million or 4% of global annual revenue, whichever is higher | Varies by state (e.g., TDPSA violations are capped at $7,500 per violation, but the Texas Attorney General has secured $1.4 billion from Meta in a suit under other laws such as the state's biometric identifier act (CUBI), and $1.375 billion from Google in suits over location and biometric data) |

The core difference is that **the US still operates fundamentally on an "opt-out plus notice" model**. Unlike GDPR, it does not require a lawful basis for the processing itself; the default structure simply requires businesses to disclose their processing purposes in a privacy policy and guarantee consumers the right to opt out. That said, high-risk categories such as sensitive information, children's data, and health information are increasingly converging toward an opt-in approach similar to GDPR's, as an exception to this default.

## Multi-State Compliance Architecture

For organizations operating in multiple states simultaneously, it is more practical to converge on a common architecture than to handle each state individually.

- **Data mapping**: build an enterprise-wide inventory of what personal information is collected and stored, from residents of which states, for what purpose, and through which vendors/services. Tag sensitive-information categories separately
- **Consent Management Platform (CMP)**: branch opt-in/opt-out handling by geographic location (state) to account for differing state requirements. Logic to automatically detect UOOM signals such as GPC and map them to opt-outs from sale and targeted advertising is essential
- **Adopting the highest common denominator**: rather than running a different UX per state, many companies apply California CPRA-level requirements (among the strictest) uniformly to all US users to reduce operational complexity
- **Separate handling paths for sensitive information and health data**: design consent and deletion workflows for MHMDA-type health data, biometric information, and precise geolocation that are separate from those for general personal information
- **Vendor and DPA management**: verify that contracts (DPAs) with cloud/SaaS vendors include service-provider obligations — prohibition of use beyond the stated purpose, subcontractor succession, and support for consumer requests. See [Data Protection and Workload Security](../../security/data-protection/) for related architecture
- **Automating breach-notification response**: it is advisable to pre-map the differing breach-notification deadlines and thresholds across states so that, in the event of an incident, the applicable state requirements can be determined automatically. See [Security Incident Response](../../security/incident-response/) for related content

## Practical Implications

- **Don't design around the assumption of eventual federal legislation**: both ADPPA and APRA died, and the SECURE Data Act has not been enacted as of January 1, 2027. Architecture should be designed on the premise that the state-level patchwork will persist for the foreseeable future.
- **Treat the California baseline as a de facto floor**: given California's enforcement record and CPRA's broad requirements (ADMT, risk assessments, neural data, and more), designing to meet California's requirements often satisfies most other states' requirements as well.
- **Handling UOOM/GPC signals is a legal requirement in many states, not an option**: since 12 or more states require it, a banner-based consent UI alone is insufficient — a technical implementation that automatically recognizes browser signals is necessary.
- **HIPAA compliance alone is not enough for health and biometric data**: MHMDA-type state laws were enacted specifically to target gaps HIPAA does not cover, so health and wellness services require separate review.
- **Build in a process for reconfirming currency**: because new state privacy laws continue to be enacted every year, governance should include a step, at each point of business expansion, to reconfirm through official sources whether the target state's law is in effect.

## References

- [California Privacy Protection Agency (CPPA)](https://cppa.ca.gov/)
- [California Attorney General — CCPA](https://oag.ca.gov/privacy/ccpa)
- [Colorado Attorney General — Colorado Privacy Act](https://coag.gov/resources/colorado-privacy-act/)
- [Virginia Attorney General — VCDPA Summary](https://www.oag.state.va.us/consumer-protection/files/tips-and-info/Virginia-Consumer-Data-Protection-Act-Summary-2-2-23.pdf)
- [Washington State Attorney General — My Health My Data Act](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy)
- [Texas Attorney General — Texas Data Privacy and Security Act](https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/texas-data-privacy-and-security-act)
- [IAPP — US State Privacy Legislation Tracker](https://iapp.org/resources/article/us-state-privacy-legislation-tracker/)
- [US Congress — ADPPA (H.R.8152) Committee Report](https://www.congress.gov/committee-report/117th-congress/house-report/669/1)
- [US Congress — APRA (H.R.8818) Bill Status](https://www.congress.gov/bill/118th-congress/house-bill/8818/all-info)
- [California Privacy Protection Agency — Announcement of Finalized 2026 Regulations](https://cppa.ca.gov/announcements/2025/20250923.html)
- [California Attorney General — GM Settlement Announcement (May 2026)](https://oag.ca.gov/news/press-releases/when-it-comes-data-privacy-consumers-must-be-driver%E2%80%99s-seat-attorney-general)
- [CPPA — PlayOn Sports Penalty Announcement (March 2026)](https://privacy.ca.gov/2026/03/youth-sports-media-company-to-pay-1-1-million-fine-change-practices-over-privacy-violations/)
