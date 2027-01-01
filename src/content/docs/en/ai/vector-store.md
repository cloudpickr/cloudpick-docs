---
title: Vector Stores and Embeddings
description: Vector store concepts, vendor comparison, and embedding model selection.
---

> Last reviewed: October 2026

## Overview

:::note
**New to vectors/embeddings?** Read the RAG section in [Getting Started](../../ai/getting-started/) first. After this document (vector store basics), advanced implementation such as chunking, re-ranking, and hybrid search continues in [Advanced RAG Patterns](../../ai/rag-patterns/).
:::

### Use Cases

- **Internal document chatbot** — Answer employee questions by searching company docs
- **Product FAQ automation** — Handle customer inquiries based on product manuals
- **Semantic search** — Searching "affordable lodging" also finds "budget hotel," "value pension"
- **Recommendation systems** — Automatically recommend similar products/content/users

## What Is a Vector Store

### An easy way to understand it

Think of a librarian. Ask "Do you have any books on machine learning?" and even if a book's title doesn't contain "machine learning," the librarian will point you to books on related topics — "artificial intelligence," "deep learning," "AI fundamentals."

**A vector store is a database that plays this librarian's role.** It remembers the "meaning" of documents and quickly finds documents with similar meaning.

### Keyword Search vs Vector Search

| Method | Search Basis | Example |
| --- | --- | --- |
| **Keyword search** | Matches analyzed query terms against document tokens | "affordable lodging" → documents matching terms such as "affordable" |
| **Vector search** (vector store) | Semantic similarity | "affordable lodging" → also finds "budget hotel," "value inn" |

## How It Works

```mermaid
graph LR
    A[Source Data<br/>docs, images] -->|Convert| B[Number Array<br/>= Vector]
    B -->|Store| C[Vector Store]
    Q[User Query] -->|Convert| V[Query Vector]
    V -->|Find similar| C
    C -->|Return| R[Relevant Documents]
```

1. Convert source data (text, images) to **number arrays (vectors)**. This process is called **embedding**.
2. Store vectors in a vector store.
3. Convert the query the same way and find the **most similar vectors** to return the original data.

:::note
An embedding model represents input as a fixed-length array of numbers. Search ranks results by vector distance or a similarity score.
:::

## Options

Options include dedicated search services, vector features in an existing database, and managed RAG pipelines.

### 1. Dedicated Vector Stores

Purpose-built for vector search. Use for large-scale/high-performance needs.

