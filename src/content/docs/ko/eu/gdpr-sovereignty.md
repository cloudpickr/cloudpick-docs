---
title: "GDPR과 데이터 주권"
description: "GDPR 역외이전 체계, EU Data Boundary, 소버린 클라우드 옵션 비교와 EUCS 인증 스킴 동향을 정리합니다."
---

> 문서 기준: 2026년 10월

## 개요

:::note[선행 지식 및 연결 문서]
EU 클라우드 규제 전반은 [EU 가이드](../../eu/), 데이터 보호 일반 원칙은 [데이터 보호](../../security/data-protection/)를 먼저 참고하세요. 이 문서는 GDPR 역외이전 체계와 소버린 클라우드 옵션에 초점을 둡니다.
:::

GDPR(General Data Protection Regulation, EU 일반 개인정보보호법)은 2018년 시행 이후에도 계속 진화하고 있습니다. 최근 몇 년의 변화는 법 조문 자체보다 **"개인정보가 물리적으로 어디서, 누구에 의해 처리되는가"** 에 대한 요구가 강화되는 방향으로 나타납니다. 이 문서는 글로벌 엔터프라이즈가 EU로 클라우드 워크로드를 확장하거나 EU 고객 데이터를 처리할 때 마주치는 역외이전 체계와, 이를 배경으로 등장한 "소버린 클라우드(Sovereign Cloud)" 옵션들을 정리합니다.

## GDPR 역외이전 체계

GDPR 제5장(Chapter V)은 EU 역외로의 개인정보 이전에 별도의 안전장치를 요구합니다. 실무에서 쓰이는 주요 메커니즘은 다음과 같습니다.

| 메커니즘 | 설명 |
| --- | --- |
| **적정성 결정 (Adequacy Decision)** | EU 집행위원회가 특정 국가의 개인정보 보호 수준을 GDPR과 동등하다고 인정하면, 해당 국가로의 이전에는 추가 안전장치가 필요 없음 |
| **표준계약조항 (SCC, Standard Contractual Clauses)** | 적정성 결정이 없는 국가로 이전할 때 계약 당사자 간 체결하는 EU 집행위원회 승인 표준 조항. 2021년 개정판이 현재 기준 |
| **BCR (Binding Corporate Rules)** | 다국적 기업 그룹 내부 이전에 적용하는 구속력 있는 사내 규칙 |

### 주요 적정성 결정 현황 (한국, 일본, 영국, 미국 DPF 등)

EU 집행위원회는 일본(2019), 한국(2021년 12월), 영국(2025년 12월 갱신), 스위스, 캐나다(상업 조직), 미국(EU-US Data Privacy Framework, 2023), 브라질(2026년 1월) 등 주요 교역국에 대해 **적정성 결정**을 채택했습니다.

:::caution
**적정성 결정은 원칙적으로 EU → 대상국 이전 방향에 적용됩니다.** 즉 EU에서 적정성 인정 국가로 개인정보를 이전할 때는 SCC 등 별도 안전장치 없이 이전이 가능하지만, 반대 방향으로 비EU 기업이 EU 거주자의 개인정보를 직접 수집·처리하는 경우(GDPR 제3조 역외적용 대상)에는 GDPR 자체의 준수 의무가 별도로 적용됩니다. 적정성 결정이 GDPR 준수 의무 자체를 면제해주는 것은 아닙니다.
:::

글로벌 기업이 EU 리전의 클라우드를 사용해 EU 고객 데이터를 처리하거나 해외로 전송하는 경우, 이전 방향과 무관하게 벤더와의 계약(DPA, Data Processing Addendum)에 SCC가 포함되어 있는지, 그리고 벤더가 제공하는 리전·거버넌스 옵션이 자사의 데이터 분류 요건을 충족하는지를 확인해야 합니다.

## EU Data Boundary

**EU Data Boundary**는 Microsoft가 추진해 온 데이터 레지던시 강화 이니셔티브로, EU·EFTA 고객의 데이터를 EU/EFTA 역내에서만 저장·처리하는 것을 목표로 합니다.

- **2023년 1월**: 1단계 — Microsoft 365, Dynamics 365, Power Platform, Azure 등 핵심 클라우드 서비스의 고객 데이터를 EU/EFTA 역내에서 저장·처리
- **2024년 1월**: 2단계 — 가명처리된 개인정보(pseudonymized personal data)까지 EU/EFTA 역내 저장·처리로 확장
- **2025년 2월 26일**: 3단계(완성) — 지원 로그, 케이스 노트 등 **전문 서비스 데이터(Professional Services Data)** 까지 EU/EFTA 역내 저장으로 확장 완료 발표 (단, 글로벌 보안 대응 등 제한된 예외 전송은 문서화된 조건 하에 남아 있음)

