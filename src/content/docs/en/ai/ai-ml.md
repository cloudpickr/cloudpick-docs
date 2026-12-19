---
title: AI Platforms and Model Comparison
description: Compare AI platforms, model catalogs, GPU/AI accelerators, and Applied AI services across vendors.
---

> Last reviewed: October 2026 | This is a fast-moving area subject to quarterly review.

## Overview

:::note
**New to AI?** Read [Getting Started with AI](../../ai/getting-started/) first. This document focuses on service comparison.
:::

### From Traditional ML to Generative AI

| Generation | Core Tech | Characteristics | Cloud Examples |
| --- | --- | --- | --- |
| **Traditional ML** | Regression, classification, clustering | Structured data, feature engineering required | SageMaker, Azure ML, Vertex AI |
| **Deep Learning** | CNN, RNN, Transformer | Unstructured data (image, text, speech). GPU required | GPU instances, managed training platforms |
| **Generative AI** | Foundation models (LLM, multimodal) | Text/image/code generation. Used via API | Bedrock, Microsoft Foundry, Gemini |
| **Agentic AI** | LLM + tool use + autonomous execution | Plans, executes, verifies given a goal | AgentCore, Foundry Agents, [details→](../../ai/agents/) |

**Paradigm shift:** Traditional ML meant "collecting data and training models yourself." The **Transformer architecture** ("Attention Is All You Need") published by Google in 2017 was the turning point. Parallel training on massive text gave rise to foundation models such as GPT and BERT, opening the generative AI era of "calling pre-trained models via API." In agentic AI, these models are evolving to use tools and "complete tasks autonomously."

