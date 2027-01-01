---
title: "EU 회원국별 클라우드 보안 스킴"
description: "독일 BSI C5, 프랑스 ANSSI SecNumCloud, 스페인 ENS, 이탈리아 ACN 등 EU 회원국 클라우드 보안 인증·조달 스킴과 하이퍼스케일러 대응 현황을 정리합니다."
---

> 문서 기준: 2026년 9월

## 개요

독일 BSI C5, 프랑스 ANSSI SecNumCloud, 스페인 ENS, 이탈리아 ACN에는 서로 다른 클라우드 보안 증빙과 공공조달 절차가 있습니다. 공공·규제산업 워크로드를 배포할 때는 대상 기관과 서비스에 적용되는 기준을 확인해야 합니다.

:::note
다른 회원국에서 받은 감사 보고서나 자격을 조달 증빙으로 활용하려면, 목표 기관이 허용하는 증빙과 적용 범위를 확인하세요.
:::

## 독일 — BSI C5

**C5(Cloud Computing Compliance Criteria Catalogue)** 는 독일 연방정보보안청(BSI, Bundesamt für Sicherheit in der Informationstechnik)이 운영하는 클라우드 보안 준수 기준 카탈로그입니다.

- **C5:2020** — C5:2026 전환 전에 적용하는 판입니다.
- **C5:2026** — BSI가 2026년 3월 말 최종본을 공개했습니다. 2027년 6월 1일 이후 기준일의 Type 1 감사와 같은 날 이후 시작하는 Type 2 감사 기간에 적용하며, 조기 적용도 가능합니다.
- **조달상 지위** — 연방기관은 외부 클라우드 이용 시 BSI 최소 기준에서 요구하는 증빙을 확인합니다. 독일 사회법전 제5권 제393조는 해당 건강·사회 데이터의 클라우드 처리에 유효한 C5 기본 기준 증빙 또는 동등 이상 보안 수준의 증빙을 요구합니다.
- **하이퍼스케일러 대응** — AWS, Azure, Google Cloud는 적용 범위에 포함된 서비스의 C5 감사 보고서를 제공합니다.

## 프랑스 — ANSSI SecNumCloud

ANSSI는 특정 클라우드 서비스에 **SecNumCloud** 자격을 부여합니다. 현행 기준은 2022년 3월 8일자 **버전 3.2** 입니다. 프랑스는 2026년 8월 12일 부령으로 국가 행정기관 등의 특별히 민감한 데이터를 상용 클라우드에서 처리할 때 적용할 이 기준을 승인했습니다.

### 주권 요건이 핵심 차별점

SecNumCloud 3.2 제19.6절은 역외법의 영향으로부터 고객 데이터를 보호하기 위한 자본·지배구조 및 운영 요건을 규정합니다.

- 제공자의 법정 소재지, 중앙관리기관, 주된 사업장이 EU에 있어야 합니다.
- EU 밖에 소재한 제3자의 직간접 자본·의결권은 개별 24%, 합계 39%를 넘을 수 없으며, 거부권과 임원 선임권도 제한됩니다.
- 역외 소재·지배 관계가 있는 제3자에게 업무를 맡길 때는 그 제3자가 고객 데이터에 접근하지 못하도록 해야 합니다.

:::caution
하이퍼스케일러 기술을 쓰는 서비스도 자격을 신청하는 제공자와 그 서비스 범위를 기준으로 심사합니다.
:::

### 파트너십 자격 취득 현황

| 파트너십 | 벤더 | 현황 |
| --- | --- | --- |
| **S3NS** (Thales × Google Cloud 합작사) | Google Cloud | PREMI3NS의 IaaS·CaaS·PaaS에 2025년 12월 17일 자격 부여 |
| **Bleu** (Capgemini × Orange 합작사) | Microsoft Azure/M365 | ANSSI가 Cloud de Confiance Bleu(IaaS·PaaS·CaaS)를 심사 중인 서비스로 등재 |

ANSSI 카탈로그에는 NumSpot의 IaaS와 Scaleway SecNumCloud IaaS도 자격 취득 서비스로 등재되어 있습니다. 조달 시에는 카탈로그에서 서비스 유형과 자격 유효기간을 확인합니다.

## 스페인 — ENS

