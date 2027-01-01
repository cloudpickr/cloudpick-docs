---
title: "NIS2 + EU AI Act"
description: "Covers NIS2's cybersecurity and incident-reporting obligations, the EU AI Act implementation timeline, the Article 50 transparency obligations that took effect on 2026-08-02, and the Digital Omnibus deferral of high-risk AI obligations."
---

> Last reviewed: October 2026

## Overview

NIS2 is a directive that sets cybersecurity obligations for essential and important entities. The EU AI Act is a regulation that sets obligations based on AI system risk. Check the scope of each law for cloud and AI workloads.

## NIS2 — Cybersecurity Obligations

**NIS2 (Directive (EU) 2022/2555)** entered into force on January 16, 2023, and the deadline for member states' national transposition was **October 17, 2024**.

### Scope

Articles 2 and 3 of NIS2 distinguish essential and important entities by sector, size and designation, among other criteria.

| Category | Example entities |
| --- | --- |
| **Essential entities** | Annex I entities above the medium-enterprise thresholds, such as energy, transport and cloud providers, and other entities covered by Article 3(1), such as qualified trust service providers |
| **Important entities** | In-scope Annex I and II entities that do not qualify as essential, such as medium-sized cloud providers and entities in postal and courier services, waste management or manufacturing |

:::note
Cloud providers are listed under digital infrastructure in Annex I. They may be essential or important depending on size or designation. Article 21 requires entities in scope to consider the security of their direct suppliers and service providers.
:::

### Incident Reporting Deadlines

Under Article 23, report significant incidents in stages to the CSIRT or competent authority.

1. **Within 24 hours of awareness** — early warning
2. **Within 72 hours of awareness** — incident notification and initial assessment. Trust service providers have 24 hours to notify significant incidents affecting their trust services
3. **Within one month of notification** — final report. If the incident is ongoing, submit a progress report and file the final report within one month of handling the incident

### Status of Member State Transposition

:::caution
On July 8, 2026, the European Commission decided to refer Ireland, Spain, France and the Netherlands to the Court of Justice for failing to notify full transposition. Check the obligations and effective dates with the competent authority in each member state where you operate.
:::

On January 20, 2026, the European Commission's cybersecurity package proposed targeted amendments to simplify NIS2 implementation alongside a separate Cybersecurity Act 2 (CSA2) proposal.

:::note
**Related regulation — CRA reporting obligations in force (2026-09-11)** — The **Cyber Resilience Act (Regulation (EU) 2024/2847)** entered into force on December 10, 2024, and manufacturers' **vulnerability and severe-incident reporting obligations apply from September 11, 2026** (actively exploited vulnerabilities and severe incidents are notified through the ENISA single reporting platform). The Act's main product obligations apply from December 11, 2027. Unlike NIS2, the CRA targets manufacturers of "products with digital elements," so organizations that supply software or devices into cloud workloads must track CRA reporting separately from NIS2 incident reporting. ([EC CRA overview](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act))
:::

## EU AI Act Timeline

The **EU AI Act (Regulation (EU) 2024/1689)** entered into force on August 1, 2024, and its provisions apply on a staggered schedule.

| Date | Application |
| --- | --- |
| **2025.2.2** | Prohibited AI practices (social scoring, real-time remote biometric identification, etc.) and AI literacy obligations take effect |
| **2025.8.2** | Obligations for GPAI (general-purpose AI) model providers take effect — transparency, copyright, and safety/security documentation obligations. However, **enforcement (sanction) powers only take effect from 2026.8.2**, making the first year effectively a grace period |
| **2026.8.2** | **(1) Article 50 transparency obligations take effect** — informing users interacting with an AI system, and machine-readable marking of AI-generated or manipulated content (including deepfakes). **(2) GPAI sanction powers activate**, along with full enforcement authority for member states' market surveillance authorities |
| **~~2026.8.2 (original)~~** | Originally the application date for high-risk AI system (Annex III) obligations, but this was **deferred by the Digital Omnibus** described below |

### High-Risk AI Obligations Deferred Under the Digital Omnibus (Confirmed)

In the first half of 2026, EU lawmakers reached a provisional agreement on the **AI Act Digital Omnibus**, which was passed by the European Parliament in plenary vote on June 16, 2026 (423 in favor, 57 against, 174 abstentions) and then received **final approval from the Council of the EU on June 29, 2026**. The key changes are as follows.

