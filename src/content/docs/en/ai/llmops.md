---
title: LLMOps
description: LLM production operations — evaluation, observability, prompt version management, and cost tracking across vendors.
---

> Last reviewed: September 2026 | This is a fast-moving area subject to quarterly review.

## Overview

After selecting a model ([AI Platforms](../../ai/ai-ml/)) and building a RAG pipeline ([Advanced RAG Patterns](../../ai/rag-patterns/)), you need to **continuously maintain and improve quality in production**. This is LLMOps.

```mermaid
graph LR
    A[Prompt Authoring] --> B[Evaluation] --> C[Deployment] --> D[Monitoring] --> E[Improvement]
    E --> A
```

:::note[Prerequisites & related docs]
For model selection, see [AI Platforms](../../ai/ai-ml/); for building RAG pipelines, see [Advanced RAG Patterns](../../ai/rag-patterns/); for AI security, see [AI Security](../../security/ai-security/). Procurement and billing models (Seat/API tiers, reserved capacity, showback/chargeback) are covered in [LLM Licensing and Cost Management](../../ai/licensing/); this document focuses on **production-runtime cost operations** (budget guardrails, fallback, cost per request).
:::

## Evaluation

### Offline Evaluation

Verify quality before deployment.

| Type | Method | Tools |
| --- | --- | --- |
| **Golden Set** | Measure accuracy against test set with known answers | Custom + auto-scoring |
| **LLM-as-Judge** | Another LLM evaluates response quality | Bedrock Evaluations, Gen AI evaluation service |
| **Human Review** | Humans review samples | Labeling tools (Label Studio, etc.) |
| **Regression Test** | Confirm existing quality after prompt/model change | CI pipeline integration |

### RAG Evaluation Metrics