다른 벤더들도 유사한 방향의 리전 내 데이터 처리 보장을 확장하고 있으나, "EU Data Boundary"라는 명칭과 범위(전문 서비스 데이터 포함)는 Microsoft 고유의 이니셔티브입니다. 다른 벤더의 EU 리전 데이터 레지던시 보장 범위는 각 벤더의 계약 문서(DPA)에서 개별 확인이 필요합니다.

## 소버린 클라우드 옵션 비교

데이터 저장 위치를 넘어 **운영 인력·관리 접근·긴급 상황 시 법적 관할**까지 EU 역내로 제한하려는 수요에 대응해, 주요 벤더가 다음과 같은 "소버린 클라우드" 옵션을 운영·발표했습니다.

| 벤더 | 옵션 | 형태 | 현황 |
| --- | --- | --- | --- |
| **AWS** | European Sovereign Cloud | 독립 리전(물리·논리적으로 기존 AWS 리전과 분리) | 2026년 1월 15일 정식 출시(GA), 독일 브란덴부르크 첫 리전(78억 유로 이상 투자 발표). 2026년 10월 24일 EU 역외 인프라 단절 독립 운영 훈련 완료. 벨기에·네덜란드·포르투갈에 소버린 Local Zone 확장 계획 |
| **Microsoft** | Microsoft Sovereign Cloud (Bleu·Delos Cloud 포함) | 소버린 퍼블릭·프라이빗 클라우드 및 파트너 운영 내셔널 파트너 클라우드 | Bleu(프랑스, Orange·Capgemini 합작사)는 SecNumCloud 인증 목표, Delos Cloud(독일, SAP 자회사)는 2026년 10월 독자 운영 이관·Microsoft 접근 차단 및 ISO/IEC 27001 인증 완료. 2025년 11월 양사 상호 지원 협약 체결. 별도로 Microsoft는 스위스 보안 저장소에 코드 백업을 보관하고 유럽 파트너에 접근·사용 법적 권리를 제공하겠다고 약속(2025년 4월 European Digital Commitments) |
| **OCI** | EU Sovereign Cloud | 물리적으로 분리된 EU 전용 리전 | 2023년 6월부터 운영 중, 프랑크푸르트·마드리드 리전. EU 법인·EU 거주 인력만 운영, 상용 OCI 대비 추가 요금 없음 |
| **Google Cloud** | 주권 파트너십 (T-Systems·Thales/S3NS·Proximus) | 파트너사 운영 리전 | 독일은 T-Systems·Thales, 프랑스는 Thales 자회사 S3NS(PREMI3NS, SecNumCloud 3.2 취득, 2025년 12월), 벨기에·룩셈부르크는 Proximus와 협력. 독일 Thales(Thales Secure Cloud Deutschland) 합작 Google Cloud Dedicated는 2026년 12월 베를린–브란덴부르크 운영 이관·초기 액세스 개시(2027년 GA 목표) |

:::note
"소버린 클라우드"는 벤더마다 정의와 범위가 다릅니다 — 데이터 저장 위치만 보장하는 수준부터, 운영 인력·키 관리·비상 시 법적 접근권까지 포함하는 수준까지 폭이 넓습니다. 도입 전 각 벤더가 구체적으로 무엇을 EU 역내로 제한하는지(저장 vs 처리 vs 운영 접근 vs 지배구조)를 계약 문서에서 확인해야 합니다.
:::

## EUCS 인증 스킴의 유동성

**EUCS(European Cybersecurity Certification Scheme for Cloud Services)** 는 ENISA가 주도하는 클라우드 서비스 공통 보안 인증 체계로, 원래 클라우드 벤더의 보안 수준을 EU 전역에서 상호 인정 가능한 등급(Basic/Substantial/High)으로 표준화하려는 목적이었습니다.

:::caution
**EUCS는 아직 최종 채택되지 않은 후보 스킴(candidate scheme)이며, "주권성(Sovereignty) 요건"의 처리 방향도 관련 입법 패키지와 연계해 진행 중입니다.**

- 초기 초안은 최고 등급(High+) 인증에 EU 역외 기업의 지분·지배구조 배제(immunity) 요건을 포함했습니다.
- 2023년 개정 초안은 이를 완화해 High+ 등급에서만 데이터 현지화를 요구하고, "신뢰할 수 있는 역외 클라우드 제공자" 인증 가능성을 열어두었습니다.
- 2026년 1월 20일 EU 집행위원회가 발표한 **Cybersecurity Act 2(CSA2) 개정안**은 인증을 기술적 사이버보안 보증 수단으로 재정립하고, 주권성·비기술적 리스크는 ICT 공급망 보안 프레임워크 및 향후 **Cloud and AI Development Act(CADA)** 로 보완하는 방향을 제시했습니다. 이 입법 맥락 아래에서 EUCS·EU5G 스킴 작업이 재개될 예정입니다.
- EUCS 최종 채택 시점과 세부 요건은 여전히 확정되지 않았으므로, **최신 확정 여부는 ENISA·EU 집행위원회 공식 발표를 통해 별도 확인이 필요합니다.**
:::

