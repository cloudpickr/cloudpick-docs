---
title: "Domestic Foundation Model Provider Comparison"
description: "Compares the models, licenses, and delivery channels of domestic FM providers in Korea, including Naver, LG AI Research, Kakao, KT, Upstage, NC AI, and SKT."
---

> Last reviewed: September 2026

## Overview

Korea has a large number of foundation model (FM) providers, ranging from conglomerate affiliates to startups. This document summarizes the latest models, licensing structures, and delivery channels of the major providers, and covers what to consider when choosing a domestic model over a global one.

:::note
Model versions and license terms change quickly. The table below reflects the state as of January 2027 — reconfirm the latest terms in each provider's official documentation before adoption.
:::

## Provider Landscape

| Provider | Flagship model | Latest version (as of Jan 2027) | License | Key delivery channels |
| --- | --- | --- | --- | --- |
| Naver (Cloud) | HyperCLOVA X | SEED (lightweight/open), THINK (reasoning-focused), and DASH (lightweight, high-speed) lineups. SEED 32B Think/8B Omni released Dec 2025; SEED 4B omni-modal (defense-specialized) unveiled Jun 2026 | SEED series (0.5B–32B Think and 8B Omni) released on Hugging Face under custom license (separate license required if >10M MAU or competing with Naver); higher-tier models are API-only | Hugging Face, Naver Cloud CLOVA Studio API (Basic/Exclusive/Neurocloud for HyperCLOVA X) |
| LG AI Research | EXAONE | K-EXAONE 2.0 (750B-A37B MoE, Jul 2026), EXAONE 4.5 (33B VLM, Apr 2026), EXAONE 4.0 (hybrid reasoning, Jul 2025) | K-EXAONE 2.0 is **Apache 2.0** (commercial use permitted); EXAONE 4.0 and 4.5 are non-commercial (NC), requiring **a separate license agreement for commercial use** | Published on Hugging Face, LG AI Research's own API |
| Kakao | Kanana | Kanana-2 series (30B-A3B MoE updated Jan 2026, 1.3B/3B SLMs Jul 2026, embedding/audio/vision/omni models Oct–Dec 2026) | Kanana-2 uses Kanana License (commercial use for own services permitted; separate license required for 3rd-party API/SI/on-device resale or >10M MAU); Kanana 1.5 is Apache 2.0 | Open-source distribution via Hugging Face. Optimized for on-device deployment |
| KT | Mi:dm (믿:음) | Mi:dm K 2.5 Pro (32B, 128K context, unveiled Feb 2026 at MWC26). Predecessor Mi:dm 2.0 (Jul 2025) consisted of Base 11.5B + on-device Mini 2.3B | Mi:dm 2.0 is **MIT License** (commercial use permitted); Mi:dm K 2.5 Pro is delivered via enterprise B2B/B2G | Hugging Face (Mi:dm 2.0), KT enterprise AI platform and self-hosted/VPC/on-premises B2B/B2G delivery |
| Upstage | Solar | Solar Pro 4 (agent-focused, 512K context, Aug 2026) is the flagship. Compact Solar Mini 4.5 (34B-A3B, 512K, replacing Mini 4 Dec 2026) and open-weight Solar Open 2 (250B-A15B MoE, Jul 2026) offered alongside. Solar Pro 3 (Jan/Mar 2026) deprecated Oct 2026 | Pro/Mini lines are closed API; Solar Open 2 uses Upstage Solar License (Apache 2.0-based, commercial use permitted with 'Solar' derivative branding) | Upstage Console API, OpenRouter, AWS Marketplace, Azure Marketplace, Snowflake Marketplace, on-premises |
| NC AI | VARCO | VARCO-VISION 2.0 (Jul 2025, multimodal 14B/1.7B/OCR and embedding), VARCO 3D 2.0, VARCO Sound (audio/SFX generation) | VARCO-VISION 2.0 is **CC-BY-NC-4.0** (non-commercial only); commercial/vertical products require separate agreement | Hugging Face (non-commercial), AWS SageMaker JumpStart, proprietary platforms (VARCO 3D/Sound) |
| SK Telecom | A.X | A.X K2 (688B-A33B MoE, Aug 2026), A.X K1 (519B-A33B MoE, Jan 2026), A.X 4.0 (72B/7B, launched Apr 2025, open-sourced Jul 2025, Qwen2.5-based with Korean training) | A.X K2, K1, 4.0 Light, and 3.1 are **Apache 2.0** (commercial use permitted); A.X 4.0 (72B) uses Qwen License | GitHub/Hugging Face, integrated with SKT's own service ('A.') |

