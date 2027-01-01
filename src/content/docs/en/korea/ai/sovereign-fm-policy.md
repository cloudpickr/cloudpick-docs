---
title: "Sovereign AI and Independent Foundation Model Policy"
description: "Covers the Korean government's sovereign AI policy, the selection process for its independent AI foundation model project, and implications for enterprise architects."
---

> Last reviewed: September 2026 (second phase evaluation results reflected)

## Overview

Sovereign AI refers to a country securing, through its own technology, AI models and infrastructure optimized for its own data, language, culture, and industrial context. Concerned about technological, economic, and cultural dependence on global AI models, the Korean government has made "becoming one of the world's top three AI powers" a core national goal, pursuing the development of an independent foundation model alongside the buildout of national AI infrastructure.

This document covers the progress of that policy initiative as of January 2027, and the implications for enterprise architects to consider.

## The Independent AI Foundation Model Project

### Purpose and Scale

The Independent AI Foundation Model project, led jointly by the Ministry of Science and ICT (MSIT) and the National IT Industry Promotion Agency (NIPA), aims to develop a domestic foundation model competitive with top-tier global models such as GPT and Gemini. Selected development teams receive concentrated support in the form of GPU infrastructure, training data, and project funding.

Under the first supplementary budget, the GPU lease support budget is approximately **KRW 157.6 billion** (data and talent support are separate line items). The overall project budget is not officially confirmed — media reports vary widely, ranging from roughly KRW 200 billion to KRW 530 billion (phase-by-phase budgets may also be adjusted during the funding review process).

:::note
The government frames this project as a core initiative for becoming one of the "top three AI powers" after the United States and China, reporting that as of January 14, 2026, eight Korean models were listed among Epoch AI's Notable AI Models for 2025 — ranking third behind the United States (43) and China (30).
:::

### Selection Method — Phased Narrowing Through Competition

The project was designed as a **tournament-style competitive structure**: it selects multiple teams up front, then runs a phase evaluation every six months to progressively narrow the field, ultimately leaving just two teams standing.

### Selection Timeline (July 2025 – December 2026)

| Date | Development |
| --- | --- |
| July 21, 2025 | Elite-team application deadline — 15 teams applied in total |
| July 25, 2025 | 10 teams confirmed as having passed the written evaluation |
| August 2025 | After a presentation evaluation, **5 first-round elite teams** were finalized — Naver Cloud, Upstage, SK Telecom, NC AI, and LG AI Research |
| December 30, 2025 | First phase evaluation presentation (interim results disclosed) |
| January 15, 2026 | First phase evaluation results officially announced — **Naver Cloud and NC AI eliminated**; 3 teams (LG AI Research, SK Telecom, Upstage) survive, and an additional open call begins |
| January 15, 2026 | Government announces an additional open call for one elite team to fill the gap left by the eliminated teams |
| February 12, 2026 | Additional application deadline (two consortia applied: Motif Technologies and Trillion Labs) |
| February 20, 2026 | **Motif Technologies** is selected and joins as the 4th elite team |
| August 8–11, 2026 | **Second phase evaluation** conducted, covering 4 teams — LG AI Research, SK Telecom, Upstage, and Motif Technologies. Combining benchmarks (AAII and NIA, 40 points), expert review (35 points), and user evaluation (25 points, including 185 citizens) |
| August 18, 2026 | **Second phase evaluation results announced** — **Upstage, SK Telecom, and LG AI Research** advance to the next phase; **Motif Technologies eliminated**. Motif Technologies' "Motif 3" achieved the top non-US/China score on AAII and entered the global top 10, but was eliminated in the overall evaluation. Advancing teams receive expanded GPU support of roughly 1,000 B200-equivalent GPUs per team |
| August–December 2026 | Following the August 18 review of a frontier-level AI support framework, the **17th Ministerial Meeting on Science and Technology on December 30, 2026 approved the Frontier AI Project Implementation Plan** and opened a private consortium call on December 31. The government plans to invest **KRW 4.645 trillion** in 2027 (KRW 4.625 trillion for Frontier AI + KRW 20 billion for AGI) under a structure with under 30% public and over 70% private equity, targeting the **launch of a private-led Frontier AI company in July 2027**. The existing Dokpamo project is restructured into **two tracks** (Track 1: 4th-round development focused on field adoption by existing elite teams; Track 2: new open call supporting 2 SME/startup teams with 500 GPUs each for lightweight/specialized models) |

:::caution
Under the restructuring plan approved on December 30, 2026, the existing Dokpamo program is reorganized into two tracks — Track 1 for field-ready development (initial round through July 2027) and Track 2 for lightweight/specialized SME and startup models (open call after April 2027) — alongside a newly established public–private Frontier AI company (consortium applications through March 2027, launch targeted for July 2027). If a Track 1 team becomes the lead entity of the Frontier AI company, its Dokpamo GPU allocation will be reclaimed upon launch.
:::

## National AI Infrastructure — The National AI Computing Center

Separately from the independent model development effort, the government is building national AI computing infrastructure to supply GPUs.

