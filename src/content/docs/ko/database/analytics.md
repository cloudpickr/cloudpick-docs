---
title: "데이터 분석 플랫폼"
description: "데이터 웨어하우스, 데이터 레이크하우스, 분석 플랫폼을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

:::note[선행 지식 및 연결 문서]
트랜잭션 데이터베이스 선택은 [관리형 RDB](../../database/managed-rdb/), [NoSQL](../../database/nosql/)을 먼저 참고하세요. 데이터 수집·변환은 [데이터 파이프라인](../../database/data-pipeline/)과 연결됩니다. 이 문서는 대규모 집계·BI·데이터 웨어하우스 등 분석(OLAP) 워크로드에 초점을 둡니다.
:::

### OLTP vs OLAP — 왜 분리하는가

운영 데이터베이스([관리형 RDB](../../database/managed-rdb/), [NoSQL](../../database/nosql/))는 트랜잭션 처리(OLTP)에 최적화되어 있습니다. 대량 데이터를 집계·분석하려면 별도의 분석 플랫폼(OLAP)이 필요합니다.

**비유:** 운영 DB는 매장 계산대(빠른 개별 거래 처리)이고, 웨어하우스는 본사 경영분석팀(전 매장 데이터를 모아서 추이 분석)입니다. 계산대에서 경영분석을 하면 줄이 길어집니다.

운영 DB에서 대량 집계 쿼리를 돌리면:
- 트랜잭션 처리 성능 저하 (주문이 느려짐)
- 정규화된 스키마에서 분석 쿼리는 JOIN이 수십 개 → 느리고 복잡
- 그래서 운영 DB → ETL → 분석 전용 DB(웨어하우스)로 분리

| 구분 | OLTP (운영 DB) | OLAP (분석 플랫폼) |
| --- | --- | --- |
| **목적** | 개별 트랜잭션 처리 (주문, 결제) | 대량 데이터 집계·분석 (매출 추이, 사용자 행동) |
| **쿼리 패턴** | 소량 행 읽기/쓰기 (ms 단위) | 대량 행 스캔·집계 (초–분 단위) |
| **데이터 크기** | GB–TB | TB–PB |
| **스키마** | 정규화 (3NF) | 비정규화 (Star/Snowflake) 또는 스키마리스 |

## 벤더별 분석 플랫폼 비교