## Korean-Language Performance and Benchmarks

Korean LLM evaluation commonly uses benchmarks such as KMMLU (Korean knowledge understanding), KoBEST, and HAE-RAE. For example, SK Telecom reported that A.X 4.0 scored 78.3 on KMMLU, surpassing GPT-4o's 72.5. That said, benchmark scores are often based on providers' own self-reported figures, so it's advisable to also run a separate evaluation against your own business data (RAG accuracy, domain-terminology handling, etc.) before adoption.

## The Vendor Ecosystem Landscape

Among these providers, Upstage, SK Telecom, and LG AI Research passed the government's Independent AI Foundation Model project second phase evaluation (results announced August 18, 2026). Motif Technologies entered the global AAII top 10 with Motif 3 but was eliminated in the overall evaluation, while Naver Cloud and NC AI had been eliminated in the first phase evaluation (January 2026). On December 30, 2026, the government restructured the Dokpamo program into two tracks (field adoption and SME lightweight/specialized models) alongside a new public–private Frontier AI company (targeted for July 2027). NC AI has shifted toward vertical generative AI such as 3D and audio rather than general-purpose LLMs. See [Sovereign AI and Independent Foundation Model Policy](../sovereign-fm-policy/) for the full selection timeline.

## Channel Choice for Korean Enterprises

| Requirement | Recommended Channel |
| --- | --- |
| Korean-language specialization + multi-cloud | Upstage Solar, LG EXAONE (1P or AWS/Azure Marketplace) |
| Data sovereignty / network segregation | On-premises (Upstage, EXAONE, Llama) or a domestic-region 3P |
| Consuming existing AWS/Azure commits | 3P (Bedrock / Azure Foundry / Marketplace) |
| Immediate access to the latest global FMs | 1P (OpenAI, Anthropic direct) |
| Financial/public-sector compliance | 3P (inheriting cloud certifications) + on-premises hybrid |
| Responding to sovereign foundation model policy | Confirm which models participate in the policy before choosing a channel (for public-sector/financial procurement) |

The global 1P/3P patterns themselves are covered in [1P vs 3P Model Delivery](../../../ai/1p-vs-3p/).

## Selection Criteria Versus Global Models

Choosing between a domestic FM and a global model such as GPT, Gemini, or Claude should be based not on which vendor is "better" but on **workload requirements**.

- **Regulatory and sovereignty requirements**: workloads subject to network separation regulation (see [Network Separation and Isolation](../../../korea/security/network-isolation/)) or public-sector procurement (see [CSAP](../../../korea/security/csap/)) often benefit from models served in a domestic region. If a workload's data must not be transferred abroad, prioritize domestic providers' APIs backed by domestic data centers.
- **Korean-language and domain-specific performance**: top-tier global models often still lead on general knowledge and reasoning, but domestic models are reported to hold an edge in handling Korean vocabulary, honorifics, and industry-specific terminology. Always verify with your own benchmarks.
- **Licensing and customization**: SKT A.X (K2, K1, 4.0 Light), LG K-EXAONE 2.0, KT Mi:dm 2.0, and Upstage Solar Open 2 use Apache 2.0 or MIT-based licenses permitting commercial fine-tuning and deployment. Kakao Kanana-2 and Naver SEED carry custom license conditions (such as separate agreements above 10M MAU or for 3rd-party API/SI resale), while EXAONE 4.0/4.5 and NC AI VARCO-VISION 2.0 are non-commercial (NC) and require separate agreements for commercial use. Always check each model's license text first before on-premises or closed-VPC deployment.
- **Vendor sustainability**: as shown by the sovereign AI project's evaluations and two-track/Frontier AI restructuring, Korea's domestic FM ecosystem remains fluid. Configuring models to be swappable via an API gateway reduces risk compared to tight single-vendor lock-in.
- **Cost**: Upstage's Solar Pro 4 lists at $0.30 input / $1.20 output per million tokens (with compact Solar Mini 4.5 at $0.03 input / $0.12 output), illustrating domestic models' price competitiveness. However, throughput and context length vary, so don't compare providers on token price alone.
- **Agentic and multimodal support**: Kakao Kanana-2, KT's Mi:dm K, and NC AI's VARCO-VISION are increasingly building out agentic AI and multimodal capabilities as separate product lines. For use cases beyond plain text generation, verify the maturity of the relevant lineup separately.

