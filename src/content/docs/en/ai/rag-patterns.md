---
title: Advanced RAG Patterns
description: Limitations of basic RAG and advanced patterns including chunking, re-ranking, and query expansion based on vendor guides.
---

> Last reviewed: December 2026 | This is a fast-moving area subject to quarterly review.

:::note
For RAG basics (vector stores, embeddings, basic retrieval), read the RAG section in [Getting Started](../../ai/getting-started/) and [Vector Stores and Embeddings](../../ai/vector-store/) first. This document builds on those basics with **advanced patterns that raise production quality** (chunking, re-ranking, hybrid search, query expansion, evaluation).
:::

## Limitations of Basic RAG

Simply "document → embedding → retrieve → pass to LLM" is insufficient for production quality.

- **Chunking** — The Azure chunking guide says to split large documents and to test the trade-offs of each approach. The AWS writing guide says breaking large documents into smaller units makes retrieval and indexing easier.
- **Re-ranking** — A pattern that reorders retrieved results by relevance.
- **Ambiguous queries** — Pronouns and abbreviations are easier to retrieve after the query is expanded.

Sources:
- [Azure — Develop a RAG Solution: Chunking Phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
- [AWS — Writing best practices to optimize RAG applications](https://docs.aws.amazon.com/prescriptive-guidance/latest/writing-best-practices-rag/introduction.html)

## Chunking Strategies

How much and how documents are split determines retrieval quality.

### Chunking Methods

| Method | Description | Best For |
| --- | --- | --- |
| **Fixed-size** | Split at fixed token count (e.g., 512) | General text, blogs |
| **Sentence-based** | Split by sentence boundaries | Natural language documents |
| **Recursive** | Hierarchical: paragraph → sentence → word | Structured documents |
| **Semantic** | Group semantically similar sentences | Long explanatory text |
| **Document-structure** | Split by headings/sections | Manuals, wikis, technical docs |

The Azure chunking guide points to sentence-based or fixed-size splitting with overlap for documents with little structure, and says to test approaches before choosing one (see the [Chunking Phase guide](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)).

### Chunk Size Guide

- **Too small** — Insufficient context; retrieved fragments lose meaning.
- **Too large** — Multiple topics in one chunk degrades precision; increases token consumption.

Starting point recommended by the [Azure AI Search chunking page](https://learn.microsoft.com/azure/search/vector-search-how-to-chunk-documents):
- Chunk size: **512 tokens**
- Overlap: **25%** (128 tokens)

:::note
Chunk size is never "set and forget." Measure retrieval quality with representative queries and adjust iteratively.
:::

### Vendor Chunking Options

| Vendor | Supported Methods | Reference |
| --- | --- | --- |
| AWS Bedrock Knowledge Bases | Default, fixed-size, hierarchical, semantic | [KB Chunking Options](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html) |
| Azure AI Search (Foundry IQ) | Auto-chunking with integrated vectorization, customizable | [Azure AI Search Chunking](https://learn.microsoft.com/azure/search/vector-search-how-to-chunk-documents) |
| RAG Engine (Gemini platform) | Default chunk size 1,024 tokens, overlap 256 tokens | [RAG transformations](https://docs.cloud.google.com/gemini/platform/build/rag-engine/fine-tune-rag-transformations) |

### Managed RAG Pipelines

Instead of building chunking, embedding, retrieval, and re-ranking yourself, **managed services** handle the entire pipeline.

| Vendor | Service | Strengths |
| --- | --- | --- |
| AWS | [Bedrock Managed Knowledge Base](https://aws.amazon.com/bedrock/knowledge-bases/) | **GA June 2026**. 6 native data connectors (S3, SharePoint, Confluence, Web Crawler, Google Drive, OneDrive), Smart Parsing (automatic multi-format parsing), Agentic Retriever (decomposes and searches complex multi-step queries), managed vector store. Amazon Bedrock AgentCore integration and MCP compatibility |
| Azure | [Azure AI Search (Foundry IQ)](https://learn.microsoft.com/azure/search/) | Integrated vectorization, semantic ranker, skillset pipeline. Agents can connect to knowledge bases in the Microsoft Foundry portal |
| Google Cloud | [RAG Engine (Gemini platform)](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview) | Ingestion, transformation, embedding, indexing, and retrieval are managed together. **Cross Corpus Retrieval** is available only in `us-central1`. Serverless mode is Preview and available only in `us-central1`; RagManagedDb cannot be used as the vector database in that mode |

:::note
Managed RAG is ideal for rapid prototyping. For fine-grained control over chunking logic or search algorithms, custom builds may be preferable.
:::

## Re-ranking

Embedding search looks at semantic similarity. **Re-ranking** reorders the top-N results with a separate model.

```mermaid
graph LR
    Q[Query] --> V[Vector Search<br/>Top 50]
    V --> R[Re-ranker<br/>Relevance Re-score]
    R --> T[Top 5]
    T --> L[LLM]
```

### Vendor Re-ranking Services

| Vendor | Service | Reference |
| --- | --- | --- |
| AWS | Bedrock reranker (Amazon Rerank 1.0, Cohere Rerank 3.5) | [Reranker Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html) |
| Azure | Azure AI Search Semantic Ranker | [Semantic Ranker](https://learn.microsoft.com/azure/search/semantic-search-overview) |
| Google Cloud | Agent Search Ranking API | [Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking) |
| OCI | Cohere Rerank 4 (OCI Generative AI). Cohere Rerank 3.5 is Deprecated. [Qwen3-Reranker-8B](https://docs.oracle.com/iaas/releasenotes/generative-ai/qwen3-reranker-8b.htm) can be imported and hosted on a dedicated AI cluster (Dec 2026) | [OCI Generative AI Models](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm) |

## Hybrid Search

Vector search is weak at exact string matching (product codes like `SKU-12345`, proper nouns). **Hybrid search** combines vector search with traditional keyword search (BM25).

| Vendor | Hybrid Approach | Reference |
| --- | --- | --- |
| AWS | OpenSearch Serverless hybrid search, or S3 Vectors hybrid search (RRF, `ENHANCED` index) | [OpenSearch](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-configure-neural-search.html) · [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html) |
| Azure | Azure AI Search hybrid query (full-text and vector search, RRF) | [Hybrid Search](https://learn.microsoft.com/azure/search/hybrid-search-overview) |
| Google Cloud | Agent Search (combines keyword and semantic search). [Prefix and partial matching in filters](https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes) (`STARTS_WITH`, `CONTAINS`) is GA (Dec 2026) | [Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs/about-generic-search) |
| OCI | Oracle AI Vector Search hybrid search (full-text and vector search) | [Hybrid search](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/understand-hybrid-search.html) |

## Enterprise Access Control (ACL-aware Retrieval)

A commonly overlooked point when running RAG in a customer environment is **document access permissions**. Source documents (SharePoint, file shares, databases) carry per-user and per-group access control lists (ACLs); ignoring them and putting everything into a single index can expose confidential content to users who lack permission.

The pattern this document covers has three steps.

- **Sync permissions at ingestion** — store the source ACLs (allowed/denied users and groups) or metadata (department, classification level, etc.) in the index alongside the document body and embeddings.
- **Filter by identity at query time** — the application passes the authenticated user identity (including groups and roles) with the search request, and the retrieval layer returns only the documents that user is permitted to access.
- **The application owns authentication** — this filter only **assists** access control; it is not authentication or authorization itself. User authentication and identity verification must be handled by the upstream application, and the retrieval layer's ACL filter must not be treated as the sole security boundary.

| Vendor | Document-level access control | Reference |
| --- | --- | --- |
| AWS | Bedrock Managed Knowledge Base — ACL-aware retrieval (pre-retrieval filter + real-time verification), metadata filtering | [ACL-aware retrieval](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-acl.html) |
| Azure | Azure AI Search — SharePoint ACL, ADLS Gen2 ACL/RBAC, and Blob container RBAC indexing with query permission filtering (GA with data plane REST API `2026-10-01`); string-based security trimming is also supported; Purview sensitivity label enforcement is preview | [Document-level access control](https://learn.microsoft.com/azure/search/search-document-level-access-overview) |
| Google Cloud | Gemini Enterprise — matches data-source `acl_info` against the identity-provider user for query-time access checks | [Configure access controls](https://docs.cloud.google.com/gemini/enterprise/docs/identity) |
| OCI | Generative AI Agents — connects Oracle AI Database 26ai as a BYO vector store. Some connections require a private endpoint or mTLS; this guide does not document document ACL filtering | [OCI Generative AI Agents DB guide](https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/oracle-db-guidelines.htm) |

:::caution
A retrieval-layer ACL filter does not replace authentication. AWS explicitly warns that "ACL awareness is not authorization." Do not rely on the search filter alone to guarantee authorization.
:::

For the delivery perspective of landing this pattern as production code in network-isolated/air-gapped or customer-specific permission environments, see [Field Deployment](../../about-cloud/field-deployment/).

## Query Expansion and Transformation

When user queries are short or ambiguous, use an LLM to rewrite or expand the query.

- **Query Rewriting** — Resolve pronouns/abbreviations explicitly (e.g., "that" → "policy X discussed in the last meeting").
- **Multi-Query** — Generate multiple query versions and search each.
- **HyDE (Hypothetical Document Embeddings)** — LLM generates a hypothetical answer, then embeds that answer for retrieval.

These techniques are design patterns. The Azure enrichment page covers chunk cleaning, metadata, rephrasing, and questions a chunk can answer. It does not describe Query Rewriting, Multi-Query, or HyDE by those names.
- [Azure — Enrichment Phase of RAG](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-enrichment-phase)

## Evaluation

RAG systems require measuring **retrieval quality** and **response quality** separately.

### Retrieval Quality Metrics

| Metric | Meaning |
| --- | --- |
| **Recall@K** | Fraction of relevant docs in top-K results |
| **MRR** (Mean Reciprocal Rank) | Average reciprocal rank of correct document |
| **NDCG** | Ranking quality with position-weighted scoring |

### Response Quality Metrics

| Metric | Meaning |
| --- | --- |
| **Faithfulness** | Is the generated answer grounded in retrieved documents? |
| **Answer Relevance** | Does the answer actually address the question? |
| **Context Precision/Recall** | How accurate and sufficient is the retrieved context? |

### Evaluation Tools

| Tool | Description | Reference |
| --- | --- | --- |
| **RAGAS** | Open-source RAG evaluation framework | [RAGAS](https://github.com/vibrantlabsai/ragas) |
| **Azure AI Evaluation SDK** | Groundedness and Relevance evaluators. Preview, and the page applies to the Foundry classic portal | [Evaluation SDK](https://learn.microsoft.com/azure/foundry-classic/how-to/develop/evaluate-sdk) |
| **Amazon Bedrock Evaluations** | RAG retrieve and generate evaluation | [Bedrock RAG evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html) |
| **Gen AI evaluation service** | Generative AI evaluation on Gemini platform | [Gen AI evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation) |

## Common Mistakes

- **Setting chunk size once and never adjusting** — Without measuring retrieval quality on representative queries, chunks may be too fragmented or mixed-topic.
- **Passing vector search results directly to LLM without re-ranking** — Irrelevant docs in top results cause hallucinations.
- **Not considering hybrid search** — Product codes and proper nouns requiring exact string matching won't be found by vector search alone.

## Checklist

- [ ] Chunk size and overlap tuned by measuring retrieval quality with representative queries
- [ ] Re-ranking (Semantic Ranker, Cohere Rerank, etc.) applied to improve result accuracy
- [ ] RAG evaluation metrics (Faithfulness, Answer Relevance) measured regularly

## References

### AWS
- [RAG Options and Architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html)
- [Writing Best Practices to Optimize RAG Applications](https://docs.aws.amazon.com/prescriptive-guidance/latest/writing-best-practices-rag/introduction.html)
- [Bedrock Knowledge Bases Chunking](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html)
- [Bedrock reranker](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html)

### Azure
- [Design and Develop a RAG Solution](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)
- [RAG Chunking Phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
- [Azure AI Search Hybrid Search](https://learn.microsoft.com/azure/search/hybrid-search-overview)
- [Azure AI Search Semantic Ranker](https://learn.microsoft.com/azure/search/semantic-search-overview)

### Google Cloud
- [RAG Engine (Gemini platform)](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview)
- [Agent Search Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking)
- [Gen AI evaluation service](https://docs.cloud.google.com/gemini/platform/models/evaluation)

### OCI
- [Autonomous AI Database vectors](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/use-vectors-autonomous-database.html)
- [OCI Generative AI Models](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm)
