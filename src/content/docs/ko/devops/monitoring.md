---
title: "모니터링"
description: "메트릭/로그/트레이스, APM, SLO 모니터링, 알림 운영 원칙을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

:::note
멀티클라우드 통합 관찰가능성은 [통합 관찰가능성 아키텍처](../../devops/observability/)를 참고하세요.
:::

## 개요

온프레미스에서는 Nagios, Zabbix 같은 도구로 서버 상태를 모니터링할 수 있습니다. 관리형 클라우드 서비스는 수집된 메트릭, 로그, 트레이스의 저장·조회와 알림을 운영합니다. 수집 방식에 따라 에이전트 또는 애플리케이션 계측이 필요합니다.

### 왜 모니터링이 중요한가

- **장애 탐지** — 서버 다운, 응답 지연, 에러율 급증을 빠르게 감지합니다.
- **원인 분석** — "느리다"는 증상에서 "어떤 서비스의 어떤 쿼리가 느린지"까지 추적합니다.
- **용량 계획** — 트래픽 추이를 보고 스케일링 시점을 판단합니다.
- **비즈니스 의사결정** — 배포 후 전환율, 에러율 변화를 확인하여 롤백 여부를 결정합니다.

### 관찰가능성(Observability)의 세 기둥

- **메트릭** (Metrics) — CPU, 메모리, 요청 수 등 수치 데이터. 대시보드와 알림에 사용.
- **로그** (Logs) — 애플리케이션이나 시스템이 기록하는 이벤트 데이터. 문제 원인 분석에 사용.
- **트레이스** (Traces) — 분산 시스템에서 요청이 거치는 경로 추적. 병목 구간 식별에 사용.

이 세 가지를 **상관관계** (Correlation)로 연결하는 것이 핵심입니다. "에러율이 올랐다"(메트릭) → "어떤 요청에서?"(트레이스) → "구체적으로 무슨 에러?"(로그)를 하나의 흐름으로 추적할 수 있어야 합니다.

### APM (Application Performance Monitoring)

인프라 메트릭(CPU, 메모리)만으로는 "왜 느린지"를 알 수 없습니다. **APM**은 애플리케이션 코드 수준에서 응답 시간, DB 쿼리 시간, 외부 API 호출 시간을 측정하여 병목을 찾아줍니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | CloudWatch Application Signals / X-Ray | 서비스 맵과 SLO 모니터링, 분산 추적 |
| Azure | Azure Monitor Application Insights | 지원 환경 자동 계측, 성능 이상 탐지 |
| Google Cloud | Cloud Trace + Cloud Profiler | 트레이싱 + 코드 레벨 프로파일링 |
| OCI | OCI Application Performance Monitoring | 분산 트레이싱과 Availability Monitoring(합성 모니터링) |

### 왜 여럿이 함께 봐야 하는가

모니터링은 운영팀만의 도구가 아닙니다.

- **개발자** — 배포 후 에러율/지연 변화를 직접 확인. 코드 문제를 빠르게 파악.
- **운영/SRE** — 인프라 상태, 용량, SLO 준수 여부 모니터링.
- **제품/비즈니스** — 전환율, 사용자 경험 지표 확인.

같은 대시보드를 공유하면 "느리다"는 보고에 대해 개발자, 운영, 비즈니스가 동일한 데이터를 보고 빠르게 의사결정할 수 있습니다. 이것이 DevOps에서 **가시성** (Visibility)이 중요한 이유입니다.

### 알림은 액션으로 이어져야 한다

알림(Alert)은 받는 것이 목적이 아니라, **즉시 행동이 필요한 상황**에만 울려야 합니다. 모든 경고를 알림으로 보내면 피로(Alert Fatigue)가 쌓여 정작 중요한 알림을 무시하게 됩니다.

| 수준 | 기준 | 액션 |
| --- | --- | --- |
| **긴급 (Page)** | 사용자에게 영향. 즉시 대응 필요 | 당직자 호출. 자동 복구 트리거 |
| **경고 (Warning)** | 곧 문제가 될 수 있음 | 업무 시간 내 확인. 티켓 생성 |
| **정보 (Info)** | 참고용. 대응 불필요 | 대시보드에만 표시. 알림 안 보냄 |

:::caution
**Alert Fatigue(알림 피로)** — 너무 많은 알림은 오히려 중요한 알림을 놓치게 합니다. 액션 없이 받기만 하는 알림은 주기적으로 삭제하거나 Info 레벨로 낮추세요.
:::

지속 가능한 알림 운영을 위한 원칙:

- **액션 없는 알림은 제거하세요.** 받고도 아무것도 안 하는 알림은 노이즈입니다.
- **자동 복구를 먼저 시도하세요.** 알림 → Lambda/Runbook으로 자동 대응 → 실패 시에만 사람 호출.
- **정기적으로 알림을 리뷰하세요.** 한 달간 한 번도 액션하지 않은 알림은 삭제 후보입니다.

## SLO 모니터링

SLO 모니터링은 서비스 신뢰도를 정량적으로 추적합니다. 선택한 도구에서 SLI 측정, 에러 버짓 계산, 소진율 알림을 어떻게 구성하는지 확인하세요.

:::note
SLI/SLO/SLA 개념, 에러 버짓 운영, 벤더별 SLO 도구 비교는 [SLI/SLO와 에러 버짓](../../devops/slo/)을 참고하세요.
:::

## 제품 비교

