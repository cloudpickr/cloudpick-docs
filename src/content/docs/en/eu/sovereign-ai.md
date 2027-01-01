---
title: "Europe's Sovereign AI and Model Landscape"
description: "Covers the EU AI Continent Action Plan and AI Factories, European foundation model providers such as Mistral AI and Aleph Alpha, and the scope of AI services offered by hyperscaler sovereign clouds."
---

> Last reviewed: October 2026

## Overview

:::note[Prerequisites and related documents]
For EU cloud regulation overall, see the [EU Guide](../../eu/); for GDPR and data sovereignty background, see [GDPR and Data Sovereignty](../../eu/gdpr-sovereignty/) first. This document focuses on the EU's AI sovereignty policy and the European FM ecosystem.
:::

The EU AI Continent Action Plan aims to expand access to computing and data for AI training. This guide covers EuroHPC's AI Factories and Gigafactories, models developed in Europe, and cloud options for deploying them.

## The EU AI Strategy — the AI Continent Action Plan

The **AI Continent Action Plan** is the European Commission's roadmap for strengthening AI competitiveness, built around infrastructure investment, data accessibility, talent development, and regulatory alignment.

### InvestAI — A Funding Mobilization Framework

- At the Paris AI Action Summit in February 2025, European Commission President von der Leyen announced a goal to mobilize a total of **€200 billion in AI investment through the InvestAI initiative**. This includes **€20 billion in new EU funding for establishing AI Gigafactories**.
- In July 2026, EuroHPC announced a procurement model in which EU and member-state funding buys compute access and helps attract private investment in facilities. Co-funding varies by project.
- In 2025, an expression-of-interest process for AI Gigafactories preceded the formal tender.

### AI Factories and Gigafactories — EuroHPC-Based Compute Infrastructure

AI Factories, operated by the **EuroHPC Joint Undertaking**, are hubs that open supercomputing infrastructure to startups, SMEs, and research institutions to support the development of trustworthy generative AI models.

| Date | Expansion |
| --- | --- |
| December 2024 | First round: 7 AI Factories selected (Finland, Germany, Greece, Italy, Luxembourg, Spain, Sweden) |
| March 2025 | Second round: 6 more added (Austria, Bulgaria, France, Germany, Poland, Slovenia) |
| October 2025 | Six AI Factories and 13 AI Factory Antennas selected in the third round |
| Total selected | **19 AI Factories and 13 Antennas** at different stages of operation or procurement |

EuroHPC supports the installation and procurement of AI-optimised supercomputers. Check individual sites or EuroHPC access calls for available systems and application procedures.

**AI Gigafactories** are computing facilities for training large AI models. EuroHPC's mandate was expanded in January 2026 to include Gigafactories. It opened a tender in July 2026 for consortia to build and operate them. The Lot 1 submission deadline was December 30, 2026. The Lot 2 deadline was extended to February 4, 2027.

:::note
AI Factories offer computing resources and support to businesses and research organisations. AI Gigafactories are a separate procurement programme for large-scale training infrastructure.
:::

:::note
The AI Factories in this section are public supercomputing hubs operated by the EU's EuroHPC Joint Undertaking. They share a name only with AWS AI Factories, which since December 2, 2026 offer Anthropic and OpenAI models through Amazon Bedrock for on-premises inference in customers' data centers. Model availability varies by geography.
:::

## European Foundation Model Providers

### Mistral AI — Commercial Foundation Models

Mistral AI is a foundation model provider based in Paris, France.

- **Representative models** — Mistral Large 4 for multimodal reasoning and OCR 4.1 for document processing are generally available. Mistral has deprecated Medium 3.5 and recommends Large 4 for new integrations.
- **Microsoft partnership** — In July 2026, Microsoft and Mistral announced an expanded partnership. Microsoft outlined cloud, cloud-connected and fully disconnected deployment options through Azure and Azure Local.
- **Data centre investment** — In February 2026, Mistral and EcoDataCenter announced a €1.2 billion partnership to build an AI data centre in Borlänge, Sweden.
- Mistral offers an EU regional inference endpoint. Even when selecting an inference location, check where operational metadata such as account and billing information is processed.

### Aleph Alpha — Business Combination with Cohere

Germany-based Aleph Alpha has supplied AI to European public-sector and regulated industry customers.

:::caution
Cohere and Aleph Alpha announced plans to combine in April 2026. On December 23, 2026, Cohere announced that the transaction had closed following regulatory approvals and that the combined company would operate under the Cohere brand.

When buying sovereign AI services, check data processing locations, the contracting party, provider control and applicable qualification requirements. See [EU National Cloud Security Schemes](../../eu/national-schemes/) for SecNumCloud ownership and control rules.
:::

### EuroLLM/OpenEuroLLM — Open Multilingual Model Projects

Separate from private commercial models, the EU also supports **open FM projects** in which academia, industry, and EuroHPC centers jointly participate.

- **OpenEuroLLM**: a €37.4 million project led by Charles University in Prague (Jan Hajič), co-led by AMD Silo AI, with a 20-institution consortium participating. It aims to develop a fully open (data, code, and weights published) LLM family supporting all official EU languages, jointly curating training data on EuroHPC supercomputers such as LUMI, Leonardo, and MareNostrum.
- The Year 1 progress report published in March 2026 presented a plan to release an 8-billion-parameter model **during summer 2026**, while also noting that securing compute for training the final models remained an open challenge. **As of this document's reference date (October 2026), whether the 8-billion-parameter model has been released needs to be confirmed separately through the project's official announcements (openeurollm.eu).**
- A key differentiator from commercial models is that EU AI Act compliance and accessibility for European SMEs and startups are explicitly written into the project's design goals.

