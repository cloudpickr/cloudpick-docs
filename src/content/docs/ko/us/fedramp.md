---
title: "FedRAMP"
description: "미국 연방기관 클라우드 조달을 위한 보안 인가 제도 FedRAMP의 개요, 2026년 FedRAMP 20x 개편 현황, 격리 리전, CMMC·DoD SRG를 정리합니다."
---

> 문서 기준: 2026년 9월

## 개요

:::note[선행 지식 및 연결 문서]
미국 클라우드 규제 전반은 [미국 가이드](../../us/), 공동 책임 모델·규정 준수 일반 원칙은 [규정 준수](../../governance/compliance/)를 먼저 참고하세요. 이 문서는 미국 연방기관 클라우드 조달 인가 제도인 FedRAMP에 초점을 둡니다.
:::

FedRAMP(Federal Risk and Authorization Management Program)는 미국 연방기관이 클라우드 서비스를 조달할 때 보안성을 검증하는 정부 전체 공통 인가 제도입니다. GSA(연방조달청) 산하 FedRAMP PMO가 운영하며, NIST SP 800-53 통제 체계를 기반으로 클라우드 서비스 제공자(CSP)의 보안 통제를 평가·인가합니다. 핵심 취지는 "한 번 인가받아 여러 기관에서 재사용"(Do Once, Use Many Times)으로, 개별 기관이 각자 보안 심사를 반복하지 않고 FedRAMP 인가를 받은 서비스를 재사용할 수 있게 하는 것입니다.

FedRAMP는 법적으로 민간 기업에 의무 사항은 아니지만, 연방기관에 SaaS/PaaS/IaaS를 납품하려는 사실상 모든 클라우드 서비스 제공자에게는 필수적인 진입 요건입니다.

## Moderate/High 기준 (전통 체계)

FedRAMP는 FIPS 199 영향도 분류를 바탕으로 데이터의 기밀성·무결성·가용성 손상 시 피해 규모에 따라 보안 통제 수준을 구분해 왔습니다.

| 구분 | 대상 | 특징 |
| --- | --- | --- |
| **Low** | 손상 시 영향이 제한적인 공개 정보 시스템 | 통제 수 최소 |
| **Moderate** | 대부분의 연방기관 업무 시스템, CUI(통제 미분류 정보) 포함 | 상용 SaaS/PaaS의 표준 목표 기준 |
| **High** | 법 집행, 응급 서비스, 금융 시스템 등 손상 시 심각한 영향 | 인가 난도·비용이 가장 높음 |

상용 클라우드 서비스 대부분은 Moderate 기준으로 인가를 받으며, High 기준은 국토안보부·법무부 등 민감도가 높은 기관 시스템에 주로 요구됩니다.

## 2026년 FedRAMP 20x 개편 현황 (fedramp.gov 공식 기준)

