---
title: "벡터 스토어와 임베딩"
description: "벡터 스토어의 개념, 벤더별 비교, 임베딩 모델 선택을 정리합니다."
---

> 문서 기준: 2026년 10월

## 개요

:::note
**벡터/임베딩이 처음이라면** [AI 시작하기](../../ai/getting-started/)의 RAG 섹션을 먼저 읽어보세요. 이 문서(벡터 스토어 기초)를 읽은 뒤, 청킹·리랭킹·하이브리드 검색 등 고급 구현은 [RAG 고급 패턴](../../ai/rag-patterns/)으로 이어집니다.
:::

### 이런 상황에서 유용합니다

- **사내 문서 기반 챗봇** — "작년 휴가 정책이 뭐였지?"에 회사 문서를 검색해서 답하게 하기
- **제품 FAQ 자동 응답** — 수백 페이지의 제품 매뉴얼을 기반으로 고객 문의 처리
- **시맨틱 검색** — "저렴한 숙소"로 검색했을 때 "가성비 호텔", "합리적 가격의 펜션"도 함께 찾기
- **추천 시스템** — 비슷한 상품/콘텐츠/사용자 자동 추천

## 벡터 스토어란

### 쉽게 이해하기

도서관 사서를 떠올려 보세요. 사서에게 "머신러닝 책 있어요?"라고 물으면, 책 제목에 "머신러닝"이 없어도 비슷한 주제의 책을 찾아줍니다. "인공지능", "딥러닝", "AI 기초" 같은 책들을 말이죠.

**벡터 스토어는 이런 사서의 역할을 하는 데이터베이스**입니다. 문서의 "의미"를 기억해 두었다가, 비슷한 의미의 문서를 빠르게 찾아줍니다.

### 일반 검색 vs 벡터 검색

| 방식 | 검색 기준 | 예시 |
| --- | --- | --- |
| **키워드 검색** | 분석된 검색어와 문서의 토큰 일치 | "저렴한 숙소" → "저렴한" 등 검색어와 일치하는 문서 |
| **벡터 검색** (벡터 스토어) | 의미가 비슷 | "저렴한 숙소" → "가성비 호텔", "알뜰 펜션"도 검색 |

## 동작 방식

```mermaid
graph LR
    A[원본 데이터<br/>문서, 이미지 등] -->|변환| B[숫자 배열<br/>= 벡터]
    B -->|저장| C[벡터 스토어]
    Q[사용자 질문] -->|변환| V[질문 벡터]
    V -->|비슷한 것 찾기| C
    C -->|답| R[관련 문서 반환]
```

3줄 요약:
1. 원본 데이터(텍스트, 이미지)를 **숫자 배열(벡터)** 로 변환합니다. 이 과정을 **임베딩** 이라고 합니다.
2. 벡터를 벡터 스토어에 저장합니다.
3. 질문도 같은 방식으로 벡터로 만들어, **가장 비슷한 벡터** 를 찾아 원본 데이터를 반환합니다.

:::note
임베딩 모델은 입력을 고정 길이의 숫자 배열로 표현합니다. 검색은 벡터 간 거리나 유사도 점수로 결과를 정렬합니다.
:::

## 어떤 선택지가 있나

벡터 검색을 도입하는 방법은 전용 검색 서비스, 기존 DB의 벡터 기능, 관리형 RAG 파이프라인으로 나눌 수 있습니다.

### 1. 전용 벡터 스토어

벡터 검색에 특화된 제품입니다. 대규모/고성능이 필요할 때 씁니다.

