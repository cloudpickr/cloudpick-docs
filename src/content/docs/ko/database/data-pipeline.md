---
title: "데이터 파이프라인과 ETL"
description: "데이터 파이프라인(ETL/ELT)의 개념, 벤더별 서비스, 배치 vs 스트리밍 선택을 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

:::note[선행 지식 및 연결 문서]
파이프라인의 소스가 되는 데이터 저장소는 [관리형 RDB](../../database/managed-rdb/)·[NoSQL](../../database/nosql/), 수집 계층인 이벤트 스트리밍은 [메시징](../../database/messaging/)을, 최종 적재 대상인 분석 플랫폼은 [분석](../../database/analytics/)을 참고하세요. 이 문서는 데이터를 이동·가공하는 ETL/ELT 파이프라인에 초점을 둡니다.
:::

원본 데이터를 [분석 플랫폼](../../database/analytics/)이나 ML 파이프라인에서 사용하려면 **추출(Extract) → 변환(Transform) → 적재(Load)** 과정이 필요합니다.

| 구분 | ETL | ELT |
| --- | --- | --- |
| **변환 위치** | 파이프라인 중간 (별도 엔진) | 적재 후 대상 시스템에서 변환 |
| **적합한 경우** | 데이터 정제가 복잡, 대상 시스템 부하 제한 | 대상이 BigQuery/Redshift처럼 연산 능력 충분 |
| **트렌드** | 전통적 방식 | 클라우드 DW의 연산력 활용으로 주류화 |

## 벤더별 서비스 비교