**ENS(Esquema Nacional de Seguridad, 국가보안체계)** 는 왕령(Royal Decree) 311/2022에 근거해 스페인 공공부문 정보시스템에 요구되는 보안 프레임워크로, **기본(Basic)·중간(Medium)·상(High)** 3단계로 구성됩니다.

- 스페인 공공기관과 계약하려는 클라우드 벤더는 취급 정보의 민감도에 따라 해당 등급의 ENS 인증을 요구받습니다.
- **하이퍼스케일러 대응**: AWS(174개 서비스, 31개 리전 대상 ENS High 갱신 인증), Microsoft Azure(BDO 감사를 통한 ENS High 준수 확인), Google Cloud(Google Cloud·Google Workspace ENS High 인증)가 모두 **최고 등급인 ENS High 인증을 보유**하고 있습니다. 이는 자본 주권 요건을 두는 SecNumCloud와 달리, ENS가 기술·운영 보안 통제 중심 스킴이기 때문입니다.

## 이탈리아 — ACN과 국가전략클라우드(PSN)

이탈리아는 독일·프랑스와 달리 **인증형 스킴과 물리적 소버린 인프라를 결합**한 이원 구조를 취합니다.

1. **ACN 클라우드 자격분류(qualificazione)**: 2023년 1월 19일부터 국가사이버보안청(ACN, Agenzia per la Cybersicurezza Nazionale)이 AgID로부터 업무를 이관받아 공공부문 클라우드 서비스 자격분류를 담당합니다. 기밀성·무결성·가용성 영향도를 평가하는 설문 기반 절차로, 공공기관이 사용할 클라우드 서비스·인프라의 위험 등급을 분류합니다. "Strategia Cloud Italia"의 일환으로 이탈리아 공공행정의 약 75%를 자격분류된 클라우드로 이전하는 것이 목표입니다.
2. **PSN(Polo Strategico Nazionale, 국가전략클라우드)**: 최고 수준의 신뢰성·복원력이 요구되는 공공 워크로드를 위한 물리적 소버린 인프라입니다. "Public Cloud PSN Managed" 구성을 통해 하이퍼스케일러 플랫폼을 PSN 데이터센터 내 공공행정 전용 리전으로 편입시켜, 레거시 전환이 필요한 기관도 단계적으로 이전할 수 있게 합니다. **2026년 7월 21일 기준 280개 이상의 중앙행정기관·지역보건기구·병원기관이 PSN으로 이전을 완료**했습니다(PNRR 목표 달성).

:::note
이탈리아 모델에서는 하이퍼스케일러가 ACN으로부터 **독일 C5·프랑스 SecNumCloud 방식의 개별 자격증을 직접 취득**하기보다, **PSN이라는 이탈리아 통제 하의 물리적 게이트웨이를 통해 서비스를 제공**하는 방식에 가깝습니다. 개별 서비스 단위의 인증 범위는 벤더·PSN 공식 발표로 별도 확인이 필요합니다.
:::

## EUCS와의 관계 — 통합 논의는 진행 중

위 4개 국가 스킴은 각자 독자적으로 운영되지만, EU 차원의 **EUCS(European Cybersecurity Certification Scheme for Cloud Services)** 가 완성되면 상호 인정의 기초가 될 것으로 예상됩니다.