| 벤더 | 제품 | 특징 |
| --- | --- | --- |
| AWS | [OpenSearch Serverless 벡터 엔진](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vector-search.html) | 확장 가능한 벡터 검색, NextGen 컬렉션 GA |
| AWS | [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html) | S3 내구성 + 저비용 (2025.12 GA, 다수 리전 지원 — [공식 리전 목록](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html)) |
| Azure | [Azure AI Search](https://learn.microsoft.com/azure/search/vector-search-overview) | 벡터 + 키워드 + 시맨틱 랭킹 통합 |
| Google Cloud | [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview) · [Agent Retrieval](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview) | Vector Search는 ANN 인덱스를 제공하며, Agent Retrieval(GA, 이전 Vector Search 2.0)은 데이터와 벡터를 함께 저장·검색 |
| OCI | [Autonomous AI Vector Database](https://docs.oracle.com/en/cloud/paas/autonomous-vector-database/vecdb/autonomous-ai-vector-database.html) | 벡터 워크로드에 특화된 관리형 DB, SDK·REST·SQL 지원 |

S3 Vectors의 하이브리드 검색은 `ENHANCED` 인덱스에서만 지원됩니다. [S3 Vectors hybrid search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html)

### 2. 기존 DB의 벡터 확장

지원되는 버전과 인덱스 유형을 확인한 뒤 기존 DB에 벡터 검색을 추가할 수 있습니다.

| 벤더 | 제품 | 특징 |
| --- | --- | --- |
| AWS | [Aurora PostgreSQL (pgvector)](https://aws.amazon.com/about-aws/whats-new/2023/07/amazon-aurora-postgresql-pgvector-vector-storage-similarity-search/) | 관계형 + 벡터 한 DB에서 |
| AWS | [ElastiCache for Valkey](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/search-features-limits.html) | 노드 기반 Valkey 8.2 이상과 Serverless의 지원 버전에서 벡터 검색 |
| Azure | [Cosmos DB 벡터 검색](https://learn.microsoft.com/azure/cosmos-db/vector-search) | 글로벌 분산 + 벡터 |
| Google Cloud | [AlloyDB (벡터 검색)](https://docs.cloud.google.com/alloydb/docs/ai/vector-search-landing) | PostgreSQL 호환, pgvector 및 ScaNN 인덱스 지원 |
| Google Cloud | [Cloud SQL (pgvector)](https://docs.cloud.google.com/sql/docs/postgres/extensions#pgvector) | 간단한 시작 |

### 3. RAG 자동 파이프라인

관리형 RAG 파이프라인은 문서 수집과 인덱싱, 검색을 지원합니다. 서비스에 따라 임베딩 모델과 검색 설정을 선택합니다.

| 벤더 | 제품 | 특징 |
| --- | --- | --- |
| AWS | [Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html) | 문서 → 임베딩 → 저장 → RAG 자동 |
| Azure | [Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/agentic-retrieval-overview) | 지식 베이스 검색. Azure OpenAI On Your Data는 2026-10-14 지원 종료 |
| Google Cloud | [RAG Engine](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview) | 문서 → 임베딩 → 검색 통합 |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm) | OCI Responses API의 File Search와 관리형 벡터 스토어 |

## 언제 무엇을 선택할까

| 상황 | 권장 선택 |
| --- | --- |
| 처음 시작하고, 설정 없이 빠르게 | RAG 자동 파이프라인 (Bedrock Knowledge Bases 등) |
| 이미 PostgreSQL 쓰고 있음 | 기존 DB 벡터 확장 (pgvector) |
| 대규모 검색에서 목표 지연 시간이나 재현율을 충족하기 어려움 | 전용 벡터 스토어 또는 검색 서비스 (OpenSearch, Vector Search) |
| Oracle DB 쓰고 있음 | Oracle AI Vector Search 지원 여부 확인 |
| 초저지연 필요 (실시간 추천 등) | Valkey 기반 인메모리 |

:::note
**처음에는 단순하게 시작하세요.** 관리형 RAG나 기존 DB 확장으로 목표 지연 시간과 재현율을 먼저 측정한 뒤 전용 검색 서비스가 필요한지 결정하세요.
:::

## 심화: 알고리즘과 성능

벡터 스토어 성능을 깊이 이해하거나 튜닝이 필요할 때 알아두면 좋은 내용입니다.

### ANN 알고리즘

전수 비교는 벡터 수가 늘수록 더 많은 계산이 필요합니다. ANN (근사 최근접 이웃) 알고리즘은 검색 후보를 줄여 지연 시간을 낮추는 대신, 일부 최근접 결과를 놓칠 수 있습니다.

| 알고리즘 | 특징 | 주로 사용 |
| --- | --- | --- |
| **HNSW** | 계층적 그래프 기반 | pgvector, OpenSearch, Azure AI Search, Neptune Analytics |
| **IVF** | 벡터를 클러스터로 나누고 일부 클러스터만 검색 | pgvector (IVFFlat), FAISS |
| **IVFPQ** | IVF + 곱 양자화로 벡터 압축 | FAISS |
| **ScaNN** | Google 개발. 양자화를 이용한 근사 검색 | Vector Search, AlloyDB |

### 임베딩 차원과 저장 공간

임베딩 차원이 커지면 같은 데이터 타입에서 원시 벡터의 저장 공간이 늘어납니다. 실제 인덱스 크기와 검색 시간은 압축과 인덱스 설정에도 영향을 받습니다.

간단한 계산: 1,000,000개 × 1536차원 × 4바이트 = **약 6GB**

| 벤더 | 모델 | 차원 | 특징 |
| --- | --- | --- | --- |
| AWS | Titan Text Embeddings V2 | 256, 512, 1024 | Amazon Bedrock 텍스트 임베딩 |
| AWS | TwelveLabs Marengo 3.0 | 512 | 멀티모달(비디오·오디오·이미지), Bedrock Managed KB, 세그먼트 타임스탬프 반환 |
| Azure | text-embedding-3-large | 기본 3072, 축소 가능 | OpenAI 텍스트 임베딩 |
| Google | Gemini Embedding 2 | 기본 3072, 축소 가능 (MRL) | Gemini 플랫폼 멀티모달 임베딩 |
| Cohere | Embed 4 | 256, 512, 1024, 1536 | 멀티모달, 다국어, OCI/Bedrock |
| 오픈소스 | BGE-M3, multilingual-e5-large | 두 모델 모두 1024 | 셀프호스팅 가능 |

**선택 기준:** 실제 검색에 쓰는 언어와 데이터로 모델을 평가하고, 목표 품질을 충족하는 차원을 선택하세요. 호환되지 않는 모델로 전환할 때는 문서와 쿼리를 새 모델로 임베딩하고 문서 인덱스를 다시 구축합니다.

### 하이브리드 검색

하이브리드 검색은 벡터 유사도 검색과 BM25 같은 키워드 검색을 결합합니다. 의미가 비슷한 결과와 제품 코드(`SKU-12345`)처럼 정확한 용어를 포함한 결과를 함께 찾을 때 유용합니다.

:::note
하이브리드 검색의 벤더별 지원 방식, 구현 패턴, RRF 알고리즘 등 상세는 [RAG 고급 패턴](../../ai/rag-patterns/)을 참고하세요.
:::

## 자주 하는 실수

- **처음부터 전용 벡터 스토어를 도입** — pgvector나 관리형 RAG로 요구사항을 충족할 수 있는지 먼저 측정하세요.
- **모델 전환 중 인덱스와 쿼리의 임베딩 불일치** — 새 문서 인덱스를 검증한 뒤 쿼리 모델과 인덱스를 함께 전환하세요.
- **메타데이터 필터링을 설계하지 않음** — 권한 기반 문서 필터링이나 카테고리 필터 없이 전체 벡터를 검색하여 불필요한 결과 반환

## 체크리스트

- [ ] 데이터 규모와 성능 요구에 맞는 벡터 스토어 유형(RAG 자동 파이프라인 / DB 확장 / 전용)을 선택했는가
- [ ] 임베딩 모델 변경 시 전체 벡터 재생성 파이프라인을 준비했는가
- [ ] 메타데이터(권한, 카테고리, 날짜)를 벡터와 함께 저장하여 필터링 검색이 가능한가

## 참고하기

### AWS

- [S3 Vectors 문서](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html)
- [Bedrock Knowledge Bases 문서](https://docs.aws.amazon.com/ko_kr/bedrock/latest/userguide/knowledge-base.html)
- [OpenSearch 벡터 검색](https://docs.aws.amazon.com/ko_kr/opensearch-service/latest/developerguide/knn.html)

### Azure

- [Azure AI Search 벡터 검색](https://learn.microsoft.com/ko-kr/azure/search/vector-search-overview)
- [Foundry IQ 지식 베이스 검색](https://learn.microsoft.com/azure/search/agentic-retrieval-overview)

### Google Cloud

- [Vector Search 문서](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview)
- [AlloyDB AI 문서](https://docs.cloud.google.com/alloydb/docs/ai)

### OCI

- [Oracle AI Vector Search 문서](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/index.html)
