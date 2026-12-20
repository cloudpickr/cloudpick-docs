---
title: "기술 지원과 어드바이저"
description: "CSP 기술 지원 플랜, MSP 파트너 역할, 어드바이저 서비스, 응답 시간 SLA를 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

클라우드 운영 중 장애, 아키텍처 문의, 비용 최적화 조언이 필요할 때 벤더의 기술 지원을 받을 수 있습니다. 지원은 크게 **CSP(클라우드 벤더) 직접 지원**과 **MSP(파트너) 지원** 두 가지 경로가 있습니다.

## CSP 지원 플랜

각 벤더 모두 무료 기본 지원 외에 유료 플랜을 제공하며, 플랜에 따라 응답 시간, 지원 범위, 전담 인력(TAM) 배정이 달라집니다.

| 벤더 | 플랜 체계 | 비고 |
| --- | --- | --- |
| AWS | Basic → Business Support+ → Enterprise Support → Unified Operations | [기존 Developer·Business·Enterprise On-Ramp은 2027년 1월 1일 지원 종료](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html) |
| Azure | Basic → Developer → Standard → Professional Direct → Unified Enterprise | Unified Enterprise는 Microsoft 365·Dynamics 365 포함 |
| Google Cloud | Basic → Standard → Enhanced → Premium | |
| OCI | Free Tier(커뮤니티) → 유료 계정(Oracle Cloud Support 포함) | 전담 지원은 Customer Success Services 별도 계약 |

프로덕션 워크로드를 운영한다면 유료 플랜 가입을 권장합니다. 장애 발생 시 응답 시간이 크게 달라지며, 아키텍처 리뷰나 비용 최적화 조언도 받을 수 있습니다.

### TAM (Technical Account Manager)

상위 플랜에서는 전담 기술 계정 관리자(TAM)가 배정됩니다. TAM은 단순 장애 대응이 아니라, 조직의 클라우드 운영 전반을 지속적으로 지원하는 역할입니다.

**TAM이 하는 일:**

- 정기적인 아키텍처 리뷰 및 개선 권고
- 비용 최적화 분석 및 약정 전략 조언
- 장애 발생 시 내부 에스컬레이션 및 우선 대응
- 벤더 내부 로드맵 공유 및 신규 서비스 도입 지원
- 운영 성숙도 평가 및 Well-Architected 리뷰

| 벤더 | TAM 배정 플랜 | 명칭 |
| --- | --- | --- |
| AWS | Enterprise Support / Unified Operations | Technical Account Manager |
| Azure | Unified Enterprise | Customer Success Account Manager (CSAM) |
| Google Cloud | Premium | Technical Account Manager |
| OCI | Customer Success Services (별도 계약) | Technical Account Manager (TAM) |

:::note
TAM은 벤더 내부 조직과의 연결 통로 역할을 합니다. 대규모 도입이나 규제 시장 진입 시 TAM이 있으면 벤더 내부 리소스(보안 팀, 규정 준수 팀, 서비스 팀)에 빠르게 접근할 수 있습니다.
:::

### 응답 시간 SLA

유료 플랜의 가장 큰 차이는 장애 발생 시 응답 시간입니다.

| 심각도 | 설명 | AWS Enterprise Support | Azure Professional Direct | Google Cloud Enhanced | OCI Cloud Support (유료 계정 포함) |
| --- | --- | --- | --- | --- | --- |
| **심각 (Critical)** | 프로덕션 중단 | < 15분 (비즈니스 크리티컬) / < 1시간 (프로덕션) | < 1시간 (Sev A) | 1시간 이내 (P1) | 15분 이내 (Sev 1, 24x7) |
| **긴급 (Urgent)** | 프로덕션 일부 영향 | < 4시간 | < 2시간 (Sev B) | 4시간 이내 (P2) | 2시간 이내 (Sev 2, 영업시간) |
| **일반 (Normal)** | 비프로덕션 영향 | < 12시간 | < 4영업시간 (Sev C) | 8시간 이내 (P3) | 3시간 이내 (Sev 3, 영업시간) |
| **문의 (Low)** | 일반 질문 | < 24시간 | — (3단계 체계) | 8시간 이내 (P4) | 8시간 이내 (Sev 4, 영업시간) |