- C5:2020은 EUCS Substantial 등급 요건 설계의 기초 자료로 이미 반영되었습니다.
- EUCS 작업은 최고 등급(High+)의 "주권성 요건" 포함 여부를 둘러싼 회원국 간 이견으로 수년간 정체되었다가, 2026년 1월 20일 발표된 **Cybersecurity Act 2(CSA2)** 개정 흐름 속에서 재개되는 중입니다.
- **2026년 9월 현재 EUCS는 여전히 확정되지 않았고, 주권성 요건 포함 여부는 논쟁이 진행 중입니다.** (자세한 경과는 [GDPR과 데이터 주권 — EUCS 인증 스킴의 유동성](../../eu/gdpr-sovereignty/#eucs-인증-스킴의-유동성) 참고)

그때까지 국가 스킴은 "잠정적이지만 시장에서 신뢰받는 증빙"으로 기능하며, 특히 BSI C5와 SecNumCloud는 EUCS 전환기의 사실상 기준으로 참조되고 있습니다.

## 국가별 조달 게이트 — 요약

국가 스킴은 인증 자체가 목적이 아니라 **공공·규제산업 조달의 통과 요건**으로 기능한다는 공통점이 있습니다. 다만 게이트의 성격은 국가마다 다릅니다.

| 국가 | 스킴 | 성격 | 하이퍼스케일러 직접 취득 가능 여부 |
| --- | --- | --- | --- |
| 독일 | BSI C5 | 기술·운영 통제 감사 (자본 요건 없음) | 가능 — AWS·Azure·Google Cloud 등 취득 완료 |
| 프랑스 | SecNumCloud 3.2 | 기술·운영 통제 + **자본·지배구조 주권 요건** | 불가 — 파트너십(S3NS는 취득 완료, Bleu는 심사 중) 경유 필요 |
| 스페인 | ENS (Basic/Medium/High) | 기술·운영 통제 감사 (자본 요건 없음) | 가능 — AWS·Azure·Google Cloud 모두 ENS High 취득 |
| 이탈리아 | ACN 자격분류 + PSN | 설문 기반 등급분류 + 물리적 소버린 인프라 결합 | PSN 파트너십 경유 방식 |

## 실무 시사점

- **국가별로 별도 검토가 필요합니다.** EU 단일 인증이 없는 현재, "EU 진출"을 단일 요건으로 뭉뚱그리지 말고 목표 회원국(공공조달 상대·규제 당국)별로 요구 스킴을 개별 확인해야 합니다.
- **프랑스향 워크로드는 벤더 선택 자체가 제약됩니다.** 프랑스 공공기관·중요 인프라 사업자(OIV/OSE) 대상 민감 데이터를 다룬다면, SecNumCloud 자격을 직접 보유했거나(S3NS 등) 취득이 임박한 벤더로 선택지가 좁혀집니다. Bleu처럼 심사 진행 중인 옵션은 **완전 자격 취득 시점을 계약·마이그레이션 일정에 전제하지 않아야** 합니다.
- **독일·스페인은 상대적으로 하이퍼스케일러 선택 폭이 넓습니다.** 자본 주권 요건이 없는 두 스킴은 이미 주요 벤더가 최고 등급 인증을 보유하고 있어, 벤더 선정보다는 인증 범위(서비스 목록)와 리전 커버리지 확인이 실무의 핵심입니다.
- **이탈리아는 인증서가 아니라 인프라 경로를 확인해야 합니다.** ACN 자격분류 등급과 함께, 워크로드가 PSN 경유로 제공되는지, 그 경우 운영 통제·SLA가 어떻게 달라지는지를 벤더·PSN 공식 문서에서 확인합니다.
- **국가 스킴을 EUCS 확정의 임시 대체재로 활용하되, 고정 전제로 설계하지 않습니다.** EUCS가 최종 확정되면 상호 인정 범위나 요건이 바뀔 수 있으므로, 특정 국가 스킴에만 의존하는 아키텍처보다 전환 여지를 남긴 설계가 안전합니다.

## 참고하기

- [BSI — C5 소개](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Empfehlungen-nach-Angriffszielen/Cloud-Computing/Kriterienkatalog-C5/C5_Einfuehrung/C5_Einfuehrung_node.html)
- [BSI — C5:2026 카탈로그](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Empfehlungen-nach-Angriffszielen/Cloud-Computing/Kriterienkatalog-C5/C5_2025/C5_2025_node.html)
- [Légifrance — SecNumCloud 3.2 승인 부령](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054678082)
- [ANSSI — SecNumCloud 3.2 요건](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/comprendre-levaluation-de-securite/qualification-de-produit-et-services/referentiels-qualification/)
- [ANSSI — SecNumCloud 심사 중인 서비스](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/services-de-securite-evalue/solutions-en-cours-de-qualification/prestataires-secnumcloud/)
- [AWS — Esquema Nacional de Seguridad(ENS) 준수](https://aws.amazon.com/compliance/esquema-nacional-de-seguridad)
- [Google Cloud — ENS 준수](https://cloud.google.com/security/compliance/ens)
- [ACN — Strategia Cloud Italia / 클라우드 자격분류](https://www.acn.gov.it/en/strategia/strategia-cloud-italia/qualificazione-cloud)
- [Polo Strategico Nazionale 공식 사이트](https://www.polostrategiconazionale.it/en/)
- [ENISA — EUCS 후보 스킴](https://certification.enisa.europa.eu/)
- [ANSSI — SecNumCloud 인증·자격 카탈로그](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf)
