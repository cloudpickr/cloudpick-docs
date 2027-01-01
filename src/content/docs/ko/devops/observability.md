---
title: "통합 관찰가능성 아키텍처"
description: "멀티클라우드 환경에서 로그, 메트릭, 트레이스를 통합하는 관찰가능성 아키텍처 패턴을 설명합니다."
---

> 문서 기준: 2026년 10월

:::note
단일 클라우드 모니터링 기초는 [모니터링](../../devops/monitoring/)을 참고하세요. SLI/SLO/SLA 개념은 [SLI/SLO와 에러 버짓](../../devops/slo/)에서 다루고 있습니다. 이 문서는 **멀티클라우드 환경에서 어떻게 관찰가능성을 통합하는가** 에 초점을 맞춥니다.
:::

## 왜 통합이 문제인가

멀티클라우드 환경에서는 각 벤더가 자체 관찰가능성 도구를 제공합니다.

| 벤더 | 로그 | 메트릭 | 트레이스 |
| --- | --- | --- | --- |
| AWS | CloudWatch Logs | CloudWatch Metrics | X-Ray (SDK·데몬은 유지보수 모드, 신규 계측에는 OpenTelemetry 권장) |
| Azure | Azure Monitor Logs | Azure Monitor Metrics | Application Insights |
| Google Cloud | Cloud Logging | Cloud Monitoring | Cloud Trace |
| OCI | OCI Logging | OCI Monitoring | OCI APM |

이 도구들을 각각 운영하면:

- **사일로** — 한 요청이 여러 클라우드를 거치면 전체 흐름을 추적하기 어려움
- **중복 비용** — 각 플랫폼 라이선스, 저장소, 교육 비용
- **일관성 부족** — 대시보드와 알림이 분산되어 운영 팀 혼란
- **벤더 종속** — 특정 도구에 깊이 의존하면 전환 비용 증가

## OpenTelemetry 표준