:::note
표의 값은 벤더 공식 초기 응답 목표(합리적 노력 기준 포함)이며 플랜·계약에 따라 달라질 수 있습니다. 최상위 플랜에서는 더 빠른 응답을 제공합니다(예: AWS Unified Operations < 5분, Azure Unified Enterprise Sev 1 < 15분, Google Cloud Premium P1 15분).
:::

## 어드바이저 / 권장 사항 서비스

각 벤더는 자동으로 환경을 분석하여 비용 절감, 보안 강화, 성능 개선을 권장하는 서비스를 제공합니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | Trusted Advisor | 비용 최적화, 성능, 보안, 내결함성, 서비스 한도, 운영 우수성 검사. 전체 검사는 Business Support+ 이상 |
| Azure | Azure Advisor | 비용, 보안, 안정성, 운영 우수성, 성능 권장 사항. 모든 플랜에서 이용 가능 |
| Google Cloud | Recommender / Active Assist | 비용, 보안, 성능, 안정성, 관리 효율성, 지속 가능성 권장 사항. 대부분 무료 이용 가능(일부 프리미엄 기능·BigQuery 내보내기는 별도 조건) |
| OCI | Cloud Advisor | 비용 최적화, 보안, 성능, 고가용성 권장 사항. 모든 테넌시에서 이용 가능 |

이 서비스들은 정기적으로 확인하고 권장 사항을 적용하면 비용과 보안 모두 개선할 수 있습니다.

:::caution
일부 권장 사항은 유료 지원 플랜에서만 전체가 노출됩니다. 예: AWS Trusted Advisor는 Basic 플랜에서 핵심 검사만 제공하고, 전체 검사(비용 최적화 등)는 Business Support+ 이상에서 활성화됩니다.
:::

## MSP (Managed Service Provider) 파트너

### CSP와 MSP의 역할 차이

| 항목 | CSP (벤더 직접) | MSP (파트너) |
| --- | --- | --- |
| **역할** | 인프라 제공 + 기술 지원 | 고객 환경 운영 대행 + 컨설팅 |
| **지원 범위** | 벤더 서비스에 한정 | 아키텍처 설계, 운영, 비용 최적화, 마이그레이션 등 포괄 |
| **비용** | 지원 플랜 요금 (사용량 비례) | 아래 참조 |

### MSP 비용 구조

MSP는 일반적으로 **클라우드 사용료에 대한 추가 마진을 받지 않습니다**. CSP가 파트너에게 리셀 할인(Base Discount)을 제공하고, MSP는 이 할인분을 수익으로 가져가는 구조입니다. 따라서 고객 입장에서는 MSP를 통해 결제해도 CSP 직접 결제와 동일하거나 유사한 가격입니다.

추가 비용이 발생하는 경우:

- **관리형 운영 서비스** — 24/7 모니터링, 장애 대응, 패치 관리 등 운영 대행
- **컨설팅** — 아키텍처 설계, 마이그레이션 계획, 비용 최적화 프로젝트
- **보안 관제** — SOC 운영, 침해 대응

### MSP를 통해 추가로 할 수 있는 것

- 멀티클라우드 통합 관리 (AWS + Azure 등을 하나의 창구로)
- 현지 인보이스·통화 결제
- 비용 리포트, FinOps 컨설팅
- 국가별 인증·규제 대응 지원 (국가 가이드 참고)

## 커뮤니티 지원

유료 플랜 없이도 커뮤니티를 통해 기술 질문에 대한 답변을 받을 수 있습니다. 다른 사용자나 벤더 직원이 답변하며, 일반적인 사용법이나 트러블슈팅에 유용합니다. 다만 응답 시간이 보장되지 않으므로 프로덕션 장애 대응에는 적합하지 않습니다.