| 벤더 | 데이터 웨어하우스 | 특징 | 과금 모델 |
| --- | --- | --- | --- |
| AWS | [Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html) | 클러스터 기반 + Serverless 옵션. S3 데이터 직접 쿼리(Spectrum) | 노드 시간 또는 RPU(Serverless) |
| Azure | [Azure Synapse Analytics](https://learn.microsoft.com/azure/synapse-analytics/) · [Microsoft Fabric](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview) | Synapse는 SQL·Spark. Fabric은 OneLake 기반 Data Warehouse. Synapse Data Explorer는 2025-10-07 종료 | Synapse: DWU(전용) 또는 쿼리 데이터 처리량(서버리스). Fabric: 용량 |
| Google Cloud | [BigQuery](https://cloud.google.com/bigquery/docs) | 완전 서버리스. 인프라 관리 불필요. ML 내장(BQML) | 쿼리 스캔량 또는 슬롯(용량 예약) |
| OCI | [Autonomous AI Lakehouse](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/about-autonomous-database-workloads.html) | Autonomous Data Warehouse의 후속 워크로드. Iceberg 등 오픈 포맷. 자동 튜닝 | ECPU |

### 핵심 차이점

**BigQuery (Google Cloud)** — 완전 서버리스로 클러스터 관리가 불필요합니다. 쿼리 스캔 데이터량 기반 과금이며, BigQuery ML로 SQL 기반 ML 학습을 지원합니다. Gemini 모델을 생성형 AI 함수에서 직접 사용할 수 있고(지원 모델은 [공식 문서](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview) 확인), Conversational Analytics(GA)로 자연어 기반 데이터 분석이 가능합니다. MCP(Model Context Protocol) 통합으로 에이전트 기반 분석 워크플로우를 구축할 수 있습니다. 교차 클라우드 연결(GA)을 통해 모든 BigQuery 리전에서 AWS, Azure, Salesforce Data 360 데이터를 쿼리할 수 있습니다. [출시 노트](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

BigQuery Storage API `v1beta1`은 2027년 8월 31일 종료됩니다. 사용 중인 클라이언트는 `v1`으로 전환하세요. 2026년 11월 20일부터는 2026년 3월 1일에서 8월 31일 사이에 사용 기록이 있는 프로젝트만 이 버전에 접근할 수 있습니다. [공식 문서](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

**Redshift (AWS)** — 클러스터 기반과 Serverless 옵션을 모두 제공합니다. S3의 데이터를 Redshift Spectrum으로 직접 쿼리할 수 있어 데이터 레이크와 통합이 용이합니다. Serverless에서 AI 기반 자동 스케일링이 신규 워크그룹의 기본값으로 적용됩니다(2026.04). 3년 예약(Serverless Reservations)으로 비용을 추가 절감할 수 있습니다.

Redshift Serverless에서 같은 네임스페이스로 스냅샷을 복원하면 zero-ETL·S3 이벤트 통합이 자동 보존됩니다(2026.07). 프로비저닝 클러스터와 다른 네임스페이스로의 복원은 해당하지 않습니다. [Serverless express configuration](https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/)은 Redshift Serverless를 지원하는 상용 리전에서 제공됩니다(2026.12). 엔드포인트 유휴 시간에는 요금이 부과되지 않습니다. Redshift는 Apache Iceberg 테이블의 [다중 문장 트랜잭션, 자동 쓰기 충돌 해결, 타임 트래블](https://aws.amazon.com/about-aws/whats-new/2026/11/redshift-time-travel-multi-statement/)을 지원합니다(2026.11).

**Synapse와 Fabric (Azure)** — Azure Synapse Analytics는 SQL 분석과 Apache Spark를 제공합니다. 서버리스 SQL 엔드포인트로 데이터 레이크를 쿼리할 수 있으며 Power BI와 통합됩니다. Synapse Data Explorer(Preview)는 2025년 10월 7일 종료되었고, Microsoft는 Fabric Eventhouse로의 이전을 안내합니다. Fabric Data Warehouse는 컴퓨팅과 스토리지를 분리하고 Delta 테이블로 저장합니다.

Microsoft Fabric의 서버리스 PostgreSQL인 [Fabric HorizonDB](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498)는 공개 프리뷰입니다. [Fabric Apps](https://learn.microsoft.com/en-us/fabric/apps/overview)는 Rayfin SDK로 Fabric에서 데이터 앱을 만듭니다. 출시 상태는 공식 출처가 갈립니다. 2026년 11월 Azure 블로그는 정식 제공이라고 하고, [Fabric What's New](https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new)는 Rayfin SDK 백엔드를 프리뷰로 표시합니다. [Microsoft Copilot을 통한 앱 제작 통합](https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/)은 Frontier 공개 프리뷰입니다(2026.11).

**Autonomous AI Lakehouse (OCI)** — Autonomous Data Warehouse의 후속 워크로드로, Oracle Database 기반 자동 튜닝과 Apache Iceberg 등 오픈 포맷을 지원합니다. 신규 생성 시 컴퓨트는 ECPU로 지정합니다. Oracle은 [Snowflake AI Data Cloud](https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/)를 OCI의 퍼스트파티 서비스로 제공할 예정이라고 발표했습니다(2026.10).

## 데이터 레이크 vs 데이터 웨어하우스 vs 레이크하우스

| 아키텍처 | 특징 | 적합한 경우 |
| --- | --- | --- |
| **데이터 레이크** | 원시 데이터를 그대로 저장 (S3/ADLS/GCS). 스키마 온 리드 | 다양한 형식의 대량 데이터 저장, ML 학습 데이터 |
| **데이터 웨어하우스** | 정제된 데이터를 구조화하여 저장. 스키마 온 라이트 | 정형 데이터 분석, BI 리포트, 대시보드 |
| **레이크하우스** | 레이크 위에 웨어하우스 기능 추가 (Delta Lake, Iceberg) | 두 가지를 통합하고 싶을 때 |

벤더별 레이크하우스 접근:

| 벤더 | 레이크하우스 접근 |
| --- | --- |
| AWS | S3 + Glue Catalog + Redshift Spectrum + Athena (Apache Iceberg 지원). Redshift Iceberg 기능과 Glue의 Snowflake·Databricks 카탈로그 연동은 2026.11 발표. DuckDB 기반 Athena는 프리뷰(2026.12, 워크그룹 선택). EMR·Redshift DuckDB는 예정. |
| Azure | ADLS Gen2 + Synapse + Delta Lake. 신규 레이크하우스는 Microsoft Fabric OneLake. Azure Databricks [Private network gateway](https://learn.microsoft.com/en-us/azure/databricks/security/network/serverless-network-security/private-network-gateway)(GA, Premium)는 서버리스 컴퓨팅을 고객 VNet 리소스에 연결 |
| Google Cloud | GCS + BigQuery. 외부 테이블은 BigLake 테이블(제품명 BigLake는 Google Cloud Lakehouse로 변경). [Managed Service for Apache Spark](https://docs.cloud.google.com/managed-spark/docs/release-notes#December_10_2026) 서버리스 런타임 1.2.93·2.2.93의 BigQuery 커넥터에서 전체 쿼리 푸시다운 제거. 기존 `datacatalog`·`kinesis` 계보 전송 설정은 `gcplineage`로 이전 필요 |
| OCI | Object Storage + Autonomous AI Lakehouse + OCI Data Flow (Spark) |

- **AWS** — Redshift는 Iceberg 다중 문장 트랜잭션과 타임 트래블을 지원합니다(2026.11). Glue Data Catalog는 Snowflake Horizon Catalog와 Databricks Unity Catalog 연동을 발표했습니다(2026.11). Glue 6.1과 EMR 8.2는 SQL 파이프라인 단계에 [Iceberg 구체화 뷰](https://aws.amazon.com/about-aws/whats-new/2026/12/iceberg-materialized-views-for-data-pipelines/)를 지원하며 프로젝션·필터·내부 조인을 증분 갱신할 수 있습니다.
- **AWS** — [DuckDB 기반 Athena](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb/)는 워크그룹에서 선택할 수 있는 프리뷰입니다(2026.12). EMR·Redshift에 DuckDB를 도입하는 것은 [계획 단계](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/)입니다.

## BI 시각화 도구

분석 결과를 사람이 보려면 BI(Business Intelligence) 도구가 필요합니다.

| 벤더 | BI 도구 | 특징 |
| --- | --- | --- |
| AWS | [AWS Quick Sight](https://aws.amazon.com/quick/) | AWS Quick 산하 BI 기능 (구 QuickSight). AI 에이전트 기반 자연어 질의, 대시보드, 분석. Quick Desktop 앱에서도 접근 가능 |
| Azure | [Power BI](https://learn.microsoft.com/en-us/power-bi/fundamentals/power-bi-overview) | Excel 연동, Copilot 통합, Microsoft Fabric의 BI 워크로드 |
| Google Cloud | [Looker](https://cloud.google.com/looker) / [Data Studio](https://docs.cloud.google.com/data-studio/welcome) | LookML 기반 시맨틱 레이어. Data Studio(구 Looker Studio)는 무료 버전을 제공 |
| OCI | [Oracle Analytics Cloud](https://docs.oracle.com/en/cloud/paas/analytics-cloud/) | Oracle 네이티브. 대화형 시각화와 리포트·대시보드 |
| 3rd party | Tableau, Metabase, Apache Superset | 벤더 중립, 멀티클라우드 환경에서 유용 |

BI 도구가 중요한 이유:
- SQL 모르는 비즈니스 사용자도 데이터 활용 가능
- 대시보드로 실시간 모니터링
- 셀프서비스 분석 → 데이터팀 병목 해소

## 선택 기준

| 기준 | 권장 |
| --- | --- |
| 인프라 관리 최소화 + 쿼리 기반 과금 | BigQuery |
| 기존 AWS 데이터 레이크(S3)와 통합 | Redshift + Spectrum |
| SQL + Spark + BI 통합 플랫폼 | Synapse / Microsoft Fabric |
| Oracle DB 워크로드 + 자동 튜닝 | OCI Autonomous AI Lakehouse |
| 비용 예측 가능성 (고정 용량) | Redshift 클러스터 / BigQuery 슬롯 예약 |
| 간헐적 분석 (비용 최소화) | BigQuery 온디맨드 / Redshift Serverless / Synapse 서버리스 |

## 자주 하는 실수

- **운영 DB에서 직접 분석 쿼리 실행** — OLTP와 OLAP을 분리하지 않으면 분석 쿼리가 트랜잭션 처리 성능을 저하시킵니다. 반드시 분석 전용 플랫폼으로 분리하세요.
- **쿼리 스캔량 기반 과금에서 SELECT * 남용** — BigQuery 등 스캔량 과금 모델에서 필요한 컬럼만 지정하지 않으면 스캔량이 늘어 비용이 커집니다.
- **데이터 레이크에 거버넌스 없이 데이터 적재** — 스키마 관리, 접근 제어, 데이터 카탈로그 없이 쌓으면 "데이터 늪(Data Swamp)"이 됩니다.

## 체크리스트

- [ ] OLTP(운영)와 OLAP(분석) 워크로드가 물리적으로 분리되어 있는가
- [ ] 분석 플랫폼의 과금 모델(스캔량/슬롯/노드)을 이해하고 비용 상한을 설정했는가
- [ ] 데이터 카탈로그와 접근 제어 정책이 구성되어 있는가

## 참고하기

### AWS

- [Amazon Redshift 문서](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html)
- [AWS Quick 문서](https://docs.aws.amazon.com/quick/latest/userguide/what-is.html)
- [AWS Quick Desktop 다운로드](https://aws.amazon.com/quick/download/)

### Azure

- [Azure Synapse Analytics 문서](https://learn.microsoft.com/azure/synapse-analytics/)
- [Microsoft Fabric 문서](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview)

### Google Cloud

- [Google BigQuery 문서](https://cloud.google.com/bigquery/docs)

### OCI

- [Oracle Autonomous AI Lakehouse](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/about-autonomous-database-workloads.html)

### 표준 및 커뮤니티

- [Apache Iceberg](https://iceberg.apache.org/)
- [Delta Lake](https://delta.io/)