[OpenTelemetry](https://opentelemetry.io/)는 CNCF 프로젝트로 **벤더 중립적인 관찰가능성 표준** 을 제공합니다. 로그/메트릭/트레이스를 통일된 방식으로 수집합니다.

```mermaid
graph LR
    A1[AWS 워크로드] --> O[OpenTelemetry<br/>Collector]
    A2[Azure 워크로드] --> O
    A3[Google Cloud 워크로드] --> O
    A4[OCI 워크로드] --> O
    O --> B[중앙 관찰가능성<br/>플랫폼]
```

- **Language SDK** — 주요 언어(Java, Python, Go, JavaScript, .NET 등)용 계측 라이브러리
- **Collector** — 데이터를 수집·가공·전송하는 에이전트
- **Semantic Conventions** — 속성의 이름과 의미를 정하는 규약 (예: `http.request.method`, `service.name`)

벤더 공식 지원:

- [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/)
- [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview#getting-started)
- [Google Cloud OpenTelemetry](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/application-developers) — [Managed OpenTelemetry for GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/managed-otel-gke) (GA)는 클러스터에서 OTLP 로그·메트릭·트레이스를 수집합니다.
- [OCI OpenTelemetry 지원](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/doc/configure-open-source-tracing-systems.html)

## 통합 패턴

### 1. Fan-in (중앙 집계)

각 클라우드 워크로드의 데이터를 하나의 중앙 플랫폼으로 보냅니다.

```mermaid
graph LR
    A[AWS] --> C[중앙 플랫폼]
    B[Azure] --> C
    G[Google Cloud] --> C
    O[OCI] --> C
```

- **장점** — 단일 대시보드, 교차 클라우드 상관관계 분석
- **단점** — 중앙 플랫폼이 단일 장애점, 데이터 이동 비용
- **사용** — 일반적인 멀티클라우드 운영 조직

### 2. Fan-out (쿼리 연합)

각 클라우드에 데이터를 유지하고, 조회 시점에 여러 소스에 동시 쿼리합니다.

```mermaid
graph LR
    U[운영자·쿼리] --> F[쿼리 연합 계층]
    F --> A[AWS 로그]
    F --> B[Azure 로그]
    F --> G[Google Cloud 로그]
```

- **장점** — 원본의 상시 복제를 줄일 수 있음
- **단점** — 쿼리 지연, 연합 엔진 필요
- **사용** — 원본을 각 클라우드에 유지해야 할 때 검토. Grafana 데이터 소스로 조회할 경우에도 쿼리 결과의 전송 경로를 확인하세요.

### 3. 하이브리드

중요 메트릭만 중앙 집계, 상세 로그는 원위치 유지.

## 3rd Party 플랫폼 비교

서드파티 플랫폼을 사용하면 여러 클라우드의 관찰가능성 데이터를 한 도구에서 조회할 수 있습니다.

| 플랫폼 | 특징 | 참고 |
| --- | --- | --- |
| [Datadog](https://www.datadoghq.com/) | 대시보드, 클라우드 통합, APM | SaaS |
| [New Relic](https://newrelic.com/) | 전체 스택 APM, 데이터 수집량과 사용자 또는 컴퓨팅 기준 요금 | SaaS |
| [Dynatrace](https://www.dynatrace.com/) | Dynatrace Intelligence의 이상 탐지와 근본 원인 분석 | 엔터프라이즈 |
| [Splunk](https://www.splunk.com/) | Observability Cloud의 APM, Splunk Platform 로그 연동 | 엔터프라이즈 |
| [Elastic Observability](https://www.elastic.co/observability) | 로그·메트릭·트레이스 분석 | 셀프 호스팅 가능 |
| [Grafana Cloud](https://grafana.com/products/cloud/) | 관리형 Prometheus 메트릭, Loki 로그, Tempo 트레이스 | OpenTelemetry 수집 지원 |

## 자체 구축 스택

클라우드 이식성과 비용 제어가 중요하다면 오픈소스 스택을 직접 구축할 수 있습니다.

| 영역 | 오픈소스 |
| --- | --- |
| 메트릭 | [Prometheus](https://prometheus.io/), [Thanos](https://thanos.io/), [VictoriaMetrics](https://victoriametrics.com/) |
| 로그 | [Elasticsearch](https://www.elastic.co/docs/reference/elasticsearch/), [OpenSearch](https://opensearch.org/), [Loki](https://grafana.com/oss/loki/) |
| 트레이스 | [Jaeger](https://www.jaegertracing.io/), [Tempo](https://grafana.com/oss/tempo/) |
| 대시보드 | [Grafana](https://grafana.com/) |
| 수집기 | [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/), [Fluent Bit](https://fluentbit.io/) |

CNCF의 [Cloud Native Landscape — Observability](https://landscape.cncf.io/guide#observability-and-analysis)에 전체 생태계가 정리되어 있습니다.

## 비용 고려사항

관찰가능성 비용을 산정할 때 플랫폼별 수집, 보존, 쿼리 요금을 구분해서 확인하세요. 클라우드 간 전송에는 이그레스 비용도 고려해야 합니다.

### 주요 비용 요인

- **로그 수집량** — 로그 레벨에 따라 저장하는 이벤트가 달라지므로 환경별 수집량을 측정
- **메트릭 카디널리티** — 고유한 레이블 조합이 늘수록 시계열 수 증가 (예: 사용자 ID별 메트릭)
- **트레이스 샘플링** — 필요한 오류와 지연 사례를 보존하면서 저장량을 줄이는 정책을 검증
- **클라우드 간 이그레스** — Fan-in의 클라우드별 전송량과 이그레스 요율을 확인

### 비용 절감 전략

- **샘플링** — 트레이스는 대표성만 유지
- **압축/계층화** — 오래된 로그는 저렴한 스토리지로 이동
- **필터링** — 수집 단계에서 불필요한 로그 제거
- **집계** — 원시 로그 대신 집계된 메트릭만 중앙 전송
- **리전 내 처리** — 가능하면 리전 내에서 집계 후 메트릭만 전송

## 멀티클라우드 통합 모니터링 (Single Pane of Glass)

AWS CloudWatch, Azure Monitor, Google Cloud Cloud Monitoring을 각각 보는 것은 비효율적입니다. 멀티클라우드 환경에서는 **한 곳에서 모든 클라우드의 상태를 볼 수 있는 통합 대시보드**가 필요합니다.

| 접근 방식 | 설명 | 도구 |
| --- | --- | --- |
| **OpenTelemetry 표준화** | 벤더 중립 계측 → 단일 백엔드로 수집 | OTel Collector + Grafana/Datadog |
| **서드파티 통합 플랫폼** | 연결한 소스의 메트릭·로그를 하나의 SaaS에서 조회 | Datadog, New Relic, Dynatrace, Splunk |
| 벤더 네이티브 통합 | AWS 텔레메트리와 Azure 플랫폼 로그·메트릭·Application Insights 트레이스 통합 | [Amazon CloudWatch Omni](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-omni-microsoft-azure/) |
| **오픈소스 스택** | 백엔드와 대시보드 자체 운영 | Prometheus + Grafana + Loki + Tempo |

**통합 모니터링 구성 시 고려사항:**

- 각 벤더의 네이티브 메트릭을 OTel 또는 Prometheus 형식으로 변환
- 알림을 공통 도구(PagerDuty, Jira Service Management 등)로 라우팅
- 대시보드에서 벤더별 필터링 가능하도록 태그/라벨 표준화
- 비용: 플랫폼별 과금 단위를 확인하고 로그 볼륨 관리

## 구현 체크리스트

멀티클라우드 관찰가능성 도입 시 확인할 항목:

- [ ] OpenTelemetry 표준을 사용하여 벤더 종속 계측 피하기
- [ ] `service.name`, `deployment.environment.name` 등 공통 속성 규약 정의
- [ ] 트레이스 샘플링 정책 설정 (헤드 샘플링 / 테일 샘플링)
- [ ] 로그 레벨별 수집/보존 정책 수립 (예: ERROR 90일, INFO 7일)
- [ ] 클라우드 네이티브 메트릭(CPU, 네트워크)은 벤더 도구 유지
- [ ] 애플리케이션 메트릭/트레이스는 중앙 플랫폼으로 통합
- [ ] SLO 정의와 에러 버짓 대시보드 구성 ([SLI/SLO와 에러 버짓](../../devops/slo/) 참고)
- [ ] 알림 라우팅 표준화 (PagerDuty, Jira Service Management 등)
- [ ] 비용 모니터링 (관찰가능성 플랫폼 자체 비용)

## 지속적으로 해야 할 것

- **대시보드/알림 정기 리뷰** — 분기마다 대시보드가 현재 아키텍처를 반영하는지 확인합니다.
- **알림 노이즈 제거** — 무시되는 알림은 제거하거나 임계치를 조정합니다. 알림 피로는 실제 장애를 놓치게 합니다.
- **SLO 기반 알림 튜닝** — 에러 버짓 소진 속도 기반 알림으로 전환하면 노이즈가 줄어듭니다.

## 자주 하는 실수

- **모든 로그를 DEBUG 레벨로 중앙 플랫폼에 전송** — 수집 비용이 폭증합니다. 환경별 로그 레벨 정책(프로덕션은 WARN 이상)을 수립하세요.
- **메트릭 태그에 고카디널리티 값 사용** — 사용자 ID나 요청 ID 같은 값은 시계열 수를 늘립니다. 상세 분석은 로그나 트레이스로 처리할 수 있는지 검토하세요.
- **샘플링 정책 없이 모든 트레이스 저장** — 저장량을 줄일 필요가 있다면 테일 샘플링에서 오류·고지연 등 보존 조건을 설정합니다. 수집기 용량과 실제 보존율을 측정하세요.

## 관련 문서

- [모니터링](../../devops/monitoring/)
- [SLI/SLO](../../devops/slo/)
- [플랫폼 엔지니어링](../../devops/platform-engineering/)
- [보안 태세 관리](../../security/security-posture/)

## 참고하기

### 표준 및 오픈소스

- [OpenTelemetry 공식 문서](https://opentelemetry.io/docs/)
- [CNCF Observability TAG](https://github.com/cncf/tag-observability)
- [Cloud Native Observability Landscape](https://landscape.cncf.io/guide#observability-and-analysis)

### AWS

- [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/)
- [CloudWatch 문서](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/)
- [AWS X-Ray 문서](https://docs.aws.amazon.com/xray/)

### Azure

- [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview#getting-started)
- [Application Insights 문서](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor 문서](https://learn.microsoft.com/azure/azure-monitor/)

### Google Cloud

- [Google Cloud OpenTelemetry](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/application-developers)
- [Cloud Logging 문서](https://docs.cloud.google.com/logging/docs)
- [Cloud Monitoring 문서](https://docs.cloud.google.com/monitoring/docs)
- [Cloud Trace 문서](https://docs.cloud.google.com/trace/docs)

### OCI

- [OCI APM OpenTelemetry](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/doc/configure-open-source-tracing-systems.html)
- [OCI Logging 문서](https://docs.oracle.com/en-us/iaas/Content/Logging/home.htm)
- [OCI Monitoring 문서](https://docs.oracle.com/en-us/iaas/Content/Monitoring/home.htm)