:::caution
FedRAMP 20x는 2027년 1월 1일 현재도 진행 중인 개편으로, 정보가 빠르게 바뀝니다. 아래는 [fedramp.gov](https://www.fedramp.gov/) 공식 페이지와 공지사항을 기준으로 확인한 내용이며, 실제 도입 검토 시에는 반드시 fedramp.gov 최신 공지를 직접 재확인해야 합니다.
:::

FedRAMP는 기존 Low/Moderate/High 3단계 체계를 자동화 기반의 **FedRAMP 20x** 프로그램으로 전환하는 중입니다.

- **Certification Class 체계**: Class A/B/C/D 4단계의 Certification Class 체계가 2026년 2월 25일 공개된 NTC-0004(정책 문서)에 근거해 도입되었습니다. 주의할 점은 Class가 보안 등급의 대체가 아니라 **평가·인증의 범위(제출 자료·증거 공유·검토 방식)를 정의하는 분류**라는 것입니다 — FedRAMP 공식 문서는 "베이스라인은 평가·인증의 범위를 정의하며, 클라우드 서비스의 전체 품질이나 보안 수준을 나타내는 것이 아니다"라고 명시합니다. 기존 Rev5 Moderate 수준 시스템(CUI 등 비공개 연방 데이터)은 실무상 Class C 경로로 이행하는 대응 관계가 안내되고 있습니다.
- **2026 Consolidated Rules (CR26)**: 2026년 통합 규칙입니다. 2027년 1월 1일부터 적용 범위와 개별 발효일에 따라 의무 적용됩니다. 인증 패키지는 Word·Excel 템플릿에서 JSON 또는 선택적 OSCAL로 옮기도록 안내됩니다.
- **현재 운영 상태(2027년 1월 1일 기준)**: Class A 파이프라인은 2026년 8월 3일, Class B·C는 8월 31일 열렸습니다. fedramp.gov는 Marketplace 인증 서비스 581개, FedRAMP 20x 인증 서비스 51개를 표시합니다. 수치는 집계 시점에 따라 바뀝니다.
- **Class D(High급)**: 20x 페이지는 Class D를 아직 제공하지 않으며 Phase 4에서 개발 중이고 2027년 8월까지 제공한다고 적습니다. NTC-0023은 Class D 파일럿이 2027년 1월에 공식 시작해 2027년 6월까지 이어질 예정이라고 적습니다. 2027년 1월 1일 기준으로 파일럿 시작 전입니다. Oracle은 2026년 10월 27일 Oracle AI Database@AWS, @Azure, @Google Cloud의 FedRAMP Class D 인증 취득 계획을 발표했습니다.
- **Rev5 종료 일정**: 신규 Rev5 인증 신청은 2027년 6월 11일에 종료됩니다. 기존 Rev5 인증은 별도 지시가 없으면 최소 2028년 12월 31일까지 유지됩니다.

:::note
즉 2027년 1월 1일 시점에서도 신규 20x 체계와 기존 Rev5 체계가 병존합니다. 조달 대상 기관·서비스가 어떤 체계로 인가받았는지는 [FedRAMP Marketplace](https://marketplace.fedramp.gov/)에서 개별 확인이 필요합니다.
:::

## 격리 리전: GovCloud, Azure Government, Assured Workloads, OCI Government

FedRAMP High 및 DoD 요건을 맞추려는 워크로드는 격리된 정부 리전이나 규제 데이터 경계를 사용하는 경우가 많습니다.

| 리전 | 특징 |
| --- | --- |
| **AWS GovCloud (US)** | FedRAMP High, DoD SRG IL2/4/5, ITAR/EAR, CJIS 지원. 미국 내 격리 리전이며 AWS 관리 접근은 미국 시민권자로 제한. 계정 소유자는 미국 내 사업체이고 US Person(시민 또는 유효한 영주권자)이어야 함 |
| **Azure Government** | 상용 Azure와 물리적으로 격리. 고객 데이터에 접근할 수 있는 인력은 미국 시민권 확인을 받음. FedRAMP High, DoD IL2/4/5, CJIS, ITAR 지원 |
| **Google Assured Workloads** | 별도 물리 인프라 대신 상용 Google Cloud 위에 데이터 상주·접근·인력 통제를 적용. 규제 데이터 경계로 FedRAMP Moderate·High와 IL2, IL4, IL5 제공 |
| **OCI Government Cloud** | US Gov East(Ashburn)와 US Gov West(Phoenix)에서 FedRAMP High와 DISA Impact Level 4 인가. Oracle은 2026년 10월 27일 멀티클라우드 AI Database 서비스의 FedRAMP Class D 인증 취득 계획을 발표했으며, 취득 여부는 확인되지 않음 |

## CMMC 및 DoD SRG Impact Level

**CMMC**(Cybersecurity Maturity Model Certification)는 국방 공급망 계약업체의 FCI·CUI 보호를 평가하는 제도입니다. 32 CFR Part 170은 2024년 12월 16일 발효되었고, Level 1 자체평가, Level 2 자체평가 또는 C3PAO 평가, Level 3 DIBCAC 평가를 규정합니다.

- **Level 1**: FCI 보호를 위한 FAR 52.204-21의 15개 요건. 현행 안내는 연 1회 자체평가입니다.
- **Level 2**: CUI 보호를 위한 NIST SP 800-171 Revision 2의 110개 요건. 현행 안내는 3년마다 자체평가입니다.
- **Level 3**: NIST SP 800-172에서 선정한 요건과 DIBCAC 평가. 2027년 1월 1일 현재 Phase 1 일시 정지로 계약 요구 대상이 아닙니다.

DFARS 252.204-7021은 2025년 11월 10일 DFARS 변경으로 시행되었습니다. Department of War는 2026년 7월 13일 Phase II 요건을 즉시 중단했고, 프로그램은 Phase 1에 일시 정지되어 Level 1·Level 2 자체평가만 요구할 수 있습니다. **정확한 시행 단계는 계약 시점에 반드시 재확인이 필요합니다.**

**DoD Cloud Computing SRG Impact Level**은 국방 정보의 민감도에 따라 클라우드 환경을 구분합니다. 2026년 6월 30일 기준 개요는 Impact Level 2, 4, 5, 6을 사용합니다.

| Impact Level | 대상 정보 | 인프라·인력 요건 |
| --- | --- | --- |
| **IL2** | 비통제 비분류 정보 | FedRAMP Moderate가 비국가안보 시스템의 최소 기준 |
| **IL4** | 통제 비분류 정보(CUI) | IL4 이상 접근 인력은 미국 시민, 미국 국민 또는 US Person |
| **IL5** | 추가 보호가 필요한 CUI, 비분류 국가안보 시스템 | IL4와 같은 인력 국적 요건 |
| **IL6** | Secret 이하 기밀 정보 | DoW 전용·커뮤니티 또는 연방 커뮤니티 클라우드만 해당 |

FedRAMP Moderate는 비국가안보 시스템의 최소 보안 기준이며, 공개된 비분류 정보는 FedRAMP Moderate 승인 클라우드에 둘 수 있습니다.

## 실무 시사점

- 미 연방 SaaS 시장에 진입하려면 FedRAMP 인가가 사실상 필수 조건이며, 인가 획득에는 상당한 시간과 비용이 소요됩니다. FedRAMP 20x가 이 과정을 자동화·단축하려는 시도이지만 2027년 1월 1일 현재 여전히 과도기이므로, 신규 진입 기업은 어떤 체계(Rev5 vs 20x)로 인가를 준비할지 fedramp.gov 최신 지침을 기준으로 판단해야 합니다.
- 스폰서 기관(Sponsoring Agency) 확보, 미국 내 법인·운영 조직 구성, 미국인 중심 운영 인력 등 조직적 진입장벽이 기술적 통제 못지않게 큽니다.
- 직접 인가를 추진하기보다, 이미 FedRAMP 인가를 받은 인프라(GovCloud, Azure Government 등) 위에 SaaS를 구축하거나 인가받은 파트너와 리셀러/OEM 형태로 협력하는 것이 초기 진입 전략으로 흔히 활용됩니다.
- 국방·항공우주 공급망에 참여하는 경우 FedRAMP와 별개로 CMMC 인증이 요구될 수 있으므로, 대상 계약 유형에 따라 별도로 확인해야 합니다.

## 참고하기

- [FedRAMP 공식 사이트](https://www.fedramp.gov/)
- [FedRAMP Marketplace](https://marketplace.fedramp.gov/)
- [FedRAMP 20x 프로그램](https://www.fedramp.gov/20x/)
- [FedRAMP 업데이트 공지](https://www.fedramp.gov/blog/)
- [AWS GovCloud (US) 컴플라이언스](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-compliance.html)
- [Azure Government 공식 페이지](https://azure.microsoft.com/en-us/explore/global-infrastructure/government/)
- [Google Cloud Assured Workloads 개요](https://cloud.google.com/assured-workloads/docs/overview)
- [DoD Cloud Computing SRG 문서 라이브러리](https://www.cyber.mil/dccs/dccs-documents/)
- [CMMC 공식 정보 (DoD CIO)](https://dodcio.defense.gov/CMMC/About/)
- [Oracle — Multicloud AI Database 서비스의 FedRAMP Class D 인증 추진 발표 (2026.10)](https://www.oracle.com/news/announcement/ai-world-oracle-plans-to-expand-multicloud-ai-database-services-to-us-government-and-public-sector-workloads-2026-10-27/)
