---
title: "EU Member-State Cloud Security Schemes"
description: "Covers Germany's BSI C5, France's ANSSI SecNumCloud, Spain's ENS, Italy's ACN, and other EU member-state cloud security certification and procurement schemes, along with hyperscaler compliance status."
---

> Last reviewed: September 2026

## Overview

Germany's BSI C5, France's ANSSI SecNumCloud, Spain's ENS and Italy's ACN framework use different cloud assurance and public procurement procedures. For public-sector and regulated workloads, check the requirements for the entity and service in scope.

:::note
Before using an audit report or qualification from another member state as procurement evidence, check what the procuring authority accepts and the scope it requires.
:::

## Germany — BSI C5

**C5 (Cloud Computing Compliance Criteria Catalogue)** is a catalogue of cloud security compliance criteria operated by Germany's Federal Office for Information Security (BSI, Bundesamt für Sicherheit in der Informationstechnik).

- **C5:2020** is the edition used before the transition to C5:2026.
- **C5:2026** was published in final form by BSI at the end of March 2026. It applies to Type 1 dates and Type 2 periods starting on or after June 1, 2027. Early adoption is permitted.
- **Procurement** — Federal bodies check the evidence required by the BSI minimum standard for external cloud services. Section 393 of Germany's Social Code Book V requires current evidence covering the C5 basic criteria or an equivalent or higher level of security for in-scope health and social data processed in the cloud.
- **Hyperscalers** — AWS, Azure and Google Cloud provide C5 audit reports for services in scope.

## France — ANSSI SecNumCloud

ANSSI grants **SecNumCloud** qualification to specific cloud services. The current baseline is **version 3.2** dated March 8, 2022. A French order of August 12, 2026 approved it for commercial cloud processing of particularly sensitive data for state entities and other organisations in scope.

### The Sovereignty Requirement Is the Key Differentiator

Section 19.6 of SecNumCloud 3.2 specifies ownership, control and operating requirements to protect customer data from the effects of extraterritorial laws.

- The provider's registered office, central administration and principal establishment must be in the EU.
- Non-EU third parties may hold up to 24% individually and 39% collectively of capital and voting rights, directly or indirectly. Veto and board appointment rights are also restricted.
- When using third parties based outside the EU or under non-EU ownership or control, the provider must prevent them from accessing customer data.

:::caution
The qualification assesses the applicant and the scope of its service, including when that service uses hyperscaler technology.
:::

### Partnership Qualification Status

| Partnership | Vendor | Status |
| --- | --- | --- |
| **S3NS** (Thales × Google Cloud joint venture) | Google Cloud | PREMI3NS IaaS, CaaS and PaaS qualified on December 17, 2025 |
| **Bleu** (Capgemini × Orange joint venture) | Microsoft Azure/M365 | ANSSI lists Cloud de Confiance Bleu (IaaS, PaaS and CaaS) as undergoing qualification |

The ANSSI catalogue also lists qualified IaaS offerings from NumSpot and Scaleway SecNumCloud. Use the catalogue to check the service type and qualification validity for procurement.

## Spain — ENS

**ENS (Esquema Nacional de Seguridad, National Security Framework)** is a security framework required for Spanish public-sector information systems, established under Royal Decree 311/2022. It consists of three tiers: **Basic, Medium, and High**.

- Cloud vendors seeking to contract with Spanish public bodies are required to obtain ENS certification at the tier corresponding to the sensitivity of the information handled.
- **Hyperscaler status**: AWS (renewed ENS High certification covering 174 services and 31 regions), Microsoft Azure (ENS High compliance verified through a BDO audit), and Google Cloud (ENS High certification for Google Cloud and Google Workspace) all hold **ENS High, the top tier**. This is because, unlike SecNumCloud with its capital-sovereignty requirement, ENS is a scheme centered on technical and operational security controls.

## Italy — ACN and the National Strategic Cloud (PSN)

Unlike Germany and France, Italy takes a **two-track approach that combines a certification-style scheme with physical sovereign infrastructure**.

1. **ACN cloud qualification (qualificazione)**: since January 19, 2023, Italy's National Cybersecurity Agency (ACN, Agenzia per la Cybersicurezza Nazionale) has handled public-sector cloud service qualification, having taken over the function from AgID. It uses a questionnaire-based process assessing confidentiality, integrity, and availability impact to classify the risk tier of cloud services and infrastructure for use by public bodies. As part of "Strategia Cloud Italia," the goal is to migrate roughly 75% of Italian public administration onto qualified cloud services.
2. **PSN (Polo Strategico Nazionale, National Strategic Cloud)**: physical sovereign infrastructure for public workloads requiring the highest level of reliability and resilience. Through its "Public Cloud PSN Managed" configuration, hyperscaler platforms are brought into a public-administration-dedicated region within PSN data centers, allowing agencies that need to migrate from legacy systems to do so in stages. **As of July 21, 2026, more than 280 central government bodies, regional health agencies, and hospital organizations have completed migration to PSN** (achieving the PNRR target).

