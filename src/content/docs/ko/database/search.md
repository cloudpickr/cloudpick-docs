---
title: "검색과 로그 분석"
description: "전문 검색, 벡터 검색, 로그 분석 서비스를 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

:::note[선행 지식 및 연결 문서]
트랜잭션 데이터 저장은 [관리형 RDB](../../database/managed-rdb/), [NoSQL](../../database/nosql/)을 먼저 참고하세요. 이 문서는 전문 검색·벡터 검색·로그 분석 등 검색 엔진 워크로드에 초점을 둡니다. 생성형 AI 임베딩 파이프라인 관점의 벡터 스토어는 [벡터 스토어](../../ai/vector-store/)와 연결됩니다.
:::

### 현업에서 검색이 필요한 곳

| 사용 사례 | 설명 | 왜 DB의 LIKE/WHERE로 안 되는가 |
| --- | --- | --- |
| 제품/콘텐츠 검색 | 쇼핑몰 상품 검색, 사내 문서 검색 | 형태소 분석, 유사어, 랭킹 필요 |
| 로그/액세스 로그 분석 | 수억 건 로그에서 에러 패턴 찾기 | RDB는 대량 텍스트 스캔에 부적합 |
| 보안 이벤트 탐지 (SIEM) | 이상 패턴 실시간 탐지 | 시계열 + 전문 검색 + 집계 조합 |
| AI 질의응답 (RAG) | 사용자 질문과 의미적으로 유사한 문서 찾기 | 키워드 매칭으로는 의미 파악 불가 |
| 자동완성/추천 | 타이핑 중 실시간 제안 | ms 단위 응답 + prefix 매칭 + 인기도 반영 |

### 검색 방식 비교 — 키워드 vs 시맨틱 vs 하이브리드

| 방식 | 동작 원리 | 장점 | 단점 |
| --- | --- | --- | --- |
| **키워드 (BM25)** | 역인덱스 + TF-IDF/BM25 스코어링 | 정확한 용어 매칭, 빠름, 예측 가능 | "자동차"로 검색하면 "차량" 못 찾음 |
| **시맨틱 (벡터)** | 텍스트를 임베딩 벡터로 변환 → 코사인 유사도 | 의미 기반, 유사어/다국어 대응 | 정확한 고유명사/코드 검색에 약함 |
| **하이브리드** | 키워드 + 벡터 결과를 결합 (RRF 등) | 양쪽 장점 조합 | 복잡도 증가, 튜닝 필요 |

벡터 검색 상세는 [벡터 스토어](../../ai/vector-store/)를 참고하세요.

### 기술 계보

```
Apache Lucene (검색 엔진 라이브러리)
  ├─ Apache Solr (2004~, 독립 검색 서버)
  └─ Elasticsearch (2010~, 분산 검색 + 분석)
       └─ OpenSearch (2021~, AWS 포크, Apache 2.0 라이선스)
```

- **Solr**: 여전히 사용되지만 클라우드 관리형 서비스가 거의 없음. 온프레미스 레거시에 남아있는 경우 많음
- **Elasticsearch**: Elastic사가 라이선스를 변경(ELv2/SSPL, 이후 AGPLv3 추가). Elastic Cloud로 관리형 제공
- **OpenSearch**: AWS가 2021년 포크했으며 Linux Foundation 산하 프로젝트로 운영. Valkey와 비슷한 맥락 (라이선스 이슈 → 오픈소스 포크)

### 로그 분석이 왜 "검색"인가

로그 분석의 핵심은 **대량 비정형 텍스트에서 패턴을 찾는 것**입니다. 전문 검색 엔진(역인덱스)이 이 작업에 적합하기 때문에 ELK/EFK 스택(Elasticsearch + Logstash/Fluentd + Kibana)이 로그 분석의 사실상 표준이 되었습니다.

### 검색 유형 요약

"검색"은 용도에 따라 전혀 다른 서비스를 사용합니다.

| 유형 | 목적 | 대표 기술 |
| --- | --- | --- |
| **전문 검색** (Full-text) | 텍스트 키워드 매칭, 형태소 분석 | Elasticsearch/OpenSearch, Solr |
| **벡터 검색** (Semantic) | 의미 기반 유사도 검색 (AI/RAG) | 벡터 DB, pgvector |
| **로그 분석** | 대량 로그 수집·검색·시각화 | OpenSearch, Loki, BigQuery |

