---
title: Multicloud AI
description: Multicloud AI architecture patterns, RAG pipelines, and GPU availability compared across vendors.
---

> Last reviewed: September 2026 | This is a fast-moving area subject to quarterly review.

:::note
This is advanced content. If new to AI service comparison, read [Getting Started with AI](../../ai/getting-started/) and [AI Platforms](../../ai/ai-ml/) first.
:::

## Why Multicloud AI

Each cloud vendor has distinct AI/ML strengths. Combining services matched to workload characteristics — without single-vendor lock-in — yields benefits in cost, performance, and model diversity.

- **AWS** — Bedrock/SageMaker AI. Largest model catalog + custom AI chips (Trainium/Inferentia)
- **Azure** — Microsoft Foundry. OpenAI GPT series primary + Microsoft ecosystem integration
- **Google Cloud** — Gemini platform. Native Gemini multimodal + TPU infrastructure
- **OCI** — OCI Enterprise AI. Dedicated AI Clusters (dedicated GPU) + 10 TB egress free monthly

:::note
For a detailed comparison of each vendor's AI platform, model catalog, and fine-tuning options, see [AI Platforms](../../ai/ai-ml/).
:::

## GPU Availability

GPU instances essential for AI training and inference are compared across major CSPs.

### NVIDIA GPU Generation Comparison

| Spec | H100 (Hopper) | H200 (Hopper) | B200 (Blackwell) | GB200 (Blackwell) |
| --- | --- | --- | --- | --- |
| **Memory** | 80GB HBM3 | 141GB HBM3e | 180GB HBM3e | 372GB (Superchip) |
| **Bandwidth** | 3.35 TB/s | 4.8 TB/s | Up to 8 TB/s | 16 TB/s (Superchip) |
| **NVLink** | 900 GB/s | 900 GB/s | 1.8 TB/s | NVL72 domain |
| **TDP** | 700W | 700W | 1000W | 1200W (GPU) |
| **Best for** | General training/inference | Large inference, long context | Next-gen training | Trillion-parameter frontier models |
| **Memory (vs H100)** | 1× | ~1.8× | ~2.3× | ~4.7× (Superchip) |

