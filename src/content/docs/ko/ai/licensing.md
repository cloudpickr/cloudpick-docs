---
title: "LLM 라이선스와 비용 관리"
description: "FM 제공사별 라이선스 티어(Seat/API), 3P 예약 용량, 비용 관리 도구와 패턴을 정리합니다."
---

> 문서 기준: 2026년 12월

## Seat 플랜 vs API 티어

:::note[선행 지식 및 연결 문서]
파운데이션 모델과 플랫폼 기본은 [AI 시작하기](../../ai/getting-started/), 동일 FM을 어디서 소비할지(1P 직접 vs 3P 클라우드 경유)는 [LLM 채널 선택 가이드](../../ai/1p-vs-3p/)를 먼저 참고하세요. 이 문서는 FM 라이선스 등급과 비용 관리에 초점을 둡니다.
:::

Seat(석 단위)과 API(토큰 단위)는 별개의 과금 체계입니다. 대부분의 엔터프라이즈는 둘을 병행합니다.

### OpenAI — Seat 기반

| 플랜 | 가격 | 대상 | Business와의 차이 |
| --- | --- | --- | --- |
| **Business** (구 Team) — Standard 석 | $25/석/월 (연납 $20) | 1–200석 | — |
| **Business** — Premium 석 | $125/석/월 (연납 $100) | 고사용량 사용자 | Standard보다 많은 사용량, 5시간 사용 제한 없음. 한 워크스페이스에서 석 유형 혼합 가능 |
| **Enterprise** | 맞춤 가격 (영업 문의) | 대규모 조직 | SCIM, RBAC, EKM, Compliance API, 데이터 레지던시, SLA |

**Business → Enterprise 업그레이드 시점:**
- 200석 초과, 또는 SCIM·RBAC·EKM·데이터 레지던시가 필요할 때
- HIPAA 대상 데이터 처리: ChatGPT for Enterprise with Regulated Workspace와 BAA가 필요하며, Business에는 BAA가 없습니다
- 조직 전체 거버넌스 (역할 기반 접근 제어)

### OpenAI — API 티어