### 메트릭 + 대시보드 + 알림

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | CloudWatch Metrics + Alarms | 지원되는 AWS 서비스의 메트릭과 커스텀 메트릭 |
| Azure | Azure Monitor Metrics + Alerts | Azure 서비스 통합. Action Groups로 알림 라우팅 |
| Google Cloud | Cloud Monitoring | Google Cloud 서비스 및 커스텀 메트릭. PromQL 쿼리 지원 |
| OCI | OCI Monitoring | 지원되는 OCI 서비스의 메트릭과 알람. Notifications로 알림 전송 |

### 로그

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | CloudWatch Logs | 로그 그룹/스트림 구조. Logs Insights로 쿼리 |
| Azure | Azure Monitor Logs (Log Analytics) | KQL(Kusto Query Language)로 분석 |
| Google Cloud | Cloud Logging | 지원 로그 수집. Observability Analytics에서 SQL 쿼리 |
| OCI | OCI Logging | 리소스의 서비스 로그를 활성화해 수집. OCI Log Analytics로 분석 |

### 분산 트레이싱

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | AWS X-Ray | 분산 추적 백엔드. OpenTelemetry로 계측·전송 |
| Azure | Azure Monitor Application Insights | 분산 요청과 종속성 추적. OpenTelemetry 계측 지원 |
| Google Cloud | Cloud Trace | 분산 추적. 계측한 OpenTelemetry 트레이스를 전송할 수 있음 |
| OCI | OCI APM Tracing | 분산 트레이싱. OpenTelemetry 호환 |

### 통합 대시보드

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | CloudWatch Dashboards | |
| Azure | Azure Dashboards / Workbooks | Workbooks로 인터랙티브 리포트 |
| Google Cloud | Cloud Monitoring Dashboards | |
| OCI | OCI Console Dashboards | 커스텀 대시보드 |

## 핵심 차이점

**AWS CloudWatch** — CloudWatch 알람에서 SNS와 Lambda를 연결해 복구 작업을 실행할 수 있습니다. X-Ray SDK와 Daemon은 2026년 2월부터 유지보수 모드이며, AWS는 OpenTelemetry 계측을 권장합니다. 2026년 9월 23일 정식 출시된 Amazon CloudWatch Omni는 11월 21일부터 Azure 리소스 로그, Azure Monitor 플랫폼 메트릭, Application Insights 트레이스 수집을 지원합니다. CloudWatch Observations는 11월 29일 공개된 프리뷰 기능으로, 사용하려면 CloudWatch Omni를 활성화해야 합니다.

**Azure Monitor** — Application Insights는 APM을 제공하고, Workbooks는 대화형 보고서를 구성합니다. Azure Monitor pipeline은 OTLP 로그·메트릭·트레이스의 관리형 수집을 공개 프리뷰로 제공합니다. 메트릭의 대상은 Azure Monitor 작업 영역입니다.

**Google Cloud Observability** — OpenTelemetry로 애플리케이션을 계측할 수 있습니다. Cloud Logging에서 싱크를 구성하면 로그를 BigQuery로 라우팅해 분석할 수 있습니다.

**OCI의 모니터링 서비스** — OCI Monitoring으로 서비스 메트릭과 알람을 관리하고, OCI Log Analytics로 로그를 분석·시각화합니다. 분산 트레이싱은 OCI Application Performance Monitoring에서 제공합니다.

### 멀티클라우드 모니터링

여러 벤더를 사용하는 환경에서의 통합 모니터링(Grafana, Datadog, OpenTelemetry 등)은 [통합 관찰가능성 아키텍처](../../devops/observability/)에서 다룹니다.

## 자주 하는 실수

- **알림 피로 방치** — 너무 많은 알림을 설정하면 중요한 알림이 노이즈에 묻혀 무시됩니다. 액션이 필요 없는 알림은 제거하거나 Info 레벨로 낮추세요.
- **대시보드만 만들고 안 보기** — 대시보드를 정교하게 만들어 놓고 아무도 보지 않으면 의미가 없습니다. 주간 리뷰 루틴을 만드세요.
- **메트릭 수집만 하고 액션 없음** — 메트릭을 수집하지만 임계값 초과 시 자동 대응(알림, 스케일링, 런북 실행)이 없으면 모니터링의 가치가 없습니다.

## 체크리스트

- [ ] 알림 임계값이 적절한지 정기적으로 리뷰하고 있는가
- [ ] 핵심 대시보드를 주간 단위로 리뷰하는 루틴이 있는가
- [ ] 알림이 올바른 담당자/채널로 라우팅되고 있는가
- [ ] 한 달간 액션 없는 알림을 식별하여 노이즈를 제거하고 있는가

## 관련 문서

- [SLI/SLO와 에러 버짓](../../devops/slo/)
- [재해복구](../../governance/dr/)

## 참고하기

### AWS

- [Amazon CloudWatch 문서](https://docs.aws.amazon.com/ko_kr/cloudwatch/)
- [AWS X-Ray 문서](https://docs.aws.amazon.com/ko_kr/xray/)

### Azure

- [Azure Monitor 문서](https://learn.microsoft.com/ko-kr/azure/azure-monitor/)
- [Application Insights 문서](https://learn.microsoft.com/ko-kr/azure/azure-monitor/app/app-insights-overview)

### Google Cloud

- [Cloud Monitoring 문서](https://docs.cloud.google.com/monitoring/docs)
- [Cloud Logging 문서](https://docs.cloud.google.com/logging/docs)
- [Cloud Trace 문서](https://docs.cloud.google.com/trace/docs)

### OCI

- [OCI Monitoring 문서](https://docs.oracle.com/en-us/iaas/Content/Monitoring/home.htm)
- [OCI Logging 문서](https://docs.oracle.com/en-us/iaas/Content/Logging/home.htm)
- [OCI Application Performance Monitoring](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/home.htm)
