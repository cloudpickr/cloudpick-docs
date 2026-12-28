---
title: "RAG 고급 패턴"
description: "기본 RAG의 한계와 청킹, 리랭킹, 쿼리 확장 같은 고급 패턴을 벤더 공식 가이드 기반으로 설명합니다."
---

> 문서 기준: 2026년 12월 | 이 문서는 변동이 빠른 영역으로 분기별 리뷰 대상입니다.

:::note
RAG 기초(벡터 스토어·임베딩·기본 검색)는 [AI 시작하기](../../ai/getting-started/)의 RAG 섹션과 [벡터 스토어와 임베딩](../../ai/vector-store/)을 먼저 읽어보세요. 이 문서는 그 기초 위에서 **실무 품질을 높이는 고급 패턴**(청킹·리랭킹·하이브리드 검색·쿼리 확장·평가)을 다룹니다.
:::

## 기본 RAG의 한계

단순히 "문서 → 임베딩 → 검색 → LLM에 전달"만으로는 실무 품질을 맞추기 어렵습니다.

- **청킹(Chunking)** — Azure 청킹 가이드는 큰 문서를 작은 단위로 나누고, 방식마다 장단점을 시험하라고 합니다. AWS 작성 가이드는 큰 문서를 더 작은 단위로 나누면 검색과 인덱싱이 쉬워진다고 합니다.
- **Re-ranking** — 검색 결과의 관련도 순서를 다시 매기는 패턴입니다.
- **모호한 질문** — 대명사나 축약어가 있으면 질문을 풀어 검색하는 편이 낫습니다.