| Vendor | Product | Characteristics |
| --- | --- | --- |
| AWS | [OpenSearch Serverless Vector Engine](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vector-search.html) | Scalable vector search. NextGen collections are GA. |
| AWS | [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html) | S3 durability + low cost (GA 2025.12; broad regional coverage — see [official region list](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html)) |
| Azure | [Azure AI Search](https://learn.microsoft.com/azure/search/vector-search-overview) | Vector + keyword + semantic ranking integrated |
| Google Cloud | [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview) · [Agent Retrieval](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview) | Vector Search provides ANN indexes. Agent Retrieval (GA, formerly Vector Search 2.0) stores and searches data and vectors together. |
| OCI | [Autonomous AI Vector Database](https://docs.oracle.com/en/cloud/paas/autonomous-vector-database/vecdb/autonomous-ai-vector-database.html) | Managed database for vector workloads, with SDK, REST, and SQL interfaces |

S3 Vectors hybrid search requires an `ENHANCED` index. [S3 Vectors hybrid search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html)

### 2. Vector Extensions for Existing DBs

You can add vector search to an existing database after checking supported versions and index types.

| Vendor | Product | Characteristics |
| --- | --- | --- |
| AWS | [Aurora PostgreSQL (pgvector)](https://aws.amazon.com/about-aws/whats-new/2023/07/amazon-aurora-postgresql-pgvector-vector-storage-similarity-search/) | Relational + vector in one DB |
| AWS | [ElastiCache for Valkey](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/search-features-limits.html) | Vector search on node-based Valkey 8.2 and later and on supported Serverless versions |
| Azure | [Cosmos DB Vector Search](https://learn.microsoft.com/azure/cosmos-db/vector-search) | Global distribution + vector |
| Google Cloud | [AlloyDB (Vector Search)](https://docs.cloud.google.com/alloydb/docs/ai/vector-search-landing) | PostgreSQL-compatible, supports pgvector and ScaNN indexes |
| Google Cloud | [Cloud SQL (pgvector)](https://docs.cloud.google.com/sql/docs/postgres/extensions#pgvector) | Simple start |

### 3. Managed RAG Pipelines

Managed RAG pipelines support document ingestion, indexing, and retrieval. Embedding model and retrieval configuration depend on the service.

| Vendor | Product | Characteristics |
| --- | --- | --- |
| AWS | [Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html) | Document → embedding → store → RAG automatic |
| Azure | [Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/agentic-retrieval-overview) | Knowledge base retrieval. Azure OpenAI On Your Data retired on 2026-10-14. |
| Google Cloud | [RAG Engine](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview) | Integrated document ingestion, embedding, and retrieval |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm) | File Search and managed vector stores through the OCI Responses API |

## When to Choose What

| Situation | Recommended |
| --- | --- |
| Just starting, want minimal setup | Managed RAG Pipeline (Bedrock Knowledge Bases, etc.) |
| Already using PostgreSQL | DB vector extension (pgvector) |
| Large-scale search falls short of latency or recall targets | Dedicated vector store or search service (OpenSearch, Vector Search) |
| Already using Oracle DB | Check support for Oracle AI Vector Search |
| Ultra-low latency needed (real-time recommendations) | Valkey-based in-memory |

:::note
**Start simple.** Measure latency and recall with managed RAG or an existing database extension before deciding whether to use a dedicated search service.
:::

## Deep Dive: Algorithms and Performance

### ANN Algorithms

An exhaustive scan needs more comparisons as the dataset grows. Approximate nearest neighbor (ANN) algorithms reduce latency by narrowing the search, at the risk of missing some nearest neighbors.

| Algorithm | Characteristics | Used By |
| --- | --- | --- |
| **HNSW** | Hierarchical graph | pgvector, OpenSearch, Azure AI Search, Neptune Analytics |
| **IVF** | Partitions vectors into clusters and searches a subset | pgvector (IVFFlat), FAISS |
| **IVFPQ** | IVF with product quantization for vector compression | FAISS |
| **ScaNN** | Approximate search using quantization, developed by Google | Vector Search, AlloyDB |

### Embedding Dimensions and Storage

More dimensions increase raw vector storage for a fixed data type. Compression and index settings also affect actual index size and query time.

Simple calculation: 1,000,000 × 1536 dimensions × 4 bytes = **~6GB**

| Vendor | Model | Dimensions | Characteristics |
| --- | --- | --- | --- |
| AWS | Titan Text Embeddings V2 | 256, 512, 1024 | Text embeddings on Amazon Bedrock |
| AWS | TwelveLabs Marengo 3.0 | 512 | Multimodal (video/audio/image), Bedrock Managed KB, returns segment timestamps |
| Azure | text-embedding-3-large | 3072 by default, configurable to fewer | OpenAI text embeddings |
| Google | Gemini Embedding 2 | 3072 by default, configurable to fewer (MRL) | Gemini platform multimodal embeddings |
| Cohere | Embed 4 | 256, 512, 1024, 1536 | Multimodal, multilingual, OCI/Bedrock |
| Open-source | BGE-M3, multilingual-e5-large | 1024 for both | Self-hostable |

**Selection criteria:** Evaluate models on your retrieval languages and data, then choose a dimension that meets your quality targets. When moving to an incompatible model, embed documents and queries with the new model and rebuild the document index.

### Hybrid Search

Hybrid search combines vector similarity with keyword search such as BM25. It can find semantically similar results alongside exact terms such as product codes (`SKU-12345`).

:::note
For details on vendor-specific support, implementation patterns, and the RRF algorithm for hybrid search, see [Advanced RAG Patterns](../../ai/rag-patterns/).
:::

## Common Mistakes

- **Deploying a dedicated vector store from day one** — First measure whether pgvector or managed RAG meets your requirements.
- **Mismatched index and query embeddings during a model migration** — Validate the new document index before switching the query model and index together.
- **Not designing metadata filtering** — Without permission-based or category filters, searches return irrelevant results across the entire vector space.

## Checklist

- [ ] Selected vector store type (managed RAG / DB extension / dedicated) matching data scale and performance needs
- [ ] Prepared full vector regeneration pipeline for embedding model changes
- [ ] Stored metadata (permissions, categories, dates) alongside vectors for filtered search

## References

### AWS
- [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html)
- [Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html)
- [OpenSearch Vector Search](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/knn.html)

### Azure
- [Azure AI Search Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview)
- [Foundry IQ knowledge base retrieval](https://learn.microsoft.com/azure/search/agentic-retrieval-overview)

### Google Cloud
- [Vector Search documentation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview)
- [AlloyDB AI](https://docs.cloud.google.com/alloydb/docs/ai)

### OCI
- [Oracle AI Vector Search documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/index.html)