:::note
In Italy's model, hyperscalers do not so much obtain individual qualifications directly from ACN in the manner of Germany's C5 or France's SecNumCloud; rather, they provide their services **through PSN, a physical gateway under Italian control**. The scope of certification at the individual-service level should be verified separately through vendor and PSN official announcements.
:::

## Relationship with EUCS — Harmonization Discussions Are Ongoing

Although the four national schemes above operate independently, once the EU-wide **EUCS (European Cybersecurity Certification Scheme for Cloud Services)** is finalized, it is expected to form the basis for mutual recognition among them.

- C5:2020 has already been incorporated as foundational material in designing the requirements for the EUCS Substantial tier.
- Work on EUCS stalled for years amid disagreement among member states over whether to include a "sovereignty requirement" at the highest (High+) tier, but it is being revived within the amendment process for the **Cybersecurity Act 2 (CSA2)**, announced January 20, 2026.
- **As of September 2026, EUCS remains unfinalized, and whether it will include a sovereignty requirement is still under debate.** (For further detail, see [GDPR and Data Sovereignty — The Fluid State of the EUCS Certification Scheme](../gdpr-sovereignty/#the-fluid-state-of-the-eucs-certification-scheme).)

Until then, national schemes function as "provisional but market-trusted evidence," with BSI C5 and SecNumCloud in particular serving as the de facto reference points during the transition to EUCS.

## National Procurement Gates — Summary

National schemes share the common feature that certification itself is not the goal — it functions as **a gate to pass for public and regulated-industry procurement**. That said, the nature of the gate differs by country.

| Country | Scheme | Nature | Can hyperscalers obtain it directly? |
| --- | --- | --- | --- |
| Germany | BSI C5 | Technical/operational control audit (no capital requirement) | Yes — AWS, Azure, Google Cloud, and others have already obtained it |
| France | SecNumCloud 3.2 | Technical/operational controls plus a **capital and governance sovereignty requirement** | No — requires going through a partnership (S3NS has obtained it; Bleu is under review) |
| Spain | ENS (Basic/Medium/High) | Technical/operational control audit (no capital requirement) | Yes — AWS, Azure, and Google Cloud have all obtained ENS High |
| Italy | ACN qualification + PSN | Questionnaire-based tiering combined with physical sovereign infrastructure | Via a PSN partnership |

## Practical Implications

- **Each country requires separate review.** With no single EU-wide certification in place, don't lump "entering the EU" into a single requirement — check the required scheme individually for each target member state (public-procurement counterparty, regulator).
- **Vendor choice itself is constrained for France-bound workloads.** If handling sensitive data for French public bodies or operators of vital importance (OIV/OSE), the field of vendor options narrows to those that directly hold SecNumCloud qualification (such as S3NS) or are close to obtaining it. For options still under review, such as Bleu, **do not assume full qualification will be obtained by a specific date in your contract or migration schedule.**
- **Germany and Spain offer a relatively wider choice of hyperscalers.** Since these two schemes have no capital-sovereignty requirement, major vendors already hold their top-tier certification, so the practical focus is less on vendor selection and more on confirming the certification scope (service list) and regional coverage.
- **For Italy, verify the infrastructure path rather than the certificate.** Alongside the ACN qualification tier, confirm — through vendor and PSN official documentation — whether the workload is delivered via PSN, and if so, how operational control and SLAs differ as a result.
- **Use national schemes as a temporary substitute for a finalized EUCS, but don't design around them as a fixed premise.** Once EUCS is finalized, the scope of mutual recognition and the requirements themselves could change, so an architecture that leaves room to adapt is safer than one that depends solely on a single national scheme.

## References

- [BSI — Introduction to C5](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Empfehlungen-nach-Angriffszielen/Cloud-Computing/Kriterienkatalog-C5/C5_Einfuehrung/C5_Einfuehrung_node.html)
- [BSI — C5:2026 Catalogue](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Empfehlungen-nach-Angriffszielen/Cloud-Computing/Kriterienkatalog-C5/C5_2025/C5_2025_node.html)
- [Légifrance — Order approving SecNumCloud 3.2](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054678082)
- [ANSSI — SecNumCloud 3.2 requirements](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/comprendre-levaluation-de-securite/qualification-de-produit-et-services/referentiels-qualification/)
- [ANSSI — Services undergoing SecNumCloud qualification](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/services-de-securite-evalue/solutions-en-cours-de-qualification/prestataires-secnumcloud/)
- [AWS — Esquema Nacional de Seguridad (ENS) Compliance](https://aws.amazon.com/compliance/esquema-nacional-de-seguridad)
- [Google Cloud — ENS Compliance](https://cloud.google.com/security/compliance/ens)
- [ACN — Strategia Cloud Italia / Cloud Qualification](https://www.acn.gov.it/en/strategia/strategia-cloud-italia/qualificazione-cloud)
- [Polo Strategico Nazionale Official Site](https://www.polostrategiconazionale.it/en/)
- [ENISA — Candidate EUCS Scheme](https://certification.enisa.europa.eu/)
- [ANSSI — SecNumCloud Certification and Qualification Catalogue](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf)