EUCS는 현행 프레임워크상 자발적(voluntary) 인증이지만, **NIS2 지침 제24조**는 회원국이 필수·중요 기관에게 유럽 사이버보안 인증 스킴(향후 채택될 EUCS 등) 인증 ICT 서비스 사용을 의무화할 수 있는 권한을 부여합니다. 별도로 **Data Act(Regulation (EU) 2023/2854, 2024년 1월 발효·2025년 9월 12일 적용 개시)** 는 클라우드 전환과 비개인정보의 불법적 역외 정부 접근 방지 요건을 규정하고 있어, 두 법령 모두 향후 EU 클라우드 조달·계약 요건에 직접 영향을 미칩니다.

## 아키텍처 시사점

- **데이터 분류부터 시작**: 어떤 데이터가 EU 역내 저장·처리 의무 대상인지(공공조달 요건, 계약상 요구, 자체 리스크 정책)를 먼저 분류한 뒤 리전·벤더 옵션을 결정합니다.
- **소버린 옵션은 비용·기능 트레이드오프를 동반**: 소버린 리전은 일반 상용 리전 대비 서비스 가용 범위가 제한적이거나 신규 기능 반영이 늦을 수 있습니다. 필수 요건이 아니라면 일반 EU 리전 + 강화된 거버넌스(암호화, 접근 투명성 로그)로 충분한 경우가 많습니다.
- **DPA·계약서 검토가 리전 선택만큼 중요**: SCC 포함 여부, 하위 처리자(sub-processor) 목록, 비상 접근 조항을 계약 문서에서 직접 확인합니다.
- **EUCS 등 유동적 규제는 "확정 전제"로 설계하지 않기**: 최종 확정되지 않은 인증 요건을 아키텍처의 필수 전제 조건으로 삼기보다, 확정 시 전환 가능한 여지를 남겨둡니다.
- **소버린 랜딩존 설계와 연계**: EU 데이터 레지던시·처리 관할 요건을 랜딩존 가드레일에 반영하는 구체적 패턴은 [랜딩존 — 소버린 랜딩존](../../governance/landing-zone/#소버린-랜딩존-sovereign-landing-zone)을 참고하세요.

## 참고하기

- [EUR-Lex — GDPR (Regulation (EU) 2016/679)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [EU 집행위원회 — 적정성 결정 Q&A (한국)](https://ec.europa.eu/commission/presscorner/detail/en/qanda_21_6916)
- [EU 집행위원회 — 데이터 보호 적정성 결정 목록](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en)
- [EDPB — 한국 적정성 결정 초안 의견 (Opinion 32/2021)](https://www.edpb.europa.eu/documents/adequacy/opinion-322021-regarding-the-european-commission-draft-implementing-decision_en)
- [EU 집행위원회 — Cybersecurity Package Q&A (2026.1)](https://digital-strategy.ec.europa.eu/en/faqs/cybersecurity-package-questions-answers)
- [Microsoft — EU Data Boundary 완성 발표 (2025.2)](https://blogs.microsoft.com/on-the-issues/2025/02/26/microsoft-completes-landmark-eu-data-boundary-offering-enhanced-data-residency-and-transparency/)
- [AWS — European Sovereign Cloud 출시 발표 (2026.1)](https://press.aboutamazon.com/aws/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe)
- [AWS Security Blog — European Sovereign Cloud 독립 운영 훈련 결과 (2026.11)](https://aws.amazon.com/blogs/security/inside-a-successful-aws-european-sovereign-cloud-exercise-to-demonstrate-independent-operation/)
- [Microsoft — 유럽 주권 솔루션 발표 (2025.6)](https://blogs.microsoft.com/blog/2025/06/16/announcing-comprehensive-sovereign-solutions-empowering-european-organizations/)
- [Delos Cloud — 독자 운영 이관·ISO 27001 인증 및 파트너십 공지](https://www.deloscloud.de/about-us/news.html)
- [Google Cloud — Sovereign Cloud](https://cloud.google.com/sovereign-cloud)
- [Google Cloud Blog — 독일 Thales 소버린 클라우드 운영 이관 발표 (2026.12)](https://cloud.google.com/blog/products/identity-security/advancing-sovereign-hyperscaler-innovation-in-germany)
- [Oracle — Oracle EU Sovereign Cloud 문서](https://docs.oracle.com/en-us/iaas/Content/sovereign-cloud/eu-sovereign-cloud.htm)
- [Oracle — Cloud Compliance](https://www.oracle.com/corporate/cloud-compliance/)