- The government is pursuing **more than 50,000 advanced GPUs by 2028**, and under the Government GPU Allocation Plan approved on December 30, 2026, will allocate **33,000 B200-equivalent GPUs in 2027** (8,000 for Frontier AI, 5,000 for independent AI models, 10,000 for government AI projects, and 10,000 for industry, academia, and research).
- On August 3, 2026, a groundbreaking ceremony for the **National AI Computing Center** was held at the Solasido Data Center Park site in Haenam County, South Jeolla Province. Targeting **completion in 2028** with **15,000 advanced AI chips**, construction and operation are led by **KOACC (Korea AI Computing Center Co., Ltd.)**, a public–private joint venture established in June 2026 by MSIT, the FSC National Growth Fund, and the Samsung SDS consortium. Ahead of completion, **early service for part of the AI computing capacity is planned via Samsung SDS data centers in 2027**.
- Government-procured GPUs include next-generation chips such as **B300 and Vera Rubin**, and the National AI Computing Center will also include an R&D Zone for validating domestic AI semiconductors.
- In February 2026, the government codified sovereign-AI-related policy as a pillar of national AI strategy through the "Korea AI Action Plan (AI Basic Plan 2026–2028)."

## Implications for Enterprise Architects

- **A shifting vendor landscape**: Following the second phase evaluation (August 18, 2026), three teams (LG AI Research, SK Telecom, Upstage) advance to the third phase, where the final two will be selected. In addition, under the Frontier AI Project Plan approved on December 30, 2026, the program is being restructured into two tracks and a public-private Frontier AI company is being established, so the structural change is settled. Implementation details such as the third-phase evaluation format, team composition, and equity and launch terms may still change through the open call and follow-up procedures. Rather than fully committing your architecture to any single team's long-term roadmap, maintaining a **gateway/abstraction layer that treats the FM as a swappable component** is the safer approach to risk management.
- **Technical excellence ≠ selection**: In the second evaluation, Motif Technologies ranked 1st on the AAII global index (47 points, global top 10) but was eliminated due to low scores on user evaluation (usability and applicability). This signals that the government weighs actual service quality and industrial applicability more heavily than pure benchmark performance.
- **Connection to public-sector and regulated procurement**: models from vendors selected as elite teams are likely to be prioritized as "domestic sovereign model" candidates in public-sector and regulated-industry procurement. Organizations targeting the public sector should factor the eventual surviving team(s) into their procurement roadmap.
- **Frontier AI strategy shift**: On December 30, 2026, the government approved the establishment of a Frontier AI company with under 30% public and over 70% private equity (launch targeted for July 2027). This suggests the domestic FM ecosystem may shift from a multi-party competition to a resource-concentrated structure. The actual structure depends on the call results and lead-organization selection, so plan for changes to details until they are finalized.
- **Interaction with sovereignty requirements**: sovereign AI policy moves in tandem with other regulatory tracks such as [CSAP](../../security/csap/) and [network separation easing](../../security/network-isolation/). Workloads handling sensitive data should anticipate being required to use a domestic sovereign model instead of a global one.
- **Timing of GPU infrastructure availability**: the National AI Computing Center is in the early construction stage following its August 2026 groundbreaking, and real service availability will take time. Organizations looking to adopt a domestic FM in the near term should take the more practical approach of accessing models through the vendor API/cloud delivery channels covered in [FM Provider Comparison](../fm-providers/).
- **Performance baseline**: the government has set the goal for the independent model at "95% or more of the performance of top-tier global models." Organizations evaluating adoption should treat this figure as a benchmark and separately validate performance on their own actual business tasks.

## Common Mistakes

- **Signing long-term contracts on the assumption that the final surviving teams are already settled** — under the restructuring approved on December 30, 2026, the program is reorganized into two tracks and a separate Frontier AI company is being established. The future standing of the current three teams (Upstage, SK Telecom, LG AI Research) may change depending on the open call and later evaluations. Fully subordinating procurement to a specific team's roadmap is risky.
- **Oversimplifying "sovereign AI" as "domestic models, no exceptions"** — sovereign AI policy exists to secure alternatives for certain sensitive workloads (public sector, national security, regulated data), not to mandate converting every workload to a domestic model. Judge requirements on a per-workload basis.
- **Overestimating how soon the National AI Computing Center will be available** — as of September 2026 it is in the early construction stage, and actual service delivery will take considerable time. It's safer not to factor it into near-term adoption plans.

## References

- [Results of the elite-team open call for the "Independent AI Foundation Model" project — Ministry of Science and ICT](https://www.msit.go.kr/bbs/view.do?sCode=user&mId=307&mPid=208&bbsSeqNo=94&nttSeqNo=3186026)
- [5 elite teams confirmed for the Independent AI Foundation Model project — Byline Network](https://byline.network/2025/08/8042/)
- [First-round results of the Independent AI Foundation Model project revealed — Byline Network](https://byline.network/2025/12/30-493/)
- ['Dokpamo' first round: Naver and NC AI both eliminated…Government opens additional call for one elite team — ZDNet Korea](https://zdnet.co.kr/view/?no=20260115150326)
- [Korea's national AI team enters second-round selection…4 teams narrowing to 3 this month — ZDNet Korea](https://zdnet.co.kr/view/?no=20260803164056)
- [Dokpamo second phase evaluation begins on the 8th…200-person citizen panel to evaluate 'K-AI' — Byline Network](https://byline.network/2026/08/0806-3/)
- [Second Round of Dokpamo: Upstage, SKT, and LG Corp.… Reasons for Motif's Elimination from AAII Top Spot — Edaily](https://en.edaily.co.kr/news/eda202608185493/)
- ["Building the AI highway in earnest"…National AI Computing Center kicks off 'sovereign infrastructure' with a 15,000-chip base — AI Times Korea](https://www.aitimes.kr/news/articleView.html?idxno=39891)
- ["National AI Computing Center GPU not confirmed as B200…latest AI chips to be adopted" — ZDNet Korea](https://zdnet.co.kr/view/?no=20260803165045)
- [Korea's national AI team — Namuwiki](https://namu.wiki/w/%EA%B5%AD%EA%B0%80%EB%8C%80%ED%91%9C%20AI)