:::note
The table above is a deep-dive from a model-selection and technical-characteristics angle. For an introductory overview of what each generation is and which way of using AI it leads to, see [Getting Started with AI — Background: The AI Technology Lineage](../../ai/getting-started/#background-the-ai-technology-lineage).
:::

### When This Helps

- **Chatbot/support automation** — Responding to customer inquiries around the clock
- **Document summarization/classification** — Rapidly analyzing large volumes of reports, emails, and contracts
- **Translation/content generation** — Multilingual support, marketing copy generation, automated product descriptions
- **Code writing/review** — Improving developer productivity, detecting security vulnerabilities
- **Data analysis** — Gaining data insights through natural language questions

On-premises AI/ML requires purchasing GPU servers, installing frameworks, and building training infrastructure yourself. In the cloud, you can rent GPUs by the hour and train and deploy models on managed platforms.

## Generative AI Model Types

| Type | Input → Output | Representative Services | Use Cases |
| --- | --- | --- | --- |
| **Text (LLM)** | Text → Text | GPT-6 class, Claude Opus 5.5, Gemini 4 class | Chatbots, summarization, code generation |
| **Image Generation** | Text → Image | GPT Image family, MAI-Image, Gemini image models (Nano Banana family) | Marketing, design |
| **Speech (TTS/STT)** | Text ↔ Speech | Polly, Nova Sonic, MAI-Voice, Azure Speech, Cloud TTS | Transcription, IVR, accessibility, voice agents |
| **Video Generation** | Text → Video | Nova Reel (EOL 2026-09-30), Veo 3.1, Gemini Omni 1.2 Flash | Ads, short-form content |
| **Video Understanding** | Video → Text | Bedrock (TwelveLabs Pegasus), Vertex AI (Gemini), Azure AI Content Understanding, OCI Generative AI (Video Understanding) | Video search, scene analysis, captioning/summarization |
| **Multimodal** | Text+Image (+speech etc. varies by model) → Text | GPT-6 class, Gemini 4 class, Claude Opus 5.5 | Document understanding, image analysis |
| **Embeddings** | Text/Image → Vector | Titan Embeddings, Gemini Embedding, Cohere Embed | RAG, similarity search |

:::note
**Video understanding** describes, searches, and summarizes video as text — a different role from embeddings that turn video into vectors (e.g., TwelveLabs Marengo). Availability and status vary by cloud: regions or eligible customers may be limited (e.g., Bedrock offers it via cross-region inference only), and Preview/GA stages differ, so check each vendor's official docs for current status before adoption.
:::

### Decision Models (System One, Non-Generative)

Most of the types above **generate** content, but since September 2026 a class of models that does not generate text — instead **returning structured decisions to predefined questions** — has been forming rapidly. Vendors call these "decision models" or "System One" models. They take a state and typed questions and return choices, scores, or probabilities with **calibrated confidence**, so software can branch on the result directly without parsing free text. In exchange for giving up flexibility, they offer **low latency, high efficiency, and answers always drawn from the enumerated options**; they are unsuited to complex reasoning or generation (coding, summarization, chatbots).

| Model | Provider | Form | Notes |
| --- | --- | --- | --- |
| **Jev** | TypeSafe AI | Hosted | The model TypeSafe named "System One" and released in mid-September 2026. Typed questions (Noul, Choice, Score) returning probability/confidence decisions. 32,000-token context, $0.042 per 1M input tokens / no output charge, zero data retention. Offered via [Cloudflare Workers AI](https://developers.cloudflare.com/ai/models/typesafe/jev/) |
| **GLiNER2.5-Decide** | Fastino Labs | Open-weight (Apache 2.0) | Released late September 2026. Per the model card, 340M parameters that **run on a CPU without a GPU**. DeBERTa-v3 encoder-based, specialized for operational decisions such as routing, sentiment, yes/no gates, and ordinal scores. Returns probability distributions, confidence, and constraint-feasibility metadata. A decision derivative of the open-source [GLiNER2](https://github.com/fastino-ai/GLiNER2) family |
| **Strands Decider 2B** | Strands Labs | Open-weight (Apache 2.0) | Released early October 2026. Runs locally (CPU, CUDA, MPS, MLX) and returns confidence from the option distribution. Ships the adapter and head; Qwen base weights must be downloaded separately. [Blog](https://strandsagents.com/blog/introducing-strands-decider/) · [GitHub](https://github.com/strands-labs/strands-decider) |

Strands Decider 2B removes the generation head from a Qwen3.5-2B decoder and adds a pointer head (~1M parameters) that selects one of the enumerated options; latency varies widely by task and hardware per the vendor's own measurements (e.g., ~115ms overall median on an RTX 3090).

The models above share a similar input/output contract but differ in **deployment form** (hosted vs. open-weight) and **runtime** (managed API vs. local CPU/GPU). The selection axes are "where will it run (data-residency constraints, edge or not)" and "required accuracy vs. latency."

:::note
Decision models suit tasks where the decision space is clearly enumerated — classification, routing, policy adjudication. For free-form narration, summarization, or generation, a generative LLM is still the right fit; the two are complementary, not substitutes. Since Jev's September 2026 debut this category has grown quickly, including open-source reimplementations, so validate the supported question types, evaluation accuracy, and calibration quality against your own data before adoption. Many published benchmark figures are vendor self-measured, so don't take ranking or superiority claims at face value without independent verification.
:::

## Generative AI Services

### Foundation Model APIs

Instead of training models yourself, you call vendor-hosted large language models (LLMs) via API. Each vendor offers both proprietary and partner models, and the ecosystem is expanding rapidly.

| Provider | Key Models | 1P (Direct) | 3P (Cloud-hosted) |
| --- | --- | --- | --- |
| **OpenAI** | GPT-6 family (GPT-6.3 Astra flagship / GPT-6.2 Sol general / GPT-6.1 Terra visual & computer use / GPT-6 Luna low-cost), GPT-5.6 | [api.openai.com](https://platform.openai.com/) | Azure Foundry, Bedrock |
| **Anthropic** | Claude Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 | [api.anthropic.com](https://platform.claude.com/) | Bedrock, Vertex AI, Foundry |
| **Google** | Gemini 4 family (Carbon/Neon/Hydrogen/Argon), Gemini Helium, and Gemini 3.x Flash class (check [official docs](https://ai.google.dev/) for generation/variant and Preview/GA status), Gemini Omni | [Gemini API](https://ai.google.dev/) | Vertex AI (native) |
| **SpaceXAI (formerly xAI)** | Grok 4.7, Grok Imagine | [x.ai/api](https://x.ai/api) | OCI, Vertex AI, Bedrock, Azure |
| **Moonshot AI** | Kimi K3.1 Pro, Kimi K3 (open-weight), multimodal | [platform.moonshot.ai](https://platform.moonshot.ai/) | Bedrock, OCI (import), self-host |
| **Meta** | Llama 4 (open-weight), Muse family | [llama.com](https://www.llama.com/) | Bedrock, Vertex, Azure, OCI |
| **Amazon** | Nova 1 (Premier/Pro/Lite/Micro/Sonic, etc.) + **Nova 2** (Lite GA, Pro Preview, Nova 2.5 Sonic speech GA), **Amazon Ergo-1.0** (open-weight MoE, GA December 2026) | — (Bedrock only) | Bedrock |
| **Microsoft** | MAI (Image/Voice/Transcribe) | — (Foundry only) | Azure Foundry |
| **Mistral** | Mistral 5 Flash, Mistral 5 Nano (open-weight MoE), Large 4, Small 4 (Codestral 25.08 retires 2026-12-31) | [api.mistral.ai](https://docs.mistral.ai/) | Bedrock, Azure, Vertex |
| **Upstage** | Solar Pro 4, Solar Mini 4.5, Solar Open 2 (open weights; API serving ended 2026-08-12. Solar Pro 3 versions deprecated 2026-10-30) | [console.upstage.ai](https://console.upstage.ai/) | AWS/Azure Marketplace |
| **LG AI Research** | EXAONE 4.x | Direct contract | Marketplace, self-host |

:::note
**1P vs 3P difference** — The same model may differ in feature scope, quotas, and billing depending on channel. See [LLM Channel Selection Guide](../../ai/1p-vs-3p/).
:::

:::note
**Anthropic tiers and version numbers** — Claude Fable 5.2 is a higher (harder) tier than Opus 5.5. Tiers revise on different cadences, so a higher tier's minor version can lead a lower one (e.g., Fable 5.2 > Opus 5.5). Don't infer recency from the number alone. Claude Mythos 5.2 is excluded from this table because it is offered only to organizations in a verification program.
:::

### Cloud Platform Strengths

Each cloud platform hosting the models above provides distinct value-add capabilities:

| Platform | Strengths |
| --- | --- |
| [Amazon Bedrock](https://aws.amazon.com/bedrock/) | Multi-model single API, AgentCore, AWS IAM/VPC integration, EDP consumption |
| [Microsoft Foundry](https://azure.microsoft.com/products/ai-services/openai-service) | Primary OpenAI channel, M365/GitHub integration, Foundry Local (air-gapped), PTU |
| [Vertex AI / Gemini Platform](https://cloud.google.com/vertex-ai) | Native Gemini, 1M-token context (Gemini 4), Model Garden 200+ models, ADK |
| [OCI Enterprise AI](https://docs.oracle.com/iaas/Content/generative-ai/home.htm) | Oracle DB integration, dedicated GPU clusters (RDMA), 10TB egress free |

### AI Agents / RAG

| Vendor | Agent Platform | RAG |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | [Bedrock Knowledge Bases](https://aws.amazon.com/bedrock/knowledge-bases/) — Managed KB (Smart Parsing, Agentic Retriever), Web Search |
| Azure | [Microsoft Foundry Agents](https://learn.microsoft.com/azure/foundry/agents/overview) | Azure AI Search |
| Google Cloud | [Gemini Enterprise Agent Platform](https://cloud.google.com/products/agent-builder) | RAG Engine |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/iaas/Content/generative-ai/agents.htm) | OCI Search integration |

### Code Assistants / AI Agents

Coding agents (Kiro, Claude Code, Codex, Copilot, etc.) and agent platforms (AgentCore, Foundry Agents, etc.) are covered in [AI Agents](../../ai/agents/).

## ML Platforms

For organizations that need to train and deploy their own models.

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | SageMaker AI | Training, tuning, deployment, MLOps |
| Azure | Azure Machine Learning | Notebooks, AutoML, pipelines, model registry |
| Google Cloud | Vertex AI | Training, deployment, pipelines, Feature Store |
| OCI | OCI Data Science | Notebooks, training/deployment, pipelines |

### GPU / AI Accelerators

Vendor GPU instances for model training/inference (Blackwell B200/GB200, Hopper H100/H200, A100), custom AI chips (AWS Trainium/Inferentia, Azure Maia, Google TPU), and reserved/spot options are consolidated — together with per-generation spec/performance and regional availability — in [Multicloud AI — GPU Availability](../../ai/multicloud-ai/#gpu-availability).

Once you have chosen GPU instances, how to combine them into a cluster for training/inference (network, placement, distributed training, Kubernetes, capacity, cost) is covered in the [GPU Infrastructure](../../ai/gpu-infra/workload-and-architecture/) document set.

## Key Differences

**Amazon Bedrock** — Provides access to a wide range of provider models — including its own **Amazon Nova** models (1st-generation Premier/Pro/Lite/Micro/Sonic, etc., and **Nova 2** Lite/Pro, etc. — check the [official model list](https://aws.amazon.com/nova/models/) for generation and availability status), the open-weight model **Amazon Ergo-1.0** (GA December 2026), as well as Anthropic Claude, the OpenAI GPT series, and more — through a single API. It offers a broad model selection, and its strength lies in operational capabilities such as AgentCore for building AI agents.

**Microsoft Foundry** — Formerly Azure AI Foundry, now the unified upper-level platform that consolidated the brand. It is the primary channel for using OpenAI models (the GPT-6 family — GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna, etc. — and the GPT-5.6 family) in enterprise environments, and it also offers a wide range of third-party models such as Anthropic and Meta. It has added its own **MAI model family** (MAI-Image-2.6 GA and 2.7 Preview, Voice, Transcribe — check the [Foundry model documentation](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image) for status) and **Foundry Local** (for local/air-gapped execution). Its greatest strength is deep integration with the existing Microsoft ecosystem, including Microsoft 365, GitHub, and Power Platform.

**Gemini Enterprise Agent Platform** — A full agent-centric overhaul of the former Vertex AI. Its strengths are the native multimodal capabilities of Google's own **Gemini 4 family** (Carbon/Neon/Hydrogen/Argon), **Gemini Helium**, and Gemini 3.x Flash class (check the [official documentation](https://cloud.google.com/vertex-ai/generative-ai/docs) for each variant's generation and Preview/GA status and limits) and its TPU infrastructure. Its differentiators are long context, reasoning mode, **Gemini Omni** (multimodal), low-code agent development through Agent Studio, and integration with Google Search/BigQuery. Gemini Helium (GA 2026-12-18), Neon, and Carbon are limited to verified enterprise customers in select regions, while Gemini 4 Argon was deprecated on the Gemini API (1P) on 2026-12-15 with existing project requests automatically routed to Carbon, though it remains GA on the Agent Platform.

**OCI Enterprise AI** — An expanded platform that evolved from the former OCI Generative AI. It hosts models such as Cohere, Meta Llama, SpaceXAI Grok, and Google Gemini on OCI infrastructure, and supports high-performance workloads with Dedicated AI Clusters and RDMA-based Bare Metal GPUs. It has added **AI Guardrails** (content moderation, PII detection, prompt injection defense) and **Enterprise AI Agents** (GA). Through its partnership with OpenAI, OpenAI models (API) and Codex are available on the OCI Marketplace via Oracle Universal Credits, and its strength is native integration with Oracle Database and applications.

:::tip[AI System Lifecycle & Enterprise Adoption Matrix]
The 7-stage end-to-end AI System Life Cycle, 4-Tier adoption matrix with control boundaries, technical task selection guide, and MLOps vs LLMOps operational frameworks are detailed comprehensively in [AI System Lifecycle and Engineering](../../ai/lifecycle/).
:::

## Where AI Adoption Is Expanding

### Applied AI (Industry-Specific Turnkey Services)

| Area | Vendor Services | Trend (2025–2026) |
| --- | --- | --- |
| Contact center | Amazon Connect, Azure Contact Center, Google CCAI | Copilot → autonomous agent transition |
| Document processing | Textract, Document Intelligence, Document AI | Combined with LLM/multimodal reasoning |
| BI | AWS Quick, Copilot in Power BI, Gemini in Looker | Agentic analytics, dashboard agents |
| Healthcare | Amazon Connect Health, Azure Health Bot | HIPAA-compliant agents |

### Physical AI (Connecting to the Physical World)

Physical AI — connecting AI to the physical world of sensors, robots, and equipment (edge inference, digital twins and simulation, robotics foundation models) — is covered in detail from a vendor-neutral perspective in the dedicated [Physical AI](../../ai/physical-ai/overview/) document.

## Multicloud Model Access (2025–2026)

In 2025–2026, model providers expanded their cloud distribution channels. OpenAI and Microsoft also amended their agreement to allow OpenAI to offer its products through multiple clouds.

| Event | Impact |
| --- | --- |
| **OpenAI–Microsoft agreement amended (2026.04)** | Microsoft’s license became non-exclusive, and Azure remains the default first-release platform |
| **OpenAI models on Bedrock (2026.04–06)** | Limited preview began in April, followed by GA for GPT-5.5 and GPT-5.4 in June |
| **Grok multicloud availability (2025–2026)** | Grok 4 on Azure AI Foundry (2025.09). Grok 4.7 on Google Cloud, OCI, and Bedrock, with AWS GovCloud (US) added in 2026.10 |
| **Anthropic Claude channel expansion** | Available on Microsoft Foundry in addition to Bedrock/Vertex |
| **GPT-6 family and Claude Opus 5.5 launch (2026.09)** | GPT-6 Astra, Sol, and Luna on the OpenAI API. Claude Opus 5.5 on the Claude API, Bedrock, Google Cloud, and Foundry |
| **Gemini 4 and Claude Fable 5.2 release (2026.11)** | Gemini 4 (Hydrogen, Carbon, Neon) GA on the Gemini Enterprise Agent Platform; Fable 5.2 available through the API, Bedrock, Vertex, and Foundry |
| **Amazon Ergo-1.0 GA on Bedrock (2026.12)** | AWS's own open-weight model is served on Bedrock, and the weights can also be downloaded from Hugging Face |

**Operational implications:**

- You can access the same model through multiple channels without being locked into a single cloud vendor
- Model selection now considers not only "which model" but also "which platform offers more favorable cost, SLA, and region coverage"
- See [Multicloud AI](../../ai/multicloud-ai/) for detailed multi-vendor combination strategies

## Inference Cost Optimization

The primary cost of generative AI comes from **inference**. Below are cost-reduction options introduced by vendors across 2025–2026.

| Strategy | Description | Vendor Support |
| --- | --- | --- |
| **Flex/Batch Inference** | Use a Flex tier or asynchronous batch processing to cut costs for latency-tolerant tasks | Amazon Bedrock Flex, Azure OpenAI Batch API, Gemini batch inference |
| **Model Routing** | Route requests to smaller or more capable models based on complexity | Bedrock intelligent prompt routing, Bedrock smart routing (preview for select customers), custom routing |
| **Prompt Caching** | Reuse prompt prefixes or context to reduce input costs on cache hits | Anthropic Prompt Caching, OpenAI Prompt Caching, Gemini Context Caching |
| **Long Context vs RAG** | Extended context windows (1M+ tokens) may eliminate RAG need | Gemini 4 class, Claude Opus |
| **GPU Instance Cost Comparison** | Compare instance costs for the required GPU and throughput | Consult vendor pricing pages |

:::note
Inference pricing changes frequently. Check each vendor's official pricing page for current rates. Cost tracking and budget management are detailed in [LLMOps](../../ai/llmops/).
:::

## Common Mistakes

- **Starting with fine-tuning** — RAG often suffices; fine-tuning wastes cost/time on problems RAG can solve.
- **Not pinning model versions** — Vendor model updates can silently degrade production prompt quality.
- **Single model for all workloads** — Using frontier models for simple classification tasks inflates costs. Route by task complexity.

## Checklist

- [ ] Selected models matching workload characteristics and compared cost/quality
- [ ] Pinned model ID/version in code; upgrades go through evaluation before rollout
- [ ] Following staged approach: RAG → Fine-tuning → Train from scratch

## References

### AWS
- [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/)
- [Amazon SageMaker AI](https://docs.aws.amazon.com/sagemaker/)
- [Kiro](https://kiro.dev/)

### Azure
- [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)
- [Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/)

### Google Cloud
- [Google Cloud Gemini platform](https://docs.cloud.google.com/gemini/platform)
- [Gemini API](https://aistudio.google.com/docs)

### OCI
- [OCI AI Services](https://www.oracle.com/artificial-intelligence/ai-services/)
- [OCI Data Science](https://docs.oracle.com/en-us/iaas/Content/data-science/using/home.htm)
- [OCI Enterprise AI](https://docs.oracle.com/en-us/iaas/Content/generative-ai/home.htm)