이 문서는 전문 검색과 로그 분석에 집중합니다.

## 벤더별 서비스 비교

| 벤더 | 전문 검색 | AI 검색 (하이브리드) | 로그 분석 |
| --- | --- | --- | --- |
| AWS | [OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/) (관리형·Serverless). 관리형 도메인은 S3의 JSON·NDJSON·JSON 배열을 [Intelligent ingestion](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/intelligent-ingestion.html)으로 직접 색인 | OpenSearch + k-NN | [CloudWatch Logs Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/) |
| Azure | [Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/) | Foundry IQ / AI Search (벡터 + 키워드 + 시맨틱) | [Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/data-platform-logs) |
| Google Cloud | — (전용 엔진 없음; Firestore Enterprise 텍스트 검색 지원) | [Agent Search (구 Vertex AI Search)](https://cloud.google.com/generative-ai-app-builder/docs) | [Cloud Logging](https://cloud.google.com/logging/docs) + [BigQuery](https://cloud.google.com/bigquery/docs) |
| OCI | [OCI Search with OpenSearch](https://docs.oracle.com/en-us/iaas/Content/search-opensearch/home.htm) | OpenSearch + k-NN | [OCI Log Analytics (구 Logging Analytics)](https://docs.oracle.com/en-us/iaas/log-analytics/home.htm) |

## 언제 무엇을 선택할 것인가

| 요구사항 | 권장 |
| --- | --- |
| 제품 카탈로그 검색 (키워드 + 필터) | OpenSearch, Azure AI Search |
| AI 기반 질의응답 (RAG) | [벡터 스토어](../../ai/vector-store/) + 하이브리드 검색 |
| 대량 로그 검색 + 대시보드 | OpenSearch (Dashboards), Log Analytics, Cloud Logging |
| 비용 최소화 로그 장기 보관 + 쿼리 | S3 + Athena, BigQuery, OCI Object Storage + Log Analytics |
| 다국어 및 CJK 형태소 분석 필요 | OpenSearch (nori, kuromoji 플러그인), Azure AI Search (언어별 분석기) |

## 흔한 실수

- **RDB의 LIKE 검색으로 전문 검색을 대체하려는 것** — 데이터가 증가하면 풀 테이블 스캔으로 성능이 급격히 저하됩니다. 전문 검색이 필요하면 검색 엔진을 도입하세요.
- **샤드를 과도하게 설정하는 것** — OpenSearch/Elasticsearch에서 샤드가 너무 많으면 클러스터 오버헤드가 증가합니다. 샤드당 10–50GB 기준으로 설계하세요.
- **로그 보존 기간을 무제한으로 두는 것** — 검색 엔진에 모든 로그를 영구 보관하면 스토리지 비용이 폭증합니다. 핫/웜/콜드 계층을 활용하고 오래된 로그는 객체 스토리지로 이전하세요.

## 점검 목록

- [ ] 검색 요구사항(키워드/시맨틱/하이브리드)을 정의하고 적합한 서비스를 선택했는가
- [ ] 인덱스 라이프사이클 정책(ILM)과 로그 보존 기간을 설정했는가
- [ ] 다국어(CJK 등) 검색이 필요한 경우 적합한 형태소 분석기(nori, kuromoji 등)를 구성했는가

## 참고하기

### AWS

- [Amazon OpenSearch Service 문서](https://docs.aws.amazon.com/opensearch-service/)
- [CloudWatch Logs Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/)

### Azure

- [Foundry IQ (Azure AI Search) 문서](https://learn.microsoft.com/azure/search/)
- [Log Analytics 문서](https://learn.microsoft.com/azure/azure-monitor/logs/data-platform-logs)

### Google Cloud

- [Agent Search (구 Vertex AI Search) 문서](https://cloud.google.com/generative-ai-app-builder/docs)
- [Cloud Logging 문서](https://cloud.google.com/logging/docs)

### OCI

- [OCI Search with OpenSearch](https://docs.oracle.com/en-us/iaas/Content/search-opensearch/home.htm)
- [OCI Log Analytics (구 Logging Analytics)](https://docs.oracle.com/en-us/iaas/log-analytics/home.htm)