| 벤더 | 배치 ETL/ELT | 스트리밍 | 오케스트레이션 |
| --- | --- | --- | --- |
| AWS | [Glue](https://docs.aws.amazon.com/glue/) (서버리스 Spark). Glue 6.1·Glue Data Catalog 서드파티 탐색 정식 제공(2026.11), AWS Context 정식 제공(2026.12, 온톨로지와 일부 커넥터 프리뷰). | [Kinesis Data Streams](https://docs.aws.amazon.com/kinesis/), [Managed Service for Apache Flink](https://docs.aws.amazon.com/managed-flink/) | [Step Functions](https://docs.aws.amazon.com/step-functions/), [MWAA](https://docs.aws.amazon.com/mwaa/) (Airflow) |
| Azure | [Data Factory](https://learn.microsoft.com/azure/data-factory/). [Fabric Dataflow Gen2의 Mapping Data Flow 변환](https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new#generally-available-features)은 정식 제공되며, Spark 기반 변환을 실행하거나 적격 Data Factory·Synapse 파이프라인을 마이그레이션할 때 사용할 수 있습니다(2026.11). | [Stream Analytics](https://learn.microsoft.com/azure/stream-analytics/) | Data Factory 파이프라인, [Synapse Pipelines](https://learn.microsoft.com/azure/synapse-analytics/) |
| Google Cloud | [Dataflow](https://cloud.google.com/dataflow/docs) (Apache Beam) | Dataflow (통합) | [Managed Service for Apache Airflow](https://cloud.google.com/composer/docs) (구 Cloud Composer), [Workflows](https://cloud.google.com/workflows/docs) |
| OCI | [OCI Data Integration](https://docs.oracle.com/en-us/iaas/data-integration/home.htm) | [OCI Streaming](https://docs.oracle.com/en-us/iaas/Content/Streaming/home.htm) + [Data Flow](https://docs.oracle.com/en-us/iaas/data-flow/using/home.htm) (Spark) | OCI Data Integration 파이프라인 |

- **AWS** — [Glue 6.1](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-61-lower-costs-lineage-iceberg/)은 내장 데이터 계보, 사용량 추적용 시스템 테이블, Apache Iceberg 구체화 뷰의 증분 갱신 개선을 정식 제공합니다(2026.11).
- **AWS** — [Glue Data Catalog](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/)는 Snowflake Horizon Catalog와 Databricks Unity Catalog의 데이터셋 탐색을 정식 지원합니다(2026.11).
- **AWS** — [AWS Context](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/)는 데이터 간 관계, 비즈니스 용어, 정책을 그래프로 매핑하는 기능을 정식 제공합니다. 적격 AWS 데이터·분석 서비스의 그래프 생성과 저장에는 추가 요금이 없습니다. 온톨로지와 일부 커넥터는 프리뷰입니다(2026.12).

## 배치 vs 스트리밍

| 항목 | 배치 | 스트리밍 |
| --- | --- | --- |
| **지연** | 분–시간 | 초–분 |
| **비용** | 실행 시간만 과금 (서버리스) | 상시 실행 (또는 이벤트 기반) |
| **복잡도** | 낮음 | 높음 (순서, 중복, 지연 처리) |
| **적합한 경우** | 일/주 단위 리포트, 대량 마이그레이션 | 실시간 대시보드, 이상 탐지, 추천 |

## Zero-ETL

운영 DB에서 분석 플랫폼으로 데이터를 **파이프라인 없이 자동으로** 복제/동기화하는 접근입니다. ETL 파이프라인 구축·유지보수 부담을 제거하는 것이 목표입니다.

### ETL → ELT → Zero-ETL 흐름

| 세대 | 방식 | 부담 |
| --- | --- | --- |
| ETL | 별도 엔진에서 변환 후 적재 | 파이프라인 구축·운영·모니터링 |
| ELT | 적재 후 DW에서 변환 | 파이프라인은 단순화, 변환 로직은 여전히 필요 |
| Zero-ETL | 소스 → 대상 자동 복제, 파이프라인 불필요 | 설정만 하면 됨 (이론상) |

### 벤더별 Zero-ETL 현황

| 벤더 | 서비스 | 소스 → 대상 |
| --- | --- | --- |
| AWS | Aurora Zero-ETL | Aurora MySQL/PostgreSQL → Redshift·SageMaker (S3 Tables는 Preview) |
| AWS | AWS Glue Zero-ETL | DynamoDB·Oracle Database@AWS·Salesforce/SAP/Zendesk → Redshift·SageMaker |
| Azure | Fabric Mirroring | Azure SQL·Cosmos DB·Google BigQuery·Snowflake 등 → Microsoft Fabric OneLake |
| Google Cloud | Datastream / Change Streams | MySQL·PostgreSQL·Oracle·Spanner/Bigtable → BigQuery (BigQuery 연속 쿼리는 반대 방향 출력 지원) |
| OCI | GoldenGate + Autonomous DB | 운영 DB → Autonomous Database |

### 아직 남아있는 한계

| 한계 | 설명 |
| --- | --- |
| **벤더 종속** | 분석 대상 플랫폼(Redshift·Fabric·BigQuery 등)에 종속됨. 외부 DB·타 클라우드·SaaS 연동이 확대되었으나 지원 범위는 제한적 |
| **변환 로직 부재** | 데이터를 "그대로" 복제할 뿐, 비즈니스 변환(정제, 집계, 조인)은 별도 필요 |
| **스키마 변경 대응** | 소스 스키마가 바뀌면 동기화가 깨지거나 수동 개입 필요 |
| **지원 소스 제한** | 모든 DB가 지원되는 게 아님. 특정 엔진/버전만 가능 |

:::note
Zero-ETL은 **단순 복제**에 적합하고, 복잡한 변환·다중 소스 조인·크로스 벤더 통합은 여전히 ETL/ELT 파이프라인이 필요합니다. 현실적으로는 Zero-ETL + 경량 ELT 조합이 될 것입니다.
:::

## 언제 무엇을 선택할 것인가

| 요구사항 | 권장 |
| --- | --- |
| 단순 복제 (지원 소스, 변환 불필요) | Zero-ETL |
| 서버리스 배치 ETL (Spark) | Glue 6.1 (정식 제공), Managed Service for Apache Spark (구 Dataproc), OCI Data Flow |
| 코드 없는 ETL (GUI 기반) | Data Factory, OCI Data Integration |
| 배치+스트리밍 통합 (Apache Beam) | Google Cloud Dataflow |
| 워크플로 오케스트레이션 (DAG) | Airflow (MWAA, Managed Service for Apache Airflow), Step Functions |
| 실시간 스트리밍 분석 | Managed Service for Apache Flink (구 Kinesis Data Analytics), Stream Analytics, Dataflow |

## 자주 하는 실수

- **배치로 충분한 워크로드에 스트리밍을 도입** — 실시간 처리가 필요 없는데 스트리밍을 선택하면 복잡도와 비용만 증가합니다. 일/주 단위 리포트는 배치로 충분합니다.
- **Zero-ETL을 만능으로 기대** — Zero-ETL은 단순 복제만 지원합니다. 비즈니스 변환(정제, 집계, 조인)이 필요하면 여전히 ETL/ELT 파이프라인이 필요합니다.
- **파이프라인 모니터링 없이 운영** — 데이터 지연, 스키마 변경, 실패한 작업을 감지하지 못하면 분석 결과가 오래된 데이터에 기반하게 됩니다.

## 체크리스트

- [ ] 워크로드의 지연 허용 범위(분/시간/일)를 정의하고 배치 vs 스트리밍을 선택했는가
- [ ] 파이프라인 실패 시 알림과 재시도 정책이 설정되어 있는가
- [ ] 소스 스키마 변경 시 파이프라인이 깨지지 않도록 스키마 진화(Schema Evolution) 전략이 있는가

## 참고하기

### AWS

- [AWS Glue 문서](https://docs.aws.amazon.com/glue/)
- [Amazon Kinesis 문서](https://docs.aws.amazon.com/kinesis/)

### Azure

- [Azure Data Factory 문서](https://learn.microsoft.com/azure/data-factory/)
- [Azure Stream Analytics 문서](https://learn.microsoft.com/azure/stream-analytics/)

### Google Cloud

- [Dataflow 문서](https://cloud.google.com/dataflow/docs)
- [Managed Service for Apache Airflow(구 Cloud Composer) 문서](https://cloud.google.com/composer/docs)

### OCI

- [OCI Data Integration 문서](https://docs.oracle.com/en-us/iaas/data-integration/home.htm)
- [OCI Data Flow 문서](https://docs.oracle.com/en-us/iaas/data-flow/using/home.htm)