API 사용 티어는 누적 크레딧 구매액에 따라 자동 승급됩니다. ([공식 Rate Limits 문서](https://developers.openai.com/api/docs/guides/rate-limits))

| 티어 | 조건 | 월 사용 상한 | RPM/TPM 수준 |
| --- | --- | --- | --- |
| Free | 허용 지역 | $100/월 | 낮음 |
| Build | $5 크레딧 구매 | $500/월 | 중간 |
| Launch | $100 크레딧 구매 | $5,000/월 | 높음 |
| Grow | $500 크레딧 구매 | $200,000/월 | 최대 |

:::note
모델별 정확한 RPM/TPM 한도는 Rate Limits 문서가 안내하는 Settings > Organization > Limits에서 확인하세요.
:::

### Anthropic — Seat 기반

| 플랜 | 가격 | 대상 | Team과의 차이 |
| --- | --- | --- | --- |
| **Team Standard** | $25/석/월, 연납 $20 ([공식 가격](https://claude.com/pricing)) | 소규모 팀 (2–150석) | — |
| **Team Premium** | $125/석/월, 연납 $100 ([공식 가격](https://claude.com/pricing)) | 고사용량 팀 | Standard 대비 5배 사용량 |
| **Enterprise** | $20/석/월 연납, 최소 20석, API 사용량 별도 ([공식 안내](https://claude.com/pricing)) | 대규모 조직 | SCIM, 감사 로그, Compliance API, 대상 조직의 CMEK, HIPAA-ready, 조직별 지출 한도 |

**Team → Enterprise 업그레이드 시점:**
- HIPAA-ready 제품이 필요할 때
- SCIM 기반 사용자 프로비저닝
- 감사 로그 + Compliance API
- 암호화 키 직접 관리(CMEK)

### Anthropic — API 티어

| 티어 | 수준 | 비고 |
| --- | --- | --- |
| **Start** | 입문 | 월 지출 상한 $500 |
| **Build** | 개발/테스트 | 월 지출 상한 $1,000 |
| **Scale** | 프로덕션 | 월 지출 상한 $200,000. 초과는 영업 문의, Custom 티어는 월 상한 없음 |

공식 Rate Limits: [platform.claude.com/docs/en/api/rate-limits](https://platform.claude.com/docs/en/api/rate-limits)

---

## 3P 채널 예약 용량

| 벤더 | 방식 | 적합 시점 |
| --- | --- | --- |
| **Azure PTU** (Provisioned Throughput Unit) | 시간당 과금 또는 1개월·1년 예약, 처리량 보장 | 안정 트래픽과 처리량 보장이 필요할 때 |
| **Bedrock Provisioned Throughput** | 모델 유닛 예약 (무약정, 1개월, 6개월) | 대량 안정 워크로드의 처리량 확보 |
| **Bedrock On-demand** | 토큰당 과금, 예약 없음 | 버스트/실험/불규칙 워크로드 |

:::note
예약 용량(PTU, Provisioned)은 사용하지 않아도 비용이 발생합니다. Gemini platform Provisioned Throughput은 1주·1개월·3개월·1년 약정입니다. OCI Generative AI의 dedicated 모드는 Dedicated AI Cluster를 씁니다. 정확한 가격과 손익분기점은 벤더 공식 페이지를 확인하세요.
:::

---

## 비용 및 사용량 관리

### 채널별 관리 도구

| 채널 | 비용 추적 | 예산/알림 | 팀별 할당 |
| --- | --- | --- | --- |
| **OpenAI** | Analytics Usage | 조직·프로젝트·API 키별 월간 지출 한도 | Projects + API Keys |
| **Anthropic** | Claude Console Usage·Cost | 워크스페이스 월간 지출 한도 | Workspaces |
| **Azure Foundry** | Microsoft Cost Management | Azure Budgets + 알림 | `project` 태그 (Azure 판매 모델, Preview) |
| **Bedrock** | AWS Cost Explorer + CUR 2.0 | AWS Budgets + Cost Anomaly Detection | 애플리케이션 추론 프로파일(InvokeModel·Converse) + 비용 할당 태그 |

### 엔터프라이즈 비용 관리 패턴

| 패턴 | 설명 |
| --- | --- |
| **Showback** | 팀별 사용량을 가시화하되 실제 청구는 하지 않음. 인식 개선 목적 |
| **Chargeback** | 팀 예산에서 실제 차감. 에이전트 비용 폭주 방지에 효과적 |
| **모델 라우팅** | 단순 작업은 경량 모델, 복잡한 작업만 프론티어 모델로 분기 |
| **토큰 예산** | 프로젝트/팀/사용자별 일/월 토큰 상한 |
| **AI 게이트웨이** | LiteLLM 가상 키와 Portkey Model Catalog로 예산·모델 접근을 제어 |

:::note
위 표는 조직 차원의 **과금 모델·조달 거버넌스**(누가 얼마를 쓰는지, 어떻게 배분·청구하는지)에 초점을 둡니다. 프로덕션 런타임에서 요청 단위로 예산을 강제하고(Budget Guardrail) 모델 장애 시 전환하는(Fallback) 운영 통제는 [LLMOps](../../ai/llmops/)를, 모델별 추론 단가 절감(프롬프트 캐싱·배치·모델 라우팅)은 [AI 플랫폼과 모델 비교 — 추론 비용 최적화](../../ai/ai-ml/#추론-비용-최적화)를 참고하세요.
:::

---

## 관련 문서

- [LLM 채널 선택 가이드](../../ai/1p-vs-3p/) — 채널 패턴, Seat vs API 선택
- [AI 플랫폼과 모델 비교](../../ai/ai-ml/) — 모델 카탈로그, 추론 비용 최적화
- [LLMOps](../../ai/llmops/) — 런타임 비용 운영(Budget Guardrail, Fallback, 요청당 비용)
- [FinOps](../../governance/finops/) — 클라우드 비용 거버넌스 전반
- [에이전트 도입 가이드](../../ai/agent-adoption/) — 에이전트 비용 관리

## 참고하기

Seat/API 가격·최소 좌석·티어 한도는 수시로 바뀝니다. 아래 공식 페이지를 기준으로 확인하세요.

### 모델 제공사

- [OpenAI Business/Enterprise 가격](https://openai.com/business/pricing/)
- [OpenAI API 가격](https://openai.com/business/pricing/#api)
- [Anthropic (Claude) 플랜](https://claude.com/pricing)
- [Anthropic API 가격](https://platform.claude.com/docs/en/about-claude/pricing)
- [Upstage Console](https://console.upstage.ai/)

### 클라우드 채널

- [Amazon Bedrock 가격](https://aws.amazon.com/bedrock/pricing/)
- [Azure OpenAI 가격](https://azure.microsoft.com/en-us/pricing/details/azure-openai/)
- [Gemini platform 가격](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)
- [OCI Enterprise AI 비용 추정](https://www.oracle.com/artificial-intelligence/enterprise-ai/cost-estimator/)