출처:
- [Azure — Develop a RAG Solution: Chunking Phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
- [AWS — Writing best practices to optimize RAG applications](https://docs.aws.amazon.com/prescriptive-guidance/latest/writing-best-practices-rag/introduction.html)

## 청킹 전략

문서를 얼마나, 어떻게 나눌지가 검색 품질을 결정합니다.

### 주요 청킹 방식

| 방식 | 설명 | 적합한 문서 유형 |
| --- | --- | --- |
| **Fixed-size** | 고정 크기(예: 512토큰)로 단순 분할 | 일반 텍스트, 블로그 |
| **Sentence-based** | 문장 단위로 분할 | 자연어 문서 |
| **Recursive** | 단락 → 문장 → 단어 순서로 계층 분할 | 구조화된 문서 |
| **Semantic** | 의미가 비슷한 문장을 묶어 분할 | 긴 설명문 |
| **Document-structure** | 헤딩, 섹션 기반 분할 | 매뉴얼, 위키, 기술 문서 |

Azure 청킹 가이드는 구조가 적은 문서에 문장 단위 분할이나 중첩이 있는 고정 크기 분할을 안내하고, 여러 방식을 시험해 고르라고 합니다 ([Chunking Phase 문서](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)).

### 청크 크기 가이드

- **너무 작으면** — 문맥이 부족해서 검색된 조각이 의미를 잃음
- **너무 크면** — 한 청크에 여러 주제가 섞여 검색 정확도 하락, LLM 토큰 소비 증가

Azure AI Search 청킹 문서가 권하는 시작점([청킹](https://learn.microsoft.com/azure/search/vector-search-how-to-chunk-documents)):
- 청크 크기: **512토큰**
- 중첩(Overlap): **25%**(128토큰)

:::note
청크 크기는 한 번 정해도 끝이 아닙니다. 대표 질문으로 검색 품질을 측정하고 조정하는 반복 작업이 필요합니다.
:::

### 벤더 제공 청킹 옵션

| 벤더 | 지원 방식 | 참고 |
| --- | --- | --- |
| AWS Bedrock Knowledge Bases | 기본, 고정 크기, 계층적(Hierarchical), 시맨틱(Semantic) 청킹 | [Knowledge Bases 청킹 옵션](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html) |
| Azure AI Search (Foundry IQ) | 통합 벡터화 시 자동 청킹, 사용자 정의 가능 | [Azure AI Search 청킹](https://learn.microsoft.com/azure/search/vector-search-how-to-chunk-documents) |
| RAG Engine (Gemini platform) | 기본 청크 1,024토큰, 중첩 256토큰 | [RAG Engine 변환](https://docs.cloud.google.com/gemini/platform/build/rag-engine/fine-tune-rag-transformations) |

### 관리형 RAG 파이프라인

청킹, 임베딩, 검색, 리랭킹을 직접 구축하는 대신 **관리형 서비스**로 파이프라인 전체를 위임할 수 있습니다.

| 벤더 | 서비스 | 특징 |
| --- | --- | --- |
| AWS | [Amazon Bedrock Managed Knowledge Base](https://aws.amazon.com/bedrock/knowledge-bases/) | **2026.06 GA**. 6개 네이티브 데이터 커넥터(S3, SharePoint, Confluence, Web Crawler, Google Drive, OneDrive), **Smart Parsing**(멀티포맷 자동 파싱), **Agentic Retriever**(복잡한 멀티스텝 쿼리를 분해·검색), 관리형 벡터 스토어. Amazon Bedrock AgentCore 통합과 MCP 호환 |
| Azure | [Azure AI Search (Foundry IQ)](https://learn.microsoft.com/azure/search/) | 통합 벡터화, 시맨틱 랭커, 스킬셋 파이프라인. 에이전트가 Microsoft Foundry 포털의 지식 베이스에 연결할 수 있음 |
| Google Cloud | [RAG Engine (Gemini platform)](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview) | 데이터 수집, 변환, 임베딩, 인덱싱, 검색을 통합 관리. **Cross Corpus Retrieval**은 `us-central1`에서만 제공. Serverless 모드는 프리뷰이며 `us-central1`에서만 제공되고, 이 모드에서는 RagManagedDb를 벡터 DB로 쓸 수 없음 |

:::note
관리형 RAG는 빠른 프로토타이핑에 적합하지만, 청킹 로직이나 검색 알고리즘을 세밀하게 조정해야 하는 경우에는 직접 구축이 더 유리할 수 있습니다.
:::

## Re-ranking

임베딩 검색은 의미 유사도를 봅니다. **Re-ranking** 은 검색 결과 상위 N개를 별도 모델로 다시 정렬합니다.

```mermaid
graph LR
    Q[질문] --> V[벡터 검색<br/>상위 50개]
    V --> R[Re-ranker<br/>관련도 재평가]
    R --> T[상위 5개]
    T --> L[LLM]
```

### 벤더별 Re-ranking 서비스

| 벤더 | 서비스 | 참고 |
| --- | --- | --- |
| AWS | Bedrock 리랭커(Amazon Rerank 1.0, Cohere Rerank 3.5) | [Reranker 가이드](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html) |
| Azure | Azure AI Search Semantic Ranker | [Semantic Ranker](https://learn.microsoft.com/azure/search/semantic-search-overview) |
| Google Cloud | Agent Search Ranking API | [Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking) |
| OCI | Cohere Rerank 4(OCI Generative AI). Cohere Rerank 3.5는 Deprecated. [Qwen3-Reranker-8B](https://docs.oracle.com/iaas/releasenotes/generative-ai/qwen3-reranker-8b.htm)는 임포트해 전용 AI 클러스터에서 호스팅(2026.12) | [OCI Generative AI 모델](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm) |

## 하이브리드 검색

벡터 검색만으로는 제품 코드(`SKU-12345`), 고유명사, 정확한 문자열 매칭에 약합니다. **하이브리드 검색** 은 벡터 검색과 전통적인 키워드 검색(BM25)을 조합합니다.

| 벤더 | 하이브리드 지원 방식 | 참고 |
| --- | --- | --- |
| AWS | OpenSearch Serverless 하이브리드 검색, 또는 S3 Vectors 하이브리드 검색(RRF, `ENHANCED` 인덱스) | [OpenSearch](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-configure-neural-search.html) · [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html) |
| Azure | Azure AI Search 하이브리드 쿼리(전문 검색과 벡터 검색, RRF) | [Hybrid Search](https://learn.microsoft.com/azure/search/hybrid-search-overview) |
| Google Cloud | Agent Search(키워드 검색과 시맨틱 검색 결합). [필터의 접두사·부분 일치](https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes)(`STARTS_WITH`·`CONTAINS`)는 GA(2026.12) | [Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs/about-generic-search) |
| OCI | Oracle AI Vector Search 하이브리드 검색(전문 검색과 벡터 검색) | [하이브리드 검색](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/understand-hybrid-search.html) |

## 엔터프라이즈 접근 제어(ACL-aware 검색)

고객 환경에서 RAG를 운영할 때 흔히 놓치는 지점은 **문서 접근 권한**입니다. 원본 문서(SharePoint, 파일 공유, DB)에는 사용자·그룹별 접근 권한(ACL)이 있는데, 이를 무시하고 전체를 하나의 인덱스에 넣으면 권한이 없는 사용자에게 기밀 문서 내용이 노출될 수 있습니다.

이 문서가 다루는 패턴은 세 단계입니다.

- **인제스트 시 권한 동기화** — 문서 본문·임베딩과 함께 원본의 ACL(허용/거부 사용자·그룹)이나 메타데이터(부서, 분류 등급 등)를 인덱스에 저장합니다.
- **쿼리 시 신원 기반 필터** — 애플리케이션이 인증한 사용자 신원(그룹·역할 포함)을 검색 요청에 전달하고, 검색 계층이 그 사용자가 접근 가능한 문서만 반환합니다.
- **애플리케이션이 인증을 책임** — 이 필터는 접근 제어를 **보조**할 뿐 인증/인가 그 자체가 아닙니다. 사용자 인증과 신원 검증은 상위 애플리케이션이 담당해야 하며, 검색 계층의 ACL 필터를 유일한 보안 경계로 삼아서는 안 됩니다.

| 벤더 | 문서 수준 접근 제어 방식 | 참고 |
| --- | --- | --- |
| AWS | Bedrock Managed Knowledge Base — ACL-aware retrieval(사전 필터 + 실시간 검증), 메타데이터 필터링 | [ACL-aware retrieval](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-acl.html) |
| Azure | Azure AI Search — SharePoint ACL, ADLS Gen2 ACL·RBAC, Blob 컨테이너 RBAC 인덱싱과 쿼리 권한 필터(GA, 데이터 평면 REST API `2026-10-01`); 문자열 기반 security trimming도 지원; Purview 민감도 레이블 적용은 프리뷰 | [Document-level access control](https://learn.microsoft.com/azure/search/search-document-level-access-overview) |
| Google Cloud | Gemini Enterprise — 데이터 소스 `acl_info`를 신원 공급자 사용자와 매칭하여 쿼리 시 접근 검사 | [Configure access controls](https://docs.cloud.google.com/gemini/enterprise/docs/identity) |
| OCI | Generative AI Agents — Oracle AI Database 26ai를 BYO 벡터 저장소로 연결. 일부 연결은 비공개 엔드포인트 또는 mTLS를 요구하며, 문서 ACL 필터는 이 가이드에 없음 | [OCI Generative AI Agents DB 가이드](https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/oracle-db-guidelines.htm) |

:::caution
검색 계층의 ACL 필터는 인증(authentication)을 대신하지 않습니다. AWS는 "ACL awareness is not authorization"이라고 명시적으로 경고합니다. 검색 필터만으로 인가를 보장하지 마세요.
:::

폐쇄망이나 고객별 권한 체계가 얽힌 환경에서 이 패턴을 실제 프로덕션 코드로 안착시키는 딜리버리 관점은 [현장 배포 (Field Deployment)](../../about-cloud/field-deployment/)를 참고하세요.

## 쿼리 확장과 변환

사용자 질문이 짧거나 모호할 때 LLM으로 질문을 재작성하거나 확장합니다.

- **Query Rewriting** — 대명사/축약어를 명시적으로 풀어냄 (예: "그거" → "지난 회의에서 논의한 정책 X")
- **Multi-Query** — 하나의 질문을 여러 버전으로 생성해 각각 검색
- **HyDE (Hypothetical Document Embeddings)** — LLM이 가상의 답을 생성한 뒤, 그 답을 임베딩하여 검색

위 기법은 설계 패턴입니다. Azure enrichment 문서는 청크 정제, 메타데이터, 바꿔 쓰기, 청크가 답할 수 있는 질문을 다루며, Query Rewriting·Multi-Query·HyDE를 그 이름으로 설명하지는 않습니다.
- [Azure — Enrichment Phase of RAG](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-enrichment-phase)

## 평가

RAG 시스템은 단순히 "답이 나온다"가 아니라, **검색 품질**과 **응답 품질**을 분리해서 측정해야 합니다.

### 검색 품질 지표

| 지표 | 의미 |
| --- | --- |
| **Recall@K** | 상위 K개 결과 중 정답 문서를 포함한 비율 |
| **MRR** (Mean Reciprocal Rank) | 정답 문서의 평균 순위의 역수 |
| **NDCG** (Normalized Discounted Cumulative Gain) | 상위 결과일수록 가중치를 주는 랭킹 품질 |

### 응답 품질 지표

| 지표 | 의미 |
| --- | --- |
| **Faithfulness** | 생성된 답이 검색된 문서에 근거하는가 |
| **Answer Relevance** | 답이 질문에 실제로 답하고 있는가 |
| **Context Precision / Recall** | 검색된 문맥이 얼마나 정확하고 충분한가 |

### 평가 도구

| 도구 | 설명 | 참고 |
| --- | --- | --- |
| **RAGAS** | 오픈소스 RAG 평가 프레임워크 | [RAGAS](https://github.com/vibrantlabsai/ragas) |
| **Azure AI Evaluation SDK** | Groundedness, Relevance 평가기. 프리뷰이며 Foundry classic 포털 문서 | [Evaluation SDK](https://learn.microsoft.com/azure/foundry-classic/how-to/develop/evaluate-sdk) |
| **Amazon Bedrock Evaluations** | RAG 검색·생성 평가 | [Bedrock RAG evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html) |
| **Gen AI evaluation service** | Gemini platform의 생성형 AI 평가 | [Gen AI evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation) |

## 자주 하는 실수

- **청크 크기를 한 번 정하고 조정하지 않음** — 대표 질문으로 검색 품질을 측정하지 않아 문맥이 잘리거나 여러 주제가 섞인 청크가 반환됨
- **Re-ranking 없이 벡터 검색 결과를 그대로 LLM에 전달** — 상위 결과 중 관련 없는 문서가 섞여 환각(Hallucination) 발생
- **하이브리드 검색을 고려하지 않음** — 제품 코드, 고유명사 등 정확한 문자열 매칭이 필요한 경우 벡터 검색만으로는 찾지 못함

## 체크리스트

- [ ] 청크 크기와 중첩(Overlap)을 대표 질문으로 검색 품질을 측정하며 조정했는가
- [ ] Re-ranking(Semantic Ranker, Cohere Rerank 등)을 적용하여 검색 결과 정확도를 높였는가
- [ ] Faithfulness, Answer Relevance 등 RAG 평가 지표를 정기적으로 측정하는가

## 참고하기

### AWS

- [AWS Prescriptive Guidance: RAG options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html)
- [Writing best practices to optimize RAG applications](https://docs.aws.amazon.com/prescriptive-guidance/latest/writing-best-practices-rag/introduction.html)
- [Bedrock Knowledge Bases 청킹 옵션](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html)
- [Bedrock 리랭커](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html)

### Azure

- [Azure Architecture Center: Design and Develop a RAG Solution](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)
- [RAG Chunking Phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
- [Azure AI Search Hybrid Search](https://learn.microsoft.com/azure/search/hybrid-search-overview)
- [Azure AI Search Semantic Ranker](https://learn.microsoft.com/azure/search/semantic-search-overview)

### Google Cloud

- [RAG Engine (Gemini platform)](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview)
- [Agent Search Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking)
- [Gen AI evaluation service](https://docs.cloud.google.com/gemini/platform/models/evaluation)

### OCI

- [Autonomous AI Database 벡터](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/use-vectors-autonomous-database.html)
- [OCI Generative AI 모델](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm)