:::note
Inference throughput (tokens/sec, etc.) varies widely by model, precision, batch size, framework, and system configuration. Benchmark multiples such as "n× vs H100" are tied to specific conditions in vendor-published materials, so check the [NVIDIA datasheets](https://www.nvidia.com/en-us/data-center/) and each CSP's instance documentation before adopting.
:::

**Selection guide:**
- **H100/H200** — Relatively wide region availability. Suited to mid-scale training, fine-tuning, and general inference. H200 shares the same architecture family as H100 but has more memory and bandwidth, favoring long-context inference.
- **B200 / B300 (Blackwell, Blackwell Ultra)** — The flagship generation actually offered on cloud in 2026. B300 (Blackwell Ultra) is GA via AWS EC2 P6-B300 and expanding across regions, with more GPU memory and better quantized-inference efficiency than B200. Per-GPU memory is listed as 263–288GB depending on the vendor page. Native FP4 support tends to improve inference efficiency, but actual throughput should be measured per workload.
- **NVIDIA Rubin** — AWS EC2 P7-VeraRubin UltraServers (us-east-1) and P7-Rubin instances (us-west-2) became generally available on December 1, 2026. Available through EC2 Capacity Blocks for ML and AWS AI Factories. Check each vendor's official documentation for availability of Rubin-class systems elsewhere.
- **GB200 NVL72** — Combines Grace CPU + B200 GPU into a Superchip. Links many GPUs in a single NVLink domain for training extremely large models. Region availability and commitment capacity can be limited.

:::note
Most enterprise AI workloads (RAG inference, fine-tuning, mid-scale training) are well served by **H100/H200**. Choose B200 when large-scale training or high inference throughput is required, and GB200 only for frontier-model training. Choose the minimum GPU tier matching your workload — higher generations have limited region availability and harder reservation.
:::

### Vendor GPU Instances

| GPU | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| NVIDIA Rubin | [P7-VeraRubin UltraServers / P7-Rubin](https://aws.amazon.com/ec2/instance-types/p7/) (GA) | Confidential NVL72 tech showcase | [A5X](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines) (SLA does not apply) | Check official docs |
| **B200 (Blackwell)** | [P6-B200](https://aws.amazon.com/ec2/instance-types/p6/) (8×B200 180GB) | No standalone B200 series | [A4](https://cloud.google.com/blog/products/compute/introducing-a4-vms-powered-by-nvidia-b200-gpu-aka-blackwell/) (8×B200) | BM.GPU.B200.8 (8×B200) |
| **GB200 (NVLink)** | [P6e-GB200 UltraServer](https://aws.amazon.com/ec2/instance-types/p6/) (up to 72 GPUs) | ND GB200-v6 (NVLink domain) | [A4X](https://cloud.google.com/blog/products/compute/new-a4x-vms-powered-by-nvidia-gb200-gpus) (GB200 NVL72) | BM.GPU.GB200.4 |
| H100 instances | [p5.48xlarge](https://aws.amazon.com/ec2/instance-types/p5/) (8×H100 80GB) | [ND H100 v5](https://learn.microsoft.com/en-us/azure/virtual-machines/nd-h100-v5-series) (8×H100 80GB) | [a3-highgpu-8g](https://cloud.google.com/compute/docs/gpus#h100-gpus) (8×H100 80GB) | [BM.GPU.H100.8](https://docs.oracle.com/en-us/iaas/Content/Compute/References/computeshapes.htm) (8×H100 80GB) |
| A100 instances | [p4d.24xlarge](https://aws.amazon.com/ec2/instance-types/p4/) (8×A100 40GB) | [ND A100 v4](https://learn.microsoft.com/en-us/azure/virtual-machines/nda100-v4-series) (8×A100 40GB) | [a2-highgpu-8g](https://cloud.google.com/compute/docs/gpus#a100-gpus) (8×A100 40GB) | [BM.GPU.A100-v2.8](https://docs.oracle.com/en-us/iaas/Content/Compute/References/computeshapes.htm) (8×A100) |
| RTX PRO / Inference-Optimized | [G7](https://aws.amazon.com/ec2/instance-types/g7/) (NVIDIA RTX PRO 4500 Blackwell) | — | — | — |
| **Custom AI Chips** | Trainium3 (EC2 Trn3 UltraServers, GA), Trainium2 (Trn2), Inferentia2 (Inf2). Trainium3SR (limited preview) uses Trainium3 for prefill and an SRAM-based chip for decode. Trainium4 is planned for the second half of 2027. | Maia 200 (Microsoft production inference), Maia 300 (production in 2027). No Maia customer VM series in Azure VM sizes. | Ironwood (TPU7x, 7th generation, GA), Trillium (v6e), and upcoming 8th-generation TPU 8t/8i families | — |
| **Reserved Options** | Reserved Instances, Savings Plans | Reserved VM Instances | CUD (Committed Use Discount) | Capacity Reservations |
| **Spot/Preemptible** | Spot Instances | Spot VMs | Spot VMs | Preemptible Instances |

:::caution
GPU instance pricing varies significantly by region, commitment term, and availability. Check each vendor's pricing calculator for current rates.
:::

:::note
**Confidential AI inference:** If model IP or sensitive input data must be protected even while being processed, **confidential computing GPUs** (Azure NCCads H100 v5, GCP A3 High Confidential VM) are an option. For a vendor comparison of confidential computing, see [Data Protection — Confidential Computing](../../security/data-protection/#confidential-computing).
:::

:::note
This section is a catalog/comparison of "which GPUs exist." Designing and operating a cluster that combines multiple GPUs for training/inference (network, placement, distributed training, Kubernetes, capacity, cost) is covered in the [GPU Infrastructure](../../ai/gpu-infra/workload-and-architecture/) document set.
:::

## RAG Pipeline Services

A RAG (Retrieval-Augmented Generation) pipeline combines a vector database, embedding model, LLM, and orchestration. Key services by vendor:

- **AWS** — OpenSearch Serverless + Titan Text Embeddings + Bedrock Knowledge Bases
- **Azure** — Foundry IQ (Azure AI Search) + Microsoft Foundry
- **Google Cloud** — Vector search in Gemini + Gemini Embedding + RAG Engine
- **OCI** — Search with OpenSearch/Oracle AI Database 26ai + Cohere Embed 4 + Enterprise AI Agents

:::note
For RAG implementation patterns (hybrid search, chunking, re-ranking, orchestration), see [Advanced RAG Patterns](../../ai/rag-patterns/).
:::

## Architecture Selection Patterns

| Pattern | Description | When to Use |
| --- | --- | --- |
| Single CSP AI Platform | Use one cloud's models, data, and deployment tools | Operational simplicity is top priority |
| Model Distribution | Use multiple CSP APIs; application runs in one place | Need to compare model quality and cost |
| Data Proximity | Embed/search/infer where the data lives | Data movement cost or regulation matters |
| Central RAG Platform | Common RAG layer calling multiple CSP models | Org-wide shared AI platform needed |

## Design Considerations

- **Data movement costs** — Moving large documents, embeddings, and logs between clouds incurs egress charges.
- **Data sovereignty** — PII, financial, and health data require clear storage/processing location boundaries.
- **Model dependency** — Avoid coupling to specific vendor API formats, token limits, or function-calling conventions. Add an abstraction layer.
- **Observability** — Monitor prompts, responses, token usage, latency, and cost together.
- **Security** — Control prompt injection, sensitive data exfiltration, and excessive agent permissions.

:::note
Multicloud AI is not about using every vendor simultaneously. The goal is selecting only the combinations needed based on data location, model quality, cost, and regulatory requirements.
:::

## Common Mistakes

- **Adopting all vendors' AI services at once** — Multicloud AI means selecting needed combinations, not running everything in parallel. Ops complexity and cost explode.
- **Not estimating data movement costs upfront** — Embeddings, documents, and logs crossing clouds incur larger-than-expected egress fees.
- **Direct coupling to model API formats** — Without an abstraction layer, model/vendor swaps become extremely difficult.

## Checklist

- [ ] Clearly defined rationale for multicloud AI (model quality, cost, regulation)
- [ ] Estimated data movement costs (egress) and evaluated data-proximity architecture
- [ ] Abstraction layer (LangChain, etc.) in place for vendor-swappable model calls

## References

### AWS
- [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/)
- [Amazon SageMaker AI](https://docs.aws.amazon.com/sagemaker/)

### Azure
- [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/)
- [Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)

### Google Cloud
- [Gemini platform](https://docs.cloud.google.com/gemini/platform)
- [Gemini API](https://ai.google.dev/gemini-api/docs)

### OCI
- [OCI AI Services](https://www.oracle.com/artificial-intelligence/ai-services/)
- [OCI Enterprise AI](https://docs.oracle.com/en-us/iaas/Content/generative-ai/home.htm)
