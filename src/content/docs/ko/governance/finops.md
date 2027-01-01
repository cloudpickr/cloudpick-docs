---
title: "FinOps"
description: "FinOps 라이프사이클, 비용 관리 도구, 실무 적용 순서, FOCUS 스펙을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 10월

## FinOps란

FinOps는 기술 투자의 비즈니스 가치를 높이기 위해 엔지니어링, 재무, 비즈니스 팀이 협력하는 운영 체계입니다. 이 문서는 [FinOps Foundation 프레임워크](https://www.finops.org/framework/)를 클라우드에 적용하는 방법을 다룹니다.

FinOps의 3단계 라이프사이클:

| 단계 | 설명 |
| --- | --- |
| **Inform** | 비용 가시성 확보 — 누가, 무엇에, 얼마를 쓰고 있는지 파악 |
| **Optimize** | 비용 최적화 — 사이징, 예약, 스팟 활용, 미사용 리소스 제거 |
| **Operate** | 지속적 운영 — 예산 설정, 이상 탐지, 거버넌스 자동화 |

:::note
FinOps는 단순히 비용을 줄이는 활동이 아닙니다. 필요한 곳에는 비용을 쓰되, 비용과 비즈니스 가치의 관계를 투명하게 만드는 운영 방식입니다.
:::

### 단위 경제 (Unit Economics)

"월 비용이 얼마인가?"보다 "사용자 1명당 비용", "트랜잭션 1건당 비용"을 추적하는 것이 사업 의사결정에 유용합니다.

| 지표 예시 | 계산 예 |
| --- | --- |
| 활성 사용자당 비용 | 월 인프라 비용 / 월간 활성 사용자 수 (MAU) |
| 트랜잭션당 비용 | 월 비용 / 월 처리된 요청 수 |
| 매출 대비 인프라 비중 | 월 인프라 비용 / 월 매출 |

단위 경제를 추적하면 트래픽 증가 시 비용이 선형인지 확인하고, 서비스별 수익성을 평가할 수 있습니다.

## 주요 CSP 비용 관리 도구 비교

| 항목 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| 비용 분석 | [AWS Cost Explorer](https://aws.amazon.com/aws-cost-management/aws-cost-explorer/) | [Microsoft Cost Management](https://azure.microsoft.com/en-us/products/cost-management) | [Cloud Billing Reports](https://cloud.google.com/billing/docs/reports) | [OCI Cost Analysis](https://docs.oracle.com/iaas/Content/Billing/Concepts/costanalysisoverview.htm) |
| 예산/알림 | [AWS Budgets](https://aws.amazon.com/aws-cost-management/aws-budgets/) | [Azure Budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | [Budget Alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets) | [OCI Budgets](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/budgetsoverview.htm) |
| 추천/어드바이저 | [AWS Cost Optimization Hub](https://aws.amazon.com/aws-cost-management/cost-optimization-hub/) | [Azure Advisor](https://azure.microsoft.com/en-us/products/advisor) | [FinOps hub](https://docs.cloud.google.com/billing/docs/how-to/finops-hub) | [Cloud Advisor](https://docs.oracle.com/en-us/iaas/Content/CloudAdvisor/Concepts/cloudadvisoroverview.htm) |
| 비용 할당 | Cost Allocation Tags | Cost Allocation (Tags + Subscriptions) | Projects + Labels + Tags | Cost Tracking Tags + Compartments |

### AI 비용 거버넌스

AI 비용은 배포 방식에 따라 다릅니다. 자체 호스팅 GPU에는 사이징과 약정이 적용될 수 있고, 관리형 LLM API에서는 모델 가격, 입력·출력 토큰, 에이전트 호출 횟수를 함께 관리합니다.

| 항목 | 기존 클라우드 비용 | AI 비용 |
| --- | --- | --- |
| 과금 단위 | 시간, GB, 요청 수 | 입력·출력 토큰 또는 GPU 시간 등 배포 방식별 단위 |
| 예측에 쓰는 값 | 리소스 수, 사용량, 단가 | 모델 단가, 프롬프트 길이, 호출 횟수 또는 GPU 사용량 |
| 최적화 레버 | 사이징, 예약, 스팟, 미사용 제거 | 모델 계층화, 토큰 예산, 프롬프트 캐싱, 서킷 브레이커 |

**실무 대응:**

- **태스크별 토큰 예산** — 에이전트/API 호출마다 최대 토큰 한도 설정
- **모델 계층화** — 분류는 경량 모델부터 검토하고, 복잡한 추론에는 작업별 평가 결과에 따라 모델 선택
- **프롬프트 캐싱** — 반복되는 시스템 프롬프트를 캐싱하여 입력 토큰 절감
- **비용 태그** — AI 워크로드를 별도 태그(`ai:true`, `model:classifier`)로 분리 추적
- **모델별 비용 배분** — AWS Cost Categories 규칙에서 Amazon Bedrock의 모델·모델 제공사·추론 유형·기능 속성으로 비용을 팀별로 배분(2026-12, 추가 요금 없음)
- **플랫폼 내장 비용 제어** — [Microsoft Foundry 비용 제어](https://learn.microsoft.com/azure/foundry/concepts/cost-controls)(Public Preview)처럼 프로젝트·모델 배포·에이전트·호스팅 에이전트 세션 단위로 지출·토큰 예산을 설정하고 임계치 도달 시 알림 또는 요청 차단을 적용(Preview 범위는 GPT·OpenAI o-시리즈 모델의 모델 토큰으로 한정되며, 타사 모델·PTU·도구/컴퓨트 비용은 제외)

:::note
GPU 학습/추론 인프라에 특화된 비용 최적화(용량 예약·스팟·right-sizing·유휴 회수·GPU-시간 배분)는 [GPU 인프라 — 추론 서빙·안정성·비용 최적화](../../ai/gpu-infra/serving-reliability-cost/#비용-최적화)를 참고하세요.
:::

### AWS Ops Agent for FinOps [Preview]

[AWS Ops Agent for FinOps](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/)(구 AWS FinOps Agent, [공식 문서](https://docs.aws.amazon.com/finops-agent/latest/userguide/what-is.html) 기준 Preview)는 [AWS Ops Agent](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/)(구 AWS DevOps Agent)의 FinOps 전문 영역입니다. 관리 계정 또는 위임 관리자 계정에서 AWS Organization 단위로 한 번 설정해 조직 전체 계정의 비용 이상 조사, 자연어 비용 질의, 정기 비용 보고서 생성을 수행하며, 작업 결과를 Slack에 게시하거나 조사 결과를 Jira 이슈로 생성할 수 있습니다.

함께 제공되는 [AWS Billing and Cost Management Data Hub](https://aws.amazon.com/about-aws/whats-new/2026/11/data-hub-billing-cost-management-preview/)(Preview)는 별도 비용 데이터 파이프라인 없이 13개월 분량의 시간별·리소스 수준 비용·사용량 데이터를 CUR 2.0 스키마로 제공하는 관리형 데이터 계층으로, FinOps 에이전트가 SQL로 직접 조회해 리소스·태그별 비용 변화를 분석할 수 있게 합니다(Preview에서는 FinOps 에이전트 연동에 제공).

| 기능 | 설명 |
| --- | --- |
| 이상 조사 및 질의 | AWS Cost Anomaly Detection 이벤트 기반 비용 이상 조사, 근본 원인 분석, 자연어 비용 질의 |
| 조직 단위 설정 | 관리 계정 또는 위임 관리자 계정에서 AWS Organization 전체 계정 범위로 일괄 설정 |
| Data Hub 연동 (Preview) | 13개월 시간별·리소스 수준 CUR 2.0 데이터를 SQL로 조회해 리소스·태그별 원인 분석 |
| 결과 전달 및 연동 | 정기 보고서 생성, Slack 게시·Jira 이슈 생성, AWS Ops Agent 채팅 연동 |
| 상태 | Preview (2026.12 AWS Ops Agent for FinOps로 재편) |

## 실무 적용 순서

FinOps를 처음 시작할 때는 도구를 많이 도입하기보다, 비용을 설명할 수 있는 최소 기준을 먼저 만드는 것이 중요합니다.

| 단계 | 해야 할 일 | 산출물 |
| --- | --- | --- |
| 1 | 계정/구독/프로젝트 구조 정리 | 비용 소유 조직 매핑 |
| 2 | 태그/라벨 표준 정의 | `service`, `env`, `owner`, `cost-center` 등 |
| 3 | 예산과 알림 설정 | 월별 예산, 임계치 알림 |
| 4 | 큰 비용 항목부터 최적화 | 미사용 리소스, 과대 사이징, 스토리지 클래스 |
| 5 | 예약/약정 할인 검토 | RI, Savings Plans, CUD 등 |

---

## Inform — 가시성 확보

비용을 줄이기 전에, 먼저 **어디에 얼마가 쓰이는지** 정확히 파악해야 합니다.

- **태그/라벨 정책** — 모든 리소스에 팀, 환경, 비용 센터를 태깅하여 비용 귀속을 명확히 합니다.
- **비용 대시보드** — 벤더별 비용 분석 도구(AWS Cost Explorer, Azure Cost Management, Google Cloud Billing)로 일별/주별 추세를 시각화합니다.
- **비용 알림** — 예산 임계값 알림과 비용 이상 탐지 알림을 각각 설정합니다. 알림 시점에는 비용 데이터 집계 지연을 고려합니다.
- **FOCUS 스펙 활용** — 멀티클라우드 환경에서는 FinOps FOCUS 표준으로 벤더 간 비용 데이터를 통합합니다.

### 태그/라벨 정책 설계

FinOps의 출발점은 **누가, 무엇에, 얼마를 썼는가** 를 정확히 귀속시키는 것입니다. 계정/구독/프로젝트 단위 분리만으로는 부족한 경우(같은 계정에 여러 팀의 리소스가 있는 경우 등)가 많아, 태그/라벨이 필수입니다.

### 표준 태그 세트

벤더에 중립적으로 권장되는 최소 태그 세트입니다.

| 태그 키 | 값 예시 | 용도 |
| --- | --- | --- |
| `env` / `environment` | `prod`, `staging`, `dev` | 환경별 비용 분석, 배포 정책 |
| `owner` | `team-payments@company.com` | 책임자 식별, 알림 라우팅 |
| `cost-center` | `CC-1001` | 회계 시스템 연계, Chargeback |
| `project` / `workload` | `checkout-api`, `ml-pipeline` | 서비스 단위 비용 분석 |
| `service-tier` | `critical`, `standard`, `low` | SLO/DR 정책과 연계 |
| `data-classification` | `public`, `internal`, `confidential` | 보안/감사 요건 |
| `compliance` | `pci`, `hipaa` | 규제 리소스 식별 |
| `managed-by` | `terraform`, `manual` | IaC 관리 여부, 드리프트 탐지 |

조직에 따라 `business-unit`, `customer`, `cost-allocation` 등을 추가할 수 있습니다.

### 태그 정책 원칙

- **일관된 대소문자와 표기** — `env` vs `Env` vs `environment`는 다른 키로 취급됨. 하나로 통일.
- **값 허용 목록 제한** — 자유 입력은 오타로 집계 실패. `prod`/`staging`/`dev`처럼 허용값 고정.
- **필수 태그 강제** — 태깅을 지원하는 리소스에는 생성 시 필수 태그를 요구하고, 나머지는 계정이나 프로젝트 기준으로 배분합니다.
- **상위 계층에서 상속** — 조직/OU/폴더/컴파트먼트 수준 태그가 하위 리소스에 자동 적용되면 운영 부담 감소.
- **기술 태그와 비용 태그 구분** — `app=nginx`는 기술, `cost-center=CC-1001`은 비용. 비용 리포트에서 노이즈 줄임.

### 벤더별 태그 거버넌스 도구

| 벤더 | 태그 강제/감사 | 참고 |
| --- | --- | --- |
| AWS | AWS Tag Policies, Resource Groups Tagging API, Cost Allocation Tags | Organization 수준에서 태그 정책 정의, Config Rule로 규정 위반 탐지 |
| Azure | [Azure Policy 태그 enforcement](https://learn.microsoft.com/azure/azure-resource-manager/management/tag-policies), [Cost allocation rules](https://learn.microsoft.com/azure/cost-management-billing/costs/allocate-costs) | Management Group 단위로 태그 정책 적용, 상속 정책 제공 |
| Google Cloud | [Resource Tags](https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview), [Labels](https://docs.cloud.google.com/resource-manager/docs/creating-managing-labels), [Organization Policy](https://docs.cloud.google.com/organization-policy/scope-policies) | Resource Tags는 정책과 비용 배분에, Labels는 비용 분석에 활용 |
| OCI | Tag Namespaces, Tag Defaults, Cost Tracking Tags | Tag Namespace로 키 관리, Tag Defaults로 Compartment 수준 자동 태깅 |

- **AWS** — 태그 강제·감사 도구 링크: [태그 정책](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html), [리소스 그룹 태깅](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/Welcome.html), [비용 할당 태그](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html).
- **OCI** — 태그 강제·감사 도구 링크: [태그 네임스페이스](https://docs.oracle.com/en-us/iaas/Content/Tagging/Tasks/managingtagsandtagnamespaces.htm), [태그 기본값](https://docs.oracle.com/en-us/iaas/Content/Tagging/Tasks/managingtagdefaults.htm), [비용 추적 태그](https://docs.oracle.com/en-us/iaas/Content/Tagging/Concepts/taggingoverview.htm).

### 배포 파이프라인에서의 강제

태그는 사람이 직접 붙이면 누락되기 쉽습니다. 정책 코드화로 강제합니다.

- **IaC 모듈 표준화** — Terraform 모듈에 필수 태그를 입력 변수로 강제. 누락 시 plan 단계에서 실패.
- **정책 게이트** — 생성 시 필수 태그 지원 여부를 확인하고 AWS SCP, Azure Policy, Google Cloud Organization Policy 또는 IaC 검증을 적용합니다.
- **CI/CD 검증** — PR 단계에서 `tflint`, `checkov`, `opa`로 태그 존재 여부 확인.
- **지속 감사** — AWS Config, Azure Resource Graph, Google Cloud Asset Inventory 쿼리로 정기 리포트.

### 시작 체크리스트

- [ ] 표준 태그 키 세트 정의 (8–10개 이내로 시작, 이후 확장)
- [ ] 태그 값 허용 목록 문서화 (예: `env` 값은 `prod`/`staging`/`dev`만)
- [ ] 조직/OU/폴더/컴파트먼트 수준의 상속 정책 적용
- [ ] IaC 모듈에 필수 태그 입력 강제
- [ ] AWS 비용 할당 태그 활성화 등 벤더별 비용 데이터 반영 요건 확인
- [ ] 기존 리소스의 누락 태그 보정 계획 (일괄 업데이트 스크립트)
- [ ] 월 1회 태그 규정 준수 리포트 생성
- [ ] Showback/Chargeback 리포트의 태그 기반 필드 확인

### 쇼백 vs 차지백 (Showback vs Chargeback)

비용을 조직 내부에 어떻게 배분할지 결정하는 모델입니다. [FinOps Foundation 공식 프레임워크](https://www.finops.org/framework/capabilities/allocation/)에서 정의합니다.

| 모델 | 설명 | 적합한 조직 |
| --- | --- | --- |
| **Showback** | 부서/팀별 사용 비용을 "보여주기만" 함. 실제 예산 이동 없음 | FinOps 초기 도입, 비용 인식 확산 단계 |
| **Chargeback** | 부서별 사용 비용을 실제 예산에서 차감 | 성숙한 조직, 부서별 P&L 있는 경우 |

### 구현을 위한 전제조건

Showback/Chargeback을 하려면 비용을 정확히 귀속시킬 수 있어야 합니다.

- **태그/라벨 표준화** — 모든 리소스에 `cost-center`, `project`, `owner`, `env` 태그 적용
- **계정/구독/프로젝트 분리** — 부서별 분리는 태그보다 확실한 비용 경계 ([계정과 조직 구조](../../about-cloud/accounts-and-organizations/) 참고)
- **공유 비용 배분 정책** — 네트워크, 보안 서비스 같은 공통 비용을 어떻게 나눌지 정의

### FOCUS 스펙

[FOCUS(FinOps Open Cost and Usage Specification)](https://focus.finops.org/)는 FinOps Foundation에서 주도하는 멀티클라우드 비용 데이터 표준화 스펙입니다. 벤더별로 다른 비용 데이터 형식을 하나의 스키마로 통합하여 멀티클라우드 환경에서 일관된 비용 분석을 가능하게 합니다.

[FOCUS 1.5는 2026년 12월 3일 비준](https://focus.finops.org/what-is-focus/)되었습니다. 주요 변경 사항은 다음과 같습니다.
- SKU Price 데이터셋(Preview)은 적용 전 정가와 협상 가격을 확인하는 데 사용합니다.
- `SkuPriceDetails`의 속성으로 모델·토큰 방향·프롬프트 캐싱에 따른 가격을 비교합니다.
- `PrincipalId`, `CredentialId`, `RequesterDetails`로 요청 주체를 식별합니다.

컬럼 정의와 벤더별 export 지원 범위는 [FOCUS 스펙](https://focus.finops.org/docs/specification/v1-5/)과 각 CSP 내보내기 문서를 기준으로 확인하세요.

| 벤더 | FOCUS 지원 현황 |
| --- | --- |
| AWS | [Data Exports — FOCUS 1.2 with AWS columns](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-focus-1-2-aws-columns.html) (CUR 2.0과는 별도 내보내기) |
| Azure | [Cost Management FOCUS export](https://learn.microsoft.com/en-us/azure/cost-management-billing/dataset-schema/cost-usage-details-focus) (1.0 및 1.2 Preview) |
| Google Cloud | [BigQuery FOCUS 비용 내보내기](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables/focus-export) (Preview, 읽기 전용 연결 데이터셋) |
| OCI | [Cost Report (FOCUS 지원)](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costusagereportsoverview.htm) |

---

## Optimize — 최적화

### 자주 보는 비용 최적화 항목

- **컴퓨팅 사이징** — CPU/메모리 사용률이 낮은 VM을 축소하거나 종료합니다.
- **스케줄링** — 개발/테스트 환경은 업무 시간 외 자동 중지합니다.
- **스토리지 수명주기** — 오래된 로그와 백업은 저렴한 스토리지 클래스로 이동합니다.
- **이그레스 비용** — 리전 간, 클라우드 간 데이터 전송 경로를 점검합니다.
- **VPC 네트워킹 비용** — NAT Gateway, 크로스 AZ 트래픽 등 숨겨진 비용을 점검합니다.
- **약정 할인** — 안정적으로 사용하는 베이스라인 워크로드에 예약/약정을 적용합니다.

:::caution
비용 최적화는 보안, 가용성, 성능을 훼손하지 않는 범위에서 진행해야 합니다. 특히 백업 보관 기간이나 DR 구성을 비용만 보고 줄이면 장애 시 더 큰 손실이 발생할 수 있습니다.
:::

### VPC 네트워킹 비용 함정

VPC 관련 비용은 숨겨져 있어 예상치 못한 청구가 발생하기 쉽습니다.

| 비용 항목 | 설명 | 대응 |
| --- | --- | --- |
| **NAT Gateway** | 시간당 요금 + GB당 처리 요금 | 지원 서비스의 VPC 엔드포인트로 NAT 우회 |
| **크로스 AZ 트래픽** | AZ 간 전송 요금은 서비스와 경로에 따라 다름 | 가용성 요건을 충족하는 범위에서 AZ-aware 라우팅 적용 |
| **VPC Endpoint vs 인터넷 경유** | S3 등 접근 시 NAT Gateway 경유하면 처리 비용 발생 | Gateway Endpoint(S3, DynamoDB)는 무료 |
| **Transit Gateway** | 시간당 + GB당 데이터 처리 비용 | VPC 피어링(데이터 전송만 과금)과 비교 검토 |

**벤더별 차이:**

- **AWS** — [NAT Gateway 요금](https://aws.amazon.com/vpc/pricing/)은 리전에 따라 다릅니다. AWS의 미국 동부(오하이오) 예시에서는 시간당 $0.045, 처리량 GB당 $0.045입니다.
- **Google Cloud** — [VM 간 전송 요금](https://cloud.google.com/vpc/network-pricing) 기준, 같은 존 내 내부 IP 전송은 무료이며 같은 리전의 다른 존으로 전송하면 $0.01/GiB가 적용됩니다. 경로에 따라 인터넷 전송 요금이 적용될 수 있습니다.
- **Azure** — [VNet 피어링](https://azure.microsoft.com/pricing/details/virtual-network/)은 인바운드와 아웃바운드 전송에 각각 요금을 부과합니다.

> 위 수치는 문서 작성 시점 기준이며 변동될 수 있습니다. 최신 가격은 각 벤더 공식 가격표를 확인하세요.

관련: [VPC와 서브넷](../../networking/vpc-subnet/)

### 약정 할인 전략

약정 할인율과 기간은 벤더, 상품, 사용 조건에 따라 달라집니다. 약정 사용률이 낮으면 절감 효과가 줄어듭니다.

### 약정 상품 유형

| 유형 | 특징 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- | --- |
| **인스턴스·용량 예약** | 요금 할인과 용량 확보 여부는 상품별로 다름 | Reserved Instances / On-Demand Capacity Reservations | Azure Reservations / On-demand Capacity Reservation | 리소스 기반 CUD / 온디맨드 예약 | Capacity Reservations (용량 확보) |
| **사용 금액 약정** | 일정 금액을 약정하며 적용 범위는 상품에 따라 다름 | Savings Plans | Azure savings plan for compute | Compute flexible CUD | Universal Credits (연간 크레딧) |
| **자동 할인** | 약정 없이 사용량에 따라 자동 할인 | — | — | SUD (Sustained Use Discount) | — |
| **스팟/Preemptible** | 중단 가능한 용량을 할인 요금으로 사용 | Spot Instances | Spot VMs | Spot VMs / Preemptible VMs | Preemptible Instances (온디맨드 대비 50% 할인) |

Google Cloud에서는 Google Cloud 콘솔에서 Compute Engine 온디맨드 예약을 생성할 때 예약 리소스 수량·유형에 맞는 [하드웨어 리소스 기반 CUD를 결합 구매·연결](https://docs.cloud.google.com/compute/docs/committed-use-discounts/purchase-commitments-with-reservations)할 수 있습니다(GA, 2026-11-25, [릴리스 노트](https://docs.cloud.google.com/compute/docs/release-notes)).

### 적용 전략

- **70/30 원칙** — 안정적 베이스라인 워크로드의 70%는 약정, 30%는 온디맨드로 유연성 확보
- **단계적 약정** — 처음부터 3년 약정 대신 1년부터 시작하여 사용 패턴 검증
- **Spot 활용** — 중단에 강한 워크로드(배치, CI, 개발 환경)는 Spot으로 이동
- **주기적 재평가** — 분기마다 약정 활용률 확인

:::note
**약정은 확정 사용량에 대한 재무적 선택입니다.** 사용량이 확실한 워크로드에만 적용하세요. 사용량보다 크게 약정하면 할인은 받지만 유연성을 잃습니다.
:::

## Operate — 운영

### 비용 이상 탐지

사람이 계속 모니터링하지 않고 머신러닝으로 비정상 비용 증가를 자동 탐지하는 기능입니다.

| 벤더 | 서비스 |
| --- | --- |
| AWS | [AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html) · [Prioritize timeliness](https://docs.aws.amazon.com/cost-management/latest/userguide/cost-data-delivery.html) (일반 고객의 비용 95%가 사용 후 24시간 내 탐지 서비스에 표시되며, CUR·FOCUS 내보내기는 14시간 기준) |
| Azure | [Microsoft Cost Management — Anomaly Detection](https://learn.microsoft.com/azure/cost-management-billing/understand/analyze-unexpected-charges) |
| Google Cloud | [Cloud Billing Cost Anomaly Detection](https://docs.cloud.google.com/billing/docs/how-to/manage-anomalies) |
| OCI | [OCI Cost Anomaly Detection](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costanomalydetectionoverview.htm) |

### 탐지 시 확인할 것

- 의도된 트래픽 증가인가 (마케팅, 이벤트)
- 실수로 남겨진 리소스 (테스트용 대형 인스턴스, 미사용 NAT Gateway)
- 자동 스케일링 이상 (이벤트 이후에도 축소 안 됨)
- 보안 사고로 인한 악성 사용 (크립토 마이닝, 외부 공격)

## 자주 하는 실수

- **태그 없이 리소스 생성** — 계정이나 프로젝트를 여러 팀이 공유하면 팀·서비스별 비용 배분이 어려워집니다.
- **예산 알림 미설정** — 지출이 임계값을 넘었을 때 대응할 기회를 놓칠 수 있습니다.
- **약정 과대 구매** — 사용 패턴을 충분히 분석하지 않고 큰 약정을 구매하면, 미사용분이 낭비되고 유연성을 잃습니다.

## 체크리스트

- [ ] 모든 리소스에 태그 정책(env, owner, cost-center)을 적용하고 있는가
- [ ] 예산 알림(임계값 50%, 80%, 100%)을 설정했는가
- [ ] 월간 비용 리뷰를 정기적으로 수행하고 있는가
- [ ] 미사용 리소스(중지된 VM, 미연결 디스크, 빈 로드밸런서)를 정리하고 있는가

## 참고하기

### 프레임워크

- [FinOps Foundation](https://www.finops.org/)
- [FOCUS 스펙](https://focus.finops.org/)

### AWS

- [AWS Cost Management 문서](https://docs.aws.amazon.com/cost-management/latest/userguide/what-is-costmanagement.html)
- [AWS Ops Agent for FinOps 문서 (Preview)](https://docs.aws.amazon.com/finops-agent/latest/userguide/what-is.html)
- [AWS Billing and Cost Management Data Hub 발표 (Preview)](https://aws.amazon.com/about-aws/whats-new/2026/11/data-hub-billing-cost-management-preview/)

### Azure

- [Microsoft Cost Management 문서](https://learn.microsoft.com/en-us/azure/cost-management-billing/)
- [Microsoft Foundry 비용 제어 개요 (Public Preview)](https://learn.microsoft.com/azure/foundry/concepts/cost-controls)

### Google Cloud

- [Cloud Billing 문서](https://docs.cloud.google.com/billing/docs)
- [Compute Engine 예약 생성 시 약정 결합 구매](https://docs.cloud.google.com/compute/docs/committed-use-discounts/purchase-commitments-with-reservations)

### OCI

- [OCI Billing 문서](https://docs.oracle.com/en-us/iaas/Content/Billing/home.htm)