RAG retrieval/response quality metrics (Recall@K, MRR, NDCG, Faithfulness, Answer Relevance, Context Precision/Recall) and evaluation tools are covered in detail in [Advanced RAG Patterns — Evaluation](../../ai/rag-patterns/#evaluation).

### Vendor Evaluation Tools

| Vendor | Service | Characteristics |
| --- | --- | --- |
| AWS | [Bedrock Evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html) | Automatic evaluation, judge model, human evaluation. Model comparison |
| Azure | [Microsoft Foundry evaluation](https://learn.microsoft.com/azure/foundry/how-to/evaluate-generative-ai-app) | Foundry portal and the Azure AI Evaluation SDK |
| Google Cloud | [Gen AI evaluation service](https://docs.cloud.google.com/gemini/platform/models/evaluation) | Adaptive rubrics, computation metrics, console and SDK |
| Vendor-neutral | [Ragas](https://docs.ragas.io/en/stable/), [DeepEval](https://deepeval.com/) | Open-source LLM application evaluation |

## Prompt/Model Version Management

| Subject | Method | Tools |
| --- | --- | --- |
| **Prompt versions** | Manage prompt templates in Git. Auto-run eval on change | Git + CI |
| **Model versions** | Pin model ID/version in code. A/B test on upgrade | Bedrock Model ID, Azure Deployment |
| **Deployment strategy** | Canary (10% traffic to new version) → full rollout | Routing config |
| **Rollback** | Instant revert to previous prompt/model version | Deployment pipeline |

## Operational Metrics (Monitoring)

| Metric | Meaning | Alert Threshold Example |
| --- | --- | --- |
| **Latency (p50/p99)** | Response time | p99 > 5s |
| **Token Usage** | Input/output token consumption | >200% of daily average |
| **Error Rate** | API error ratio | > 1% |
| **Cache Hit Rate** | Prompt caching effectiveness | < 50% (below expectations) |
| **Cost per Request** | Per-request cost | Budget exceeded |
| **Fallback Rate** | Primary model failure → fallback model | > 5% |

Vendor-specific monitoring:
- AWS: CloudWatch + Bedrock metrics (InvocationLatency, InputTokenCount, OutputTokenCount)
- Azure: Azure Monitor + AI Studio metrics
- Google Cloud: Cloud Monitoring + Vertex AI metrics

### LLM Observability Platforms

Beyond vendor-native monitoring, specialized observability tools exist for LLM workloads. They provide integrated prompt tracing, RAG quality analysis, cost tracking, and evaluation automation.

| Product | Type | Key Features | Notes |
| --- | --- | --- | --- |
| [Arize AI](https://arize.com/) | Commercial | Tracing, eval, drift detection, RAG analysis, guardrail monitoring | [Phoenix](https://github.com/Arize-ai/phoenix) (open-source version) |
| [LangSmith](https://smith.langchain.com/) | Commercial (LangChain) | LangChain/LangGraph native tracing & eval, prompt hub | Natural choice when already using the LangChain ecosystem |
| [Langfuse](https://langfuse.com/) | Open-source | Self-hostable, prompt management, tracing, cost tracking | Self-operable without vendor lock-in |
| [Weights & Biases (Weave)](https://wandb.ai/site/weave) | Commercial | Experiment tracking + LLM tracing + eval | Integrates with ML experiment management |

**Selection criteria:**

- Vendor-native tools (CloudWatch/Azure Monitor) cover basic metrics, but **prompt-level tracing** and **RAG pipeline debugging** require a dedicated tool
- LangSmith for LangChain-based stacks; Arize/Langfuse for framework-agnostic stacks
- Langfuse (self-hosted) or Arize Phoenix (open-source) when data sovereignty matters

### Agent Observability

AI agents have **multi-step trajectories** (plan → tool call → observe → repeat), requiring different metrics than single LLM calls.

| Metric | Description | Why It Matters |
| --- | --- | --- |
| **Tool call success rate** | Correct tool with correct parameters | Fastest drift signal |
| **Trajectory length** | Steps to task completion, retry count | Loop/inefficiency detection |
| **Per-step latency** | P50/P99 per stage (model inference, tool execution) | Bottleneck identification |
| **Session cost** | Tokens (per model) + tool call costs | Budget overrun early warning |
| **Task completion rate** | Goal achieved (success/failure/timeout) | Core business metric |
| **Drift** | Embedding/cluster shifts, behavior change after model version swap | Early detection of quality degradation |
| **Online evaluation score** | Production traffic sampling + LLM-as-Judge | Continuous quality assurance |

**Agent observability tools:**

| Tool | Agent-Specific Features |
| --- | --- |
| [LangSmith](https://www.langchain.com/langsmith) | LangGraph trajectory replay, tool selection analysis, online evaluation |
| [Datadog LLM Observability](https://docs.datadoghq.com/llm_observability/) | Agent decision graph, loop detection, APM correlation |
| [Braintrust](https://www.braintrust.dev/) | Trace → eval dataset → CI gate automation, Topics clustering |
| [Arize AX](https://arize.com/) | Continuous evaluation, trajectory accuracy, drift detection |
| [Galileo](https://www.galileo.ai/) | Luna evaluators (low cost/latency), tool selection quality, failure clustering |
| [AgentCore Observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability-get-started.html) (AWS) | CloudWatch + OTEL auto-instrumentation, session/tool/memory metrics; [estimated cost visibility by session, trace, and span plus fleet-level cost view via AWS Agent Registry](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/) (Preview; fleet view targets agents on AgentCore Runtime) |
| [Amazon CloudWatch Omni](https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/) (AWS) | Agent experiments (CI regression gates) and SLOs, agent cost visibility (Preview; estimates Amazon Bedrock model calls and evaluations), and proactive anomaly detection via [CloudWatch Observations](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/) (Preview; analyzes telemetry without threshold rules) |
| [Azure Foundry Monitoring](https://learn.microsoft.com/azure/ai-foundry/concepts/observability) (Azure) | OTEL-based multi-agent tracing, continuous evaluation, Azure Monitor integration |
| [Vertex AI Tracing](https://cloud.google.com/vertex-ai/docs/model-monitoring/overview) (Google) | Cloud Trace integration, ADK tracing, model + tool timeline |
| [Langfuse](https://langfuse.com/) (Open-source) | Self-hosted, framework-agnostic tracing, cost tracking, prompt management |
| [Phoenix](https://github.com/Arize-ai/phoenix) (Open-source) | OpenInference-based, self-hosted, trace + eval + drift |

:::note
**OTEL (OpenTelemetry) GenAI Semantic Conventions** are becoming the standard layer for agent observability. For framework/vendor-agnostic trace export, choose OTEL-based instrumentation.
:::

## Operational Patterns

| Pattern | Description |
| --- | --- |
| **Model Fallback** | Auto-switch to backup model on primary failure/latency (e.g., primary Claude family → GPT family → Gemini family) |
| **Rate Limit Handling** | Queue or route to alternate provider when vendor rate limit reached |
| **Budget Guardrail** | Daily/monthly cost cap. Reject requests or switch to cheaper model on exceed (e.g., [Amazon Bedrock Gateway](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/) (gated preview for select customers) enforces daily, weekly, or monthly dollar limits tied to IdP or IAM identities) |
| **PII Masking** | Auto-mask PII in prompt/response logs before storage |

## Common Mistakes

- **Deploying prompt/model changes without evaluation** — No regression testing → sudden quality degradation in previously-working responses.
- **Storing PII in prompt/response logs unmasked** — Privacy regulation violation and data breach risk.
- **Single model dependency without fallback** — Vendor rate limits or outages bring down entire service.

## Checklist

- [ ] Golden Set regression tests run automatically in CI on prompt/model changes
- [ ] PII masking applied to all prompt/response logs
- [ ] Fallback strategy configured for automatic failover to alternate model

## Related Documents

- [LLM Licensing and Cost Management](../../ai/licensing/) — procurement and billing models (Seat/API tiers, reserved capacity, showback/chargeback)
- [LLM Channel Selection Guide](../../ai/1p-vs-3p/) — differences between consuming the same FM 1P (direct) vs 3P (via cloud)
- [AI Platforms and Model Comparison](../../ai/ai-ml/) — model catalog, inference unit-cost optimization (caching, batch, routing)
- [FinOps](../../governance/finops/) — cloud cost governance overall
- [Field Deployment](../../about-cloud/field-deployment/) — the role that owns this operations/observability practice as production code in a customer environment

## References

### AWS
- [Bedrock Evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html)
- [Amazon Bedrock AgentCore cost visibility announcement (Preview)](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/)
- [Amazon CloudWatch Omni agent experiments, agent cost, and SLOs announcement](https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/)
- [Amazon CloudWatch Observations announcement (Preview)](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/)
- [Amazon Bedrock Gateway announcement (gated preview)](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/)

### Azure
- [Microsoft Foundry portal evaluation](https://learn.microsoft.com/azure/foundry/how-to/evaluate-generative-ai-app)

### Google Cloud
- [Gen AI evaluation service](https://docs.cloud.google.com/gemini/platform/models/evaluation)
- [Google SRE Book — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)

### Standards & Community
- [Ragas — LLM application evaluation](https://docs.ragas.io/en/stable/)
- [DeepEval](https://deepeval.com/)