| 벤더 | 커뮤니티 | 비고 |
| --- | --- | --- |
| AWS | [re:Post](https://repost.aws/) | Q&A 커뮤니티. 유료 지원 플랜 가입 시 우선 응답·지원 케이스 연계 |
| AWS | [re:Post Knowledge Center](https://repost.aws/knowledge-center) | 자주 묻는 질문 모음 |
| Azure | [Microsoft Q&A](https://learn.microsoft.com/answers/) | 제품별 Q&A |
| Azure | [Tech Community](https://techcommunity.microsoft.com/) | 블로그, 포럼, 이벤트 |
| Google Cloud | [Google Developer Forums (Google Cloud)](https://discuss.google.dev/) | 공식 개발자 토론 포럼 |
| Google Cloud | [Stack Overflow (google-cloud 태그)](https://stackoverflow.com/questions/tagged/google-cloud-platform) | 개발 관련 Q&A |
| OCI | [Cloud Customer Connect](https://community.oracle.com/customerconnect/) | Oracle 공식 커뮤니티 포럼 |

:::note
위 목록은 대표적인 커뮤니티만 선별한 것입니다. 이 외에도 벤더별·주제별·지역별 커뮤니티가 다수 존재합니다.
:::

## 자주 하는 실수

- **"무료 플랜으로도 장애 대응이 된다"** — Basic 플랜은 응답 시간 SLA가 없습니다. 프로덕션 장애 시 수일간 대기할 수 있습니다.
- **"지원 플랜만 있으면 모든 문제를 해결해 준다"** — CSP 지원은 자사 서비스 범위에 한정됩니다. 아키텍처 설계나 운영 대행은 MSP 영역입니다.
- **"커뮤니티 답변을 프로덕션 장애 대응에 쓸 수 있다"** — 커뮤니티는 응답 시간이 보장되지 않습니다. 프로덕션에는 유료 지원 플랜이 필요합니다.

## 체크리스트

- [ ] 프로덕션 워크로드의 장애 심각도별 목표 응답 시간을 정의하고, 이에 맞는 지원 플랜을 선택했는가?
- [ ] 어드바이저 서비스(Trusted Advisor, Azure Advisor 등)의 권장 사항을 정기적으로 확인하는 프로세스가 있는가?
- [ ] MSP 필요 여부(운영 대행, 멀티클라우드 통합 관리, 현지 통화 결제 등)를 검토했는가?

## 관련 문서

- [Well-Architected Framework](../../about-cloud/well-architected/) — 운영 우수성·신뢰성 기둥과 지원 체계
- [클라우드 시작하기](../../about-cloud/getting-started/) — 도입 초기에 확인할 운영 준비
- [FinOps](../../governance/finops/) — 지원 플랜·MSP 비용을 비용 거버넌스에 포함
- [모니터링](../../devops/monitoring/) — 장애 대응과 지원 에스컬레이션 연계

## 참고하기

### AWS

- [AWS Support 플랜](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html)
- [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [AWS 파트너 프로그램](https://aws.amazon.com/partners/)

### Azure

- [Azure 지원 플랜](https://azure.microsoft.com/support/plans/)
- [Azure Advisor](https://learn.microsoft.com/azure/advisor/)
- [Azure 파트너](https://partner.microsoft.com/)

### Google Cloud

- [Google Cloud 지원](https://docs.cloud.google.com/support/docs)
- [Recommender](https://docs.cloud.google.com/recommender/docs)
- [Google Cloud 파트너](https://cloud.google.com/find-a-partner/)

### OCI

- [OCI Support](https://www.oracle.com/support/)
- [OCI Cloud Advisor](https://docs.oracle.com/en-us/iaas/Content/CloudAdvisor/Concepts/cloudadvisoroverview.htm)
- [OCI 파트너](https://www.oracle.com/partner/)