## The Scope of AI Services on Hyperscaler EU Sovereign Clouds

The sovereign cloud options covered in [GDPR and Data Sovereignty](../gdpr-sovereignty/#comparing-sovereign-cloud-options) are expanding their AI service offerings, but **the same AI service portfolio available in standard commercial regions is not necessarily offered as-is.**

- **AWS European Sovereign Cloud**: at its GA announcement in January 2026, AWS stated that more than 90 service categories, including AI, would be available, but the announcement materials did not specify the exact availability of individual AI/ML services such as Bedrock and SageMaker.
- **Microsoft EU Data Boundary / Bleu, Delos**: the EU Data Boundary guarantees EU-region processing of customer data for Microsoft 365, Dynamics 365, Power Platform, and most Azure services, but whether generative AI services such as Azure OpenAI are covered to the same extent needs to be checked on a per-service basis.
- **Microsoft Foundry Local on Azure Local**: GA as of November 17, 2026. Supports local model inference in connected and disconnected environments. Foundry Agent Service is in Preview.
- **S3NS (Google Cloud × Thales)**: PREMI3NS, which obtained SecNumCloud qualification in December 2025, launched with more than 20 IaaS, CaaS, and PaaS services, and the second-phase expansion review in the first half of 2026 included services such as Cloud Run, Dataproc, and Confidential VM. Whether generative AI services such as Vertex AI and Gemini will be brought within SecNumCloud certification requires official confirmation.

:::caution
The **scope of AI services available under sovereign regions and partnerships is continuing to expand and can change with each official announcement**. Don't assume that "using a sovereign cloud means access to all AI services on equal footing." Instead, verify, at the service level and through official vendor documentation, whether the specific AI service you intend to use is actually included in the target region's or partnership's certification and offering scope.
:::

## Comparing Sovereign AI Policy Approaches (Distributed Ecosystem vs. Concentrated Selection)

The EU expands compute access for startups and researchers through AI Factories and supports open model development by institutions in several countries through projects such as OpenEuroLLM.

Some governments concentrate funding and compute on a selected group of teams. Model provider ownership can change under either approach. Design workload interfaces that allow models to be replaced.

## Practical Implications

- **Put a gateway layer in place that treats the FM as a swappable component.** Europe's FM landscape is reorganizing quickly, as seen in Mistral's absorption into hyperscaler channels and Aleph Alpha's change in governance structure. An abstraction layer is more advantageous for risk management than binding architecture directly to a specific vendor's API.
- **For regulated workloads requiring "fully disconnected deployment," consider on-premises/air-gapped options from providers like Mistral.** For workloads where data cannot leave the organization's control — such as those in the public sector or finance — an isolated-deployment option from a European FM provider may be more suitable than a hyperscaler API-based approach.
- **Verify the AI service scope of sovereign clouds at the service level, per region and partnership.** Whether "sovereign" guarantees only the data storage location or covers the full AI service stack varies by vendor and point in time.
- **Open projects (EuroLLM, etc.) may not yet offer the same commercial SLA and support structure as commercial models.** Licensing and support levels should be verified separately before production adoption.
- **Reconfirming the latest status is essential.** The expansion of AI Factories, partnership and governance changes at companies like Mistral and Aleph Alpha, and the scope of AI services included in sovereign clouds are all rapidly evolving matters, so it is advisable to build in a process to reconfirm through official sources at the start of a project.

## References

- [European Commission — AI Continent](https://commission.europa.eu/topics/competitiveness/ai-continent_en)
- [European Commission — AI Factories](https://digital-strategy.ec.europa.eu/en/policies/ai-factories)
- [EuroHPC — AI Gigafactories tender and submission deadlines](https://www.eurohpc-ju.europa.eu/call-tenders-selection-artificial-intelligence-gigafactory-consortia-and-establishment-ai_en)
- [Microsoft — Expanded Mistral partnership (July 2026)](https://news.microsoft.com/source/2026/07/21/microsoft-and-mistral-expand-strategic-partnership-to-give-enterprises-and-regulated-industries-frontier-ai-they-can-control/)
- [Mistral — Model catalogue](https://docs.mistral.ai/models)
- [Mistral — Regional inference](https://docs.mistral.ai/inference/regional-inference)
- [CNBC — Cohere Announces Aleph Alpha Acquisition (April 2026)](https://www.cnbc.com/2026/04/24/cohere-aleph-alpha-germany-ai-europe-expansion.html)
- [Cohere — Completion of Aleph Alpha business combination (December 2026)](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination)
- [OpenEuroLLM — Year One Progress Report](https://openeurollm.eu/blog/first-year-progress-and-next-steps)
- [AWS — European Sovereign Cloud Launch Announcement (January 2026)](https://press.aboutamazon.com/aws/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe)
- [AWS — AI Factories bring Anthropic and OpenAI models on-premises (December 2026)](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/)
- [Microsoft — Sovereign Private Cloud / Foundry Local on Azure Local (Ignite 2026)](https://techcommunity.microsoft.com/blog/azurearcblog/whats-new-with-sovereign-private-cloud-at-microsoft-ignite-2026/4573886)
- [Microsoft Learn — Agents and Tools with Foundry Local release notes](https://learn.microsoft.com/en-us/azure/azure-arc/agents-tools-foundry-local/release-notes)
- [Thales — S3NS Announces SecNumCloud Qualification (December 2025)](https://www.thalesgroup.com/en/news-centre/press-releases/s3ns-announces-secnumcloud-qualification-premi3ns-its-trusted-cloud)
- [Cohere — Official Announcement of the Aleph Alpha Deal (April 2026)](https://cohere.com/blog/cohere-alephalpha-join-forces)
