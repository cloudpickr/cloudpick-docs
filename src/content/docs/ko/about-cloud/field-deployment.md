---
title: "현장 배포 (Field Deployment)"
description: "현장 배포 엔지니어(FDE)의 역할, 필요 역량, 그리고 멀티클라우드 환경에서의 실무 지식을 정리합니다."
---

> 문서 기준: 2026년 9월

현장 배포 엔지니어(Forward Deployment Engineer, FDE)는 고객 환경에 직접 임베드되어 제품을 프로덕션에 안착시키는 역할입니다. 설계나 자문이 아닌, 실제 프로덕션 코드를 작성하고 소유합니다.

이 문서는 FDE가 멀티클라우드 환경에서 알아야 할 핵심 지식을 정리합니다. CloudPick의 기존 문서를 FDE 관점에서 큐레이션하고, FDE 특화 맥락을 보충합니다.

:::note
"FDE"라는 타이틀은 조직마다 다를 수 있습니다(Deployment Engineer, Field Engineer, Implementation Engineer 등). 이 문서는 타이틀이 아닌 **역할** — 고객 현장에서 프로덕션 코드를 소유하며 제품을 딜리버리하는 엔지니어 — 을 기준으로 합니다.
:::

---

## 역할과 확산

Palantir는 Forward Deployed Software Engineer(Delta)의 초점을 "한 고객, 여러 역량"으로 설명합니다. Delta의 업무에는 파트너 미션에 맞는 솔루션 구축, 실제로 동작하는 AI 시스템 설계, 새로 발견한 문제를 핵심 플랫폼에 반영하는 일이 포함됩니다.

2026년 OpenAI와 AWS는 고객 조직 안에 FDE를 임베드해 프로덕션 AI 시스템을 배포하는 조직을 공식 발표했습니다.

### 2026년 주요 이벤트

| 시기 | 이벤트 | 규모 |
| --- | --- | --- |
| 2026년 5월 4일 | Anthropic이 Blackstone, Hellman & Friedman, Goldman Sachs와 AI 서비스 회사 설립을 발표. 7월 15일 공식 명칭은 Ode with Anthropic | 공식 발표에 투자 규모 없음 |
| 2026년 5월 11일 | OpenAI Deployment Company 출범. 파트너십은 TPG가 주도 | 초기 투자 40억 달러 초과 |
| 2026년 6월 30일 | AWS Forward Deployed Engineering 조직 발표 | 10억 달러 투자 |
| 2026년 11월 17일 | AWS FDE가 15개국으로 확대 | 상용·공공 부문 고객 |

---

## FDE vs Solutions Architect

FDE와 SA(Solutions Architect)는 모두 고객과 기술을 연결하지만, 핵심 차이는 **코드 소유권**과 **임베드 깊이**에 있습니다.

| 기준 | Solutions Architect (SA) | Forward Deployment Engineer (FDE) |
| --- | --- | --- |
| **주 활동 시점** | 프리세일 – 초기 구현 | 포스트세일 – 프로덕션 운영 |
| **핵심 업무** | 아키텍처 설계, 기술 검증, PoC | 프로덕션 코드 작성, 통합, 라이브 운영 |
| **코드 소유** | 낮음 (PoC/데모 수준) | 높음 (프로덕션 코드 직접 소유) |
| **고객 관계** | 자문형 (Advisory) | 임베드형 (Embedded) |
| **산출물** | 아키텍처 다이어그램, 제안서, 통합 가이드 | 프로덕션 코드, 커스텀 통합, 배포 스크립트 |
| **성공 지표** | 세일즈 전환율, 플랫폼 채택률 | 배포 성공률, 시스템 안정성, TTV(Time-to-Value) |
| **보상 (2026 기준)** | $160K–$270K+ TC | $180K–$550K+ TC (프론티어 AI 랩 기준 $1M+) |

### 언제 누구를 채용하는가

- **SA**: 제품의 PMF가 명확하고, 기술적 이의가 딜 성사를 막을 때
- **FDE**: 제품이 강력하지만 고객 환경에서 작동시키려면 맞춤 코드가 필요할 때
- **SI**: 대규모 시스템 구축 프로젝트를 납기 내에 인력 투입으로 완수해야 할 때
- **둘 다**: 대형 엔터프라이즈 계약 — SA가 아키텍처를 설계하고, FDE가 실행

### FDE vs SI (시스템 통합사)

FDE와 SI(System Integrator)는 모두 고객 현장에서 코드를 작성하지만, **목적과 소유 구조**가 다릅니다.