- **Standalone high-risk AI systems (Annex III)**: application date deferred by 16 months, from 2026.8.2 to **2027.12.2**
- **AI embedded in regulated products (Annex I, such as medical devices and machinery)**: application date deferred by 12 months, from 2027.8.2 to **2028.8.2**
- New provisions added: prohibitions on non-consensual AI-generated sexual imagery ("nudifier" apps) and child sexual abuse material (CSAM) were added to the Article 5 list of prohibited practices

:::note
This deferral is **already a settled legal fact** (not "still under debate"). However, the GPAI obligations (which took effect in August 2025) are not subject to this deferral and are already in force — only the Commission's power to sanction GPAI violations takes effect from 2026.8.2. Do not confuse the two dates.
:::

### Article 50 Transparency Obligations Take Effect (2026.8.2)

Although the Digital Omnibus **deferred the high-risk AI obligations**, the **Article 50 transparency obligations took effect on schedule on August 2, 2026**. Do not confuse the two dates. Article 50 applies to a broad range of AI systems regardless of risk tier.

- **AI interaction disclosure**: AI systems that interact with natural persons, such as chatbots, must let users know they are dealing with an AI (except where this is obvious).
- **Synthetic content marking**: AI-generated or manipulated audio, image, video, and text (including deepfakes) must be **marked in a machine-readable format**, and deployers of deepfakes must disclose that the content is artificially generated.
- **Grace period**: under **Article 111(4)** as introduced by the Digital Omnibus, **generative systems already placed on the market before August 2, 2026** are given a grace period until **December 2, 2026** to meet the Article 50 marking requirement.
- **Penalty level**: violations of Article 50 fall within the national fine band of EU AI Act Article 99(4), exposing organizations to fines of up to **EUR 15 million or 3% of worldwide annual turnover, whichever is higher**.

:::caution
On the same day (2026.8.2), **enforcement (sanction) powers over GPAI providers** also activated. The first-year grace period on the GPAI obligations that applied from August 2025 has ended, so the EU AI Office can now actually exercise its investigation and fining powers. Reconfirm the fast-moving implementation details against the [full EU AI Act text](https://artificialintelligenceact.eu/) and each member state's competent authority notices.
:::

## Practical Impact on Cloud Architecture and AI Workloads

- **Automate NIS2 incident response**: the short 24-hour and 72-hour reporting deadlines are difficult to meet with manual processes. Reporting deadlines should be designed backward by linking cloud vendors' incident-notification SLAs with your own SOC (Security Operations Center) processes.
- **Document supply-chain due diligence**: if your organization is an NIS2 essential/important entity, your cloud/ICT vendors' NIS2 compliance posture (certifications, security controls) must be built into your contracting and audit processes.
- **Read the high-risk AI deferral as "more time," not "no need to worry"**: although Annex III high-risk AI obligations have been pushed to December 2027, data governance, model documentation, and human-oversight frameworks take time to build, so it is advantageous to factor them into design now. In particular, if you operate or plan workloads that fall into high-risk categories (recruitment, credit scoring, law enforcement-related, etc.), it is advisable to put data lineage and audit-log systems in place early.
- **GPAI obligations are already in effect**: if you develop or provide your own foundation model, or offer a service in the EU that embeds a GPAI model, you must already comply with the transparency, copyright, and safety documentation obligations.
- **Synthetic content marking is in force now**: if you use generative AI to produce images, audio, video, or text and offer it in the EU, the Article 50 marking obligation applies from 2026.8.2. Systems already on the market have a grace period until 2026.12.2, but it is safer to build content provenance marking (e.g., C2PA watermarking/provenance metadata) and deepfake disclosure procedures into your pipeline early.
- **Reconfirming the latest status is essential**: NIS2 transposition status and the AI Act's detailed implementing measures (harmonized standards, high-risk classification guidelines) continue to be updated, so it is safer to build a process for reconfirming them from official sources at project kickoff.

## References

- [EUR-Lex — NIS2 Directive (Directive (EU) 2022/2555)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)
- [European Commission — NIS2 Directive policy](https://digital-strategy.ec.europa.eu/en/policies/nis2-directive)
- [EUR-Lex — EU AI Act (Regulation (EU) 2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- [artificialintelligenceact.eu — EU AI Act Explained](https://artificialintelligenceact.eu/)
- [European Commission — AI Regulatory Framework (includes guidance on the Article 50 transparency guidelines)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [Council of the EU — Final Approval of the AI Digital Omnibus Press Release (2026.6.29)](https://www.consilium.europa.eu/en/press/press-releases/2026/06/29/artificial-intelligence-council-gives-final-green-light-to-simplify-and-streamline-rules/)