## Adoption Checklist

- [ ] Have you confirmed whether the workload is subject to network separation or CSAP requirements? (if so, prioritize domestic-region APIs)
- [ ] Have you reproduced Korean-language/domain benchmarks against your own business data? (don't rely solely on provider-reported figures)
- [ ] If on-premises/closed-VPC deployment is needed, have you confirmed the model's license permits commercial fine-tuning and redistribution?
- [ ] Have you put a gateway/abstraction layer in place to avoid tight coupling to a specific vendor's API?
- [ ] Have you checked whether your chosen vendor is exposed to policy variables such as the sovereign AI project's evaluation process?
- [ ] Have you compared context length, throughput (TPS), and SLA — not just token price?

## Related Documents

- [Sovereign AI and Independent Foundation Model Policy](../sovereign-fm-policy/)
- [CSAP (Cloud Security Assurance Program)](../../../korea/security/csap/)
- [Network Separation and Isolation (Korea)](../../../korea/security/network-isolation/)
- [Sovereign Landing Zone](../../../governance/landing-zone/#sovereign-landing-zone)

## References

- [Naver's top-tier reasoning model with advanced language capability, 'HyperCLOVA X' — Naver Cloud](https://www.navercloudcorp.com/ko/media/pressrelease/view/?seq=33058)
- [Next-generation hybrid AI, EXAONE 4.0 unveiled — LG AI Research](https://www.lgresearch.ai/blog/view?seq=575)
- [LG Reveals Next-Gen Multimodal AI 'EXAONE 4.5' — PR Newswire](https://www.prnewswire.com/news-releases/lg-reveals-next-gen-multimodal-ai-exaone-4-5-302736993.html)
- [Kakao adds 4 updated 'Kanana-2' models, released as open source — Kakao](https://www.kakaocorp.com/page/detail/11904)
- [Kakao releases 4 lightweight language models as open source... "global-level performance" — Kakao](https://www.kakaocorp.com/page/detail/12089)
- [Kakao's smarter language model Kanana 1.5, now open source for commercial use — tech.kakao.com](https://tech.kakao.com/posts/706)
- [KT unveils 'Mi:dm K' at MWC26…declares itself an agentic AI partner — Ajunews](https://www.ajunews.com/view/20260226085637155)
- [Solar Pro 4: The Agentic Model That Finishes the Job — Upstage](https://www.upstage.ai/blog/en/solar-pro-4)
- [Solar Pro 2 – a 31-billion-parameter LLM with state-of-the-art reasoning, tool use, and multilingual performance — Upstage](https://www.upstage.ai/blog/ko/solar-pro-2-launch)
- [Upstage Releases Next-Generation "Solar Pro" Generative AI LLM on AWS — AWS Press Center](https://press.aboutamazon.com/aws/2024/12/upstage-releases-next-generation-solar-pro-generative-ai-llm-on-aws)
- ["Korea's original LLM 'VARCO' returns, more powerful and multimodal"...NC AI unveils 'VARCO-VISION 2.0' — AI Times Korea](https://www.aitimes.kr/news/articleView.html?idxno=35689)
- [SK Telecom releases A.dot X 4.0 knowledge model as open source — SK Telecom Newsroom](https://news.sktelecom.com/213534)
- [GitHub - SKT-AI/A.X-4.0](https://github.com/SKT-AI/A.X-4.0)