| 기준 | FDE | SI (시스템 통합사) |
| --- | --- | --- |
| **소속** | 제품 회사 (모델사, SaaS 벤더) | 별도 컨설팅/SI 법인 |
| **목적** | 자사 제품을 고객 환경에 안착시키고, 제품 피드백을 본사에 환류 | SOW(작업 명세서) 범위의 시스템을 납기 내 구축·납품 |
| **코드 소유** | 제품 코어에 기여 가능. 재사용 가능한 패턴을 제품에 환류 | 고객 소유. 프로젝트 종료 후 유지보수 계약으로 전환 |
| **기간** | 제품이 안착할 때까지 (수주–수개월, 반복) | SOW 기간 (수개월–수년, 종료 명확) |
| **성공 지표** | 제품 채택률, TTV, 제품 개선에 기여 | 납기 준수, 인수 테스트 통과, 검수 |
| **인력 모델** | 소수 정예 (1–3명) | 대규모 투입 (수십–수백 명) |
| **플레이북** | 없음 (플레이북이 아직 없는 곳에서 일함) | 있음 (방법론, 산출물 템플릿) |
| **제품 피드백** | 핵심 역할 — 현장 문제를 제품 로드맵에 반영 | 제한적 — 벤더와 별도 조직 |

:::note
공공·금융 대형 프로젝트에서는 현지 SI가 전체 시스템을 구축하고, FDE는 자사 AI/SaaS 통합만 담당하는 **협업** 구조가 흔합니다. 국가별 SI·조달 구도는 [한국](../../korea/) · [미국](../../us/) · [EU](../../eu/) · [일본](../../japan/) · [싱가포르](../../singapore/) 가이드를 참고하세요.
:::

:::caution
2025-2026 시장에서 "FDE"로 표기된 공고 중 약 40%는 실질적으로 SE(Sales Engineer)나 PS(Professional Services)를 리브랜딩한 것으로 알려져 있습니다. 코드 소유권, 프로덕션 책임, 쿼터/OTE 유무로 구분할 수 있습니다.
:::

---

## FDE가 알아야 할 핵심 지식

### 1주차: 고객 환경 진입

고객 환경에 처음 들어갈 때 마주치는 현실입니다. 이 영역은 SA나 일반 SWE가 경험하지 않는, FDE 고유의 과제입니다.

| 과제 | 설명 | 관련 문서 |
| --- | --- | --- |
| 남의 계정에서 일하기 | 고객의 AWS/Azure/GCP 계정에서 최소 권한으로 작업 | [계정과 조직 구조](../../about-cloud/accounts-and-organizations/) |
| 협상된 IAM | 고객 보안팀과 조율한 제한된 접근 권한 | [IAM 개요](../../about-cloud/iam-overview/) |
| 망분리 환경 | 에어갭, 프록시 전용, 제한된 인터넷 접근 | [망분리와 네트워크 격리](../../security/network-isolation/) |
| 원격 접근 제약 | 고객별 VPN, 배스천 호스트, 제로 트러스트 접근 | [원격 접근 관리](../../devops/remote-access/) |
| 규정 준수 | 고객의 산업별 규제 (금융: PCI-DSS, 의료: HIPAA, 공공: FedRAMP) | [규정 준수](../../governance/compliance/) |

### 인프라와 클라우드

FDE는 고객 환경에 따라 어떤 클라우드든 다룰 수 있어야 합니다.

- [클라우드 시작하기](../../about-cloud/getting-started/) — 기본 개념
- [벤더 비교하기](../../about-cloud/compare-clouds/) — 같은 기능의 벤더별 차이
- [리전과 가용영역](../../about-cloud/regions-and-zones/) — 데이터 주권, 지연 시간
- [공동 책임 모델](../../about-cloud/shared-responsibility/) — 고객 환경에서 책임 경계

### 보안과 거버넌스

고객 보안팀은 FDE에게 가장 까다로운 이해관계자입니다.

- [IAM 심화](../../security/iam/) — 크로스 어카운트, 임시 자격 증명
- [시크릿 관리](../../security/secrets/) — 고객 환경의 시크릿 접근
- [데이터 보호](../../security/data-protection/) — 고객 데이터 취급
- [제로 트러스트](../../security/zero-trust/) — 현대 엔터프라이즈 접근 모델
- [랜딩존](../../governance/landing-zone/) — 고객의 클라우드 기반 구조 이해

### 구축과 운영

FDE가 프로덕션 코드를 소유한다면, 운영도 함께 알아야 합니다.

