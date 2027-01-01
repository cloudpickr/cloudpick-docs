---
title: "AI System Lifecycle and Engineering"
description: "Explains the 7-stage AI system lifecycle based on NIST AI RMF and ISO/IEC 5338, the 4-Tier enterprise adoption matrix, and MLOps vs LLMOps operational frameworks."
---

> Last reviewed: October 2026

## Overview

:::tip[This document is the AI adoption journey map]
It spans the full cycle: "why AI → what to buy → how to build → how to operate & govern → deploy to the field." Pick a role-based quick entry point in [Getting Started with AI](../../ai/getting-started/), then use the [4-Tier Adoption Matrix](#4-tier-enterprise-adoption-matrix) here to find the path that fits your role and maturity.
:::

Just as software engineering follows the **SDLC (Software Development Life Cycle)** from requirements analysis to maintenance, AI systems also follow a systematic lifecycle.

However, AI systems have fundamental differences compared to traditional software:
- **Probabilistic Behavior** — Even identical inputs can yield varying outputs, meaning deterministic unit tests alone cannot guarantee quality.
- **Data Dependency and Drift** — Even without code changes, aging training data or shifts in real-world data distributions (Data Drift, Concept Drift) degrade system performance over time.
- **Multi-Dimensional Governance** — Systems must continuously govern risks unique to AI, including hallucinations, bias, PII leakage, and prompt injection attacks.

Referencing global standard frameworks such as NIST AI RMF 1.0 (Govern–Map–Measure–Manage) and ISO/IEC 5338 (AI system life cycle processes), the **AI System Life Cycle** encompasses the following end-to-end stages:

---

## 7-Stage AI System Lifecycle

```mermaid
graph LR
    A[1. Problem Framing<br/>& Governance] --> B[2. Data Prep<br/>& Governance]
    B --> C["3. Model Strategy<br/>(Buy/Build/Train)"]
    C --> D[4. App Building<br/>& Pipelines]
    D --> E[5. Multi-Dim Eval<br/>& Verification]
    E --> F[6. Deployment<br/>& Serving]
    F --> G[7. Continual Ops<br/>& Observability]
    G --> B
```

### 1. Problem Framing & Governance
- **Business Value Assessment** — Define return on investment (ROI), key performance indicators (KPIs: latency, task completion rate, cost caps).
- **Regulatory & Compliance Mapping** — Establish data privacy, network isolation, and intellectual property (IP) protection requirements upfront.
- **AI Suitability Check** — Prevent the anti-pattern of applying expensive Large Language Models (LLMs) to problems better solved by rule-based logic or simple heuristics. For a beginner-level entry decision, see the four-question gate in [Getting Started with AI — Decide First](../../ai/getting-started/#decide-first-is-ai-the-right-fit-for-this-problem).

### 2. Data Preparation & Governance
- **Data Pipeline Engineering** — Ingest structured/unstructured data, sanitize, chunk, and maintain semantic metadata catalogs.
- **Privacy & Security Enforcement** — Enforce PII masking and role/attribute-based access controls (RBAC/ABAC) starting from ingestion.
- **Quality Management** — Generate vector embeddings and maintain up-to-date document catalogs for RAG. See [Vector Store](../../ai/vector-store/).

### 3. Model Strategy Selection
- **Adoption Path Decision** — Choose between turnkey SaaS (Buy), managed RAG assembly (Assemble), custom API engineering (Build), or dedicated pretraining/fine-tuning (Train) based on organizational capabilities and TCO.
- **Model Size Optimization** — Rather than defaulting to frontier models everywhere, design composite routing architectures using lightweight models (Small/Flash) and reasoning models. See [1P vs 3P Models](../../ai/1p-vs-3p/).

### 4. Application Engineering & Pipelines
- **Prompt & RAG Pipelines** — Implement few-shot prompting, ReAct frameworks, semantic routing, and hybrid retrieval. See [Advanced RAG Patterns](../../ai/rag-patterns/).
- **Tool Integration & Agent Design** — Connect function calling, backend REST APIs, and database connectors to build autonomous execution agents. See [AI Agents](../../ai/agents/).
- **Training Pipelines** — Build distributed training and fine-tuning pipelines when training custom model weights. For parallelism strategies (TP/PP/DP) and GPU cluster setup, see [GPU Infrastructure — Distributed Training Standard Architecture](../../ai/gpu-infra/distributed-training/).

### 5. Multi-Dimensional Evaluation & Verification
- **Offline Benchmarks (Golden Sets)** — Measure ground-truth accuracy, recall, and precision against curated test sets.
- **LLM-as-a-Judge & RAG Metrics** — Continuously evaluate Faithfulness, Answer Relevance, and Context Precision.
- **Red Teaming & Security Validation** — Test resilience against prompt injections, system jailbreaks, and data extraction attacks. See [AI Security](../../security/ai-security/).

### 6. Deployment & Serving
- **Inference Architecture** — Configure serverless API endpoints, containerized high-throughput inference engines (vLLM, TensorRT-LLM), or edge on-device runtimes.
- **Traffic Governance** — Implement canary deployments, blue/green rollouts, rate limiting, and token quota controls.

:::note[Integration with Field Deployment (FDE)]
For one execution model that embeds production code into a customer's network-isolated or air-gapped infrastructure and complex legacy environments, see [Field Deployment](../../about-cloud/field-deployment/).
:::

### 7. Continual Operations & Observability
- **Continuous Monitoring** — Track token consumption, P99 latency, and user feedback (thumbs up/down) in real time.
- **Feedback Loops** — Ingest production edge cases into regression eval suites to continually refine prompt templates and knowledge bases.

---

## 4-Tier Enterprise Adoption Matrix

Selecting an AI delivery model depends not only on the technical task, but fundamentally on **target personas (who builds and uses it)** and the **control and operational responsibility boundary**.

| Delivery Model | Target Persona | Control & Responsibility Boundary | UI/UX Interaction Surface | Representative Cloud Solutions | Typical Enterprise Use Cases |
| --- | --- | --- | --- | --- | --- |
| **Tier 1<br/>(Buy)** | **Non-technical business users**<br/>(Sales, HR, legal, general staff) | • **Full vendor responsibility (Turnkey SaaS)**<br/>• Vendor manages weights, infra, and base guardrails<br/>• Customer manages prompts and enterprise data inputs | • In-app embedded Copilots<br/>• Standalone web chat UI | • Microsoft 365 Copilot<br/>• Google Workspace Gemini<br/>• Salesforce Agentforce<br/>• ChatGPT Enterprise | • Company-wide drafting & email<br/>• Meeting summarization & scheduling<br/>• CRM contact & sales briefing |
| **Tier 2<br/>(Assemble)** | **Citizen developers / Analysts**<br/>(Domain & business logic experts) | • **Shared responsibility (Managed Assemble)**<br/>• Vendor manages model hosting & RAG engine<br/>• Customer manages knowledge DB, workflows & integrations | • Drag-and-drop visual studios<br/>• Slack/Teams bot embed | • Microsoft Copilot Studio<br/>• Amazon SageMaker Unified Studio (Bedrock)<br/>• Gemini Enterprise Agent Platform (formerly Vertex AI Agent Builder)<br/>• Dify, Flowise | • HR policy Q&A bots<br/>• Customer support Tier-1 FAQ bots<br/>• Departmental data collection bots |
| **Tier 3<br/>(Build)** | **Software engineers**<br/>(App & backend dev teams) | • **Customer-driven development (Custom Orchestration)**<br/>• Leverage vendor foundation model APIs<br/>• Customer controls custom code, LoRA tuning & guardrails | • Custom web/mobile app UX<br/>• Background headless agents<br/>• Backend REST/gRPC APIs | • Amazon Bedrock API + AgentCore<br/>• Microsoft Foundry SDK<br/>• Gemini platform API + ADK<br/>• LangChain / Microsoft Agent Framework (formerly Semantic Kernel) | • ERP custom inventory agents<br/>• In-app customer search & recommendations<br/>• CI/CD failure auto-triage agents |
| **Tier 4<br/>(Train & Ops)** | **ML engineers / Data scientists**<br/>(Infrastructure & modeling experts) | • **Full customer control (Weights & Infrastructure)**<br/>• Own GPU cluster infrastructure and weights<br/>• Dedicate team to custom MLOps pipelines and serving | • Jupyter/VS Code IDEs<br/>• MLOps orchestration pipelines<br/>• Dedicated inference endpoints | • Amazon SageMaker AI<br/>• Azure Machine Learning<br/>• Gemini Enterprise Agent Platform Pipelines (formerly Vertex AI)<br/>• OCI Data Science | • Financial fraud detection (FDS)<br/>• Large-scale supply chain forecasting<br/>• Domain-specialized model fine-tuning |

:::note[Essence of Tiers: Responsibility and Control Trade-off, Not a Maturity Ladder]
These 4 Tiers are not a mandatory sequential maturity ladder. Instead, they represent **the trade-off axis between operational burden (TCO) and necessary control (IP protection, precision tuning)**. Most global enterprises deploy Tier 1/2 for broad enterprise productivity while simultaneously focusing Tier 3/4 on core differentiated business capabilities.
:::

### Next steps by role

Once you have settled on your tier and role, move to the next practical document.

- **Executives / decision-makers (Tier 1–2 decision)** — narrow candidates in [AI platforms and model comparison](../../ai/ai-ml/), then choose a procurement path via [LLM channel selection](../../ai/1p-vs-3p/) and [Licensing and cost](../../ai/licensing/).
- **Architects (Tier 2–3 design)** — set the model/control boundary here, then take deployment architecture to [Multi-cloud AI](../../ai/multicloud-ai/) and the security boundary to [AI security](../../security/ai-security/).
- **Developers (Tier 3 build)** — implement in order: [Prompt engineering](../../ai/prompt-engineering/) → [RAG patterns](../../ai/rag-patterns/) → [AI agents](../../ai/agents/).
- **Operators / platform (Tier 3–4 operations)** — build evaluation, cost, and observability with [LLMOps](../../ai/llmops/).
- **Governance** — pair this document's [problem framing & governance](#1-problem-framing--governance) stage with the rollout/governance framework in the [Agent adoption guide](../../ai/agent-adoption/).
- **Field deployment (FDE)** — for landing the designed system as production code in customer network-isolated/legacy environments, see [Field deployment](../../about-cloud/field-deployment/).

---

## Technical Task Selection Guide

The table below takes a practical **routing** view that maps requirements directly to approaches, technologies, and docs. If you are new to AI and want a simple → advanced **learning order**, see [Getting Started with AI — When to Use Which Method](../../ai/getting-started/#when-to-use-which-method).

| Requirement | Recommended Approach | Key Technologies & References |
| --- | --- | --- |
| Natural language conversation, summarization, translation | Foundation model APIs | [AI Platforms & Model Comparison](../../ai/ai-ml/) |
| Internal document search & question answering | RAG (Foundation model + Vector store) | [Advanced RAG Patterns](../../ai/rag-patterns/), [Vector Store](../../ai/vector-store/) |
| Multi-step autonomous task automation | AI Agents (tool calling + planning) | [AI Agents](../../ai/agents/), [Agent Adoption Guide](../../ai/agent-adoption/) |
| Enforcing custom style, format, or tone | Fine-tuning or LoRA adapters | Foundation model fine-tuning |
| Image/object recognition, OCR | Pre-trained vision models or CV APIs | Document AI, Amazon Rekognition, etc. |
| Time-series forecasting, tabular anomaly detection | Traditional ML algorithms | SageMaker AI, Gemini platform (formerly Vertex AI), and other traditional ML platforms |
| Ultra-lightweight edge or on-device serving | Small open models + Quantization | ONNX Runtime, TensorRT-LLM, vLLM |

---

## Workload Operational Frameworks: MLOps vs LLMOps

In the continual operations phase, engineering practices diverge into two specialized execution pillars based on workload and data characteristics: **MLOps** and **LLMOps / GenAIOps**.

```mermaid
graph TD
    A[AI System Life Cycle] --> B[Traditional ML · Deep Learning]
    A --> C[Foundation Models · Generative AI]
    B --> MLOps["<b>MLOps</b><br/>• Feature stores & data versioning<br/>• Continuous retraining pipelines<br/>• Data and concept drift detection<br/>• Model registry & endpoint management"]
    C --> LLMOps["<b>LLMOps / GenAIOps</b><br/>• Prompt template version control<br/>• RAG faithfulness & retrieval evaluation<br/>• Token usage & budget governance<br/>• Real-time hallucination & safety guardrails<br/>• Agent trajectory & step observability"]
```

### Key Differences Comparison

| Area | Traditional ML (MLOps) | Generative AI (LLMOps / GenAIOps) |
| --- | --- | --- |
| **Core Assets** | Datasets, features, compiled model weight binaries | Prompt templates, vector indexes, embeddings, guardrails |
| **Iteration Cycles** | Weeks to months for full model retraining | Minutes for prompt tuning, hours for RAG index updates |
| **Quality Evaluation** | F1-Score, RMSE, AUC-ROC statistical metrics | Golden Sets, LLM-as-a-Judge, hallucination rate, guardrails |
| **Cost Profile** | Primarily upfront training GPU costs (CAPEX-like) | Continuous per-token runtime execution costs (OPEX-like) |
| **Primary Tools** | Kubeflow, MLflow, SageMaker Pipelines | LangSmith, Arize Phoenix, AgentOps (Prompt flow retiring April 2027) |

For detailed LLMOps architectures and tracing techniques, see [LLMOps](../../ai/llmops/).

---

## Integration with DevOps

AI systems do not operate in isolation; they integrate directly with enterprise DevOps and platform engineering practices:

- **CI/CD Integration** — Integrate prompt regression testing and RAG evaluation stages into application delivery pipelines ([CI/CD](../../devops/cicd/)) to catch degradation before release.
- **Infrastructure as Code (IaC)** — Provision vector databases, GPU node pools, and serving endpoints with [IaC](../../devops/iac/) for reproducible environments. For scheduling, quotas, and sharing of GPU node pools, see [GPU Infrastructure — GPU Kubernetes and Scheduling](../../ai/gpu-infra/kubernetes-and-scheduling/).
- **Unified Observability** — Correlate traditional infrastructure metrics (CPU, GPU, memory) with AI application metrics (token spend, hallucination rate, user satisfaction) in a single pane of glass ([Observability](../../devops/observability/)).

---

## References

- [AI Getting Started](../../ai/getting-started/) — Fundamental AI concepts and enterprise decision paths
- [AI Platforms & Model Comparison](../../ai/ai-ml/) — Cloud vendor AI platform and foundation model comparison
- [LLMOps](../../ai/llmops/) — Generative AI and agent production operational framework
- [AI Security](../../security/ai-security/) — Prompt injection, jailbreaks, and AI guardrails
- [DevOps Getting Started](../../devops/getting-started/) — Cloud software development and delivery pipelines