- [DevOps 시작하기](../../devops/getting-started/) — CI/CD, 자동화
- [모니터링](../../devops/monitoring/) → [관찰가능성](../../devops/observability/) — 고객 환경 디버깅
- [SLI/SLO](../../devops/slo/) — 성공 지표 정의
- [재해복구](../../governance/dr/) — 고객 환경 장애 대응
- [보안 사고 대응](../../security/incident-response/) — 사고 시 고객과의 협업

### 데이터와 통합

고객의 데이터를 이해하고 연결하는 것이 FDE 업무의 핵심입니다.

- [데이터베이스 운영](../../database/operations/) — 고객 DB 접근과 연동
- [데이터베이스 마이그레이션](../../database/migration/) — 데이터 이관

### AI/에이전트 배포

2025-2026년 FDE 수요 폭증의 직접 원인입니다.

- [AI 시작하기](../../ai/getting-started/) — AI 제품 이해
- [RAG 고급 패턴](../../ai/rag-patterns/) — 고객 데이터 기반 RAG 구축
- [AI 에이전트](../../ai/agents/) — 에이전틱 워크플로우 배포
- [LLMOps](../../ai/llmops/) — 평가, 비용, 운영, **에이전트 관측**
- [AI 보안](../../security/ai-security/) — 가드레일, 프롬프트 인젝션 방어

---

## FDE의 기술 스택

고객 환경은 모두 다르지만, FDE가 공통적으로 다루는 도구입니다.

| 카테고리 | 도구 |
| --- | --- |
| 언어 | Python, TypeScript, SQL, Go/Java, Bash |
| 백엔드 | FastAPI, NestJS, Spring Boot |
| 프론트엔드 | React, Next.js (운영 대시보드, 고객 포탈) |
| 데이터 | PostgreSQL, Spark, dbt, Airflow, Kafka |
| 클라우드 | AWS, Azure, GCP (EC2, K8s, Lambda, S3 등) |
| 컨테이너 | Docker, Kubernetes, Helm |
| IaC | Terraform, Pulumi, CloudFormation |
| CI/CD | GitHub Actions, GitLab CI, Argo CD |
| 관측 | Datadog, Grafana, Prometheus, Sentry |
| AI/에이전트 | LangGraph, CrewAI, Semantic Kernel, 벡터DB |

---

## 에이전틱 딜리버리로의 전환

2026년 기준, FDE의 업무 방식이 변하고 있습니다.

**이전**: 현장에서 직접 글루코드 작성, 수동 통합, 수 주–수 개월 소요

**현재**: 소규모 인간 팀 + AI 에이전트 조합
- 에이전트가 스캐폴딩, 평가(eval), 장기 워크플로우 수행
- 인간(FDE)은 디스커버리, 거버넌스, 고라이브(go-live) 판단에 집중
- AWS AI-Driven Development Lifecycle이 이 패턴을 공식화

에이전트 아키텍처 패턴과 배포·운영의 구체적 고려사항(도구 권한, 가드레일, Human-in-the-Loop)은 [AI 에이전트](../../ai/agents/)에서 더 자세히 다룹니다.

**바뀌지 않는 것**: 고객 환경의 모호성 해결, 이해관계자 설득, 프로덕션 소유권 — 이것들은 자동화되지 않습니다.

---

## 커리어 관점

| 경로 | 설명 |
| --- | --- |
| IC 트랙 | FDE → Senior → Staff/Principal FDE |
| 제품 전환 | 현장 피드백 → PM/TPM (제품 갭을 가장 잘 아는 사람) |
| GTM 리더십 | 기술 영업/배포 조직 리드 |
| 창업 | Palantir FDE 출신 창업자 다수 — 고객 문제를 가장 깊이 아는 위치 |

---

## 참고하기

- [Palantir Forward Deployed Engineering 모델](https://fde.academy/blog/how-palantir-invented-the-forward-deployed-engineer-model)
- [Pragmatic Engineer: Forward Deployed Engineers](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
- [FDE vs Solutions Architect (2026)](https://fde.academy/blog/forward-deployed-engineer-vs-solutions-architect)
- [Forbes: AI Giants Bet Billions On FDE (2026)](https://www.forbes.com/sites/janakirammsv/2026/05/28/ai-giants-bet-billions-on-the-most-expensive-job-in-enterprise/)
- [AWS Forward Deployed Engineering 발표](https://www.aboutamazon.com/news/aws/aws-1-billion-forward-deployed-ai-engineers)
