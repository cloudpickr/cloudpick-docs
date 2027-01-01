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

- 일반 ENS 적합성 절차에서는 기본 등급에 자체 평가와 적합성 선언을, 중간·상 등급에 인증 감사를 적용합니다. 공공기관의 제3자 클라우드 사용에는 부속서 II의 별도 통제(op.nub.1)도 확인해야 합니다.
- **하이퍼스케일러 대응** — AWS, Azure, Google Cloud와 Google Workspace는 지정 범위의 ENS High 증빙을 제공합니다.

## 이탈리아 — ACN과 국가전략클라우드(PSN)

이탈리아는 공공기관용 클라우드 서비스 자격 제도와 공공부문용 PSN 인프라를 운영합니다.

1. **ACN 클라우드 자격(qualificazione)** — ACN은 2023년 1월 19일 AgID에서 공공부문용 클라우드 자격 업무를 넘겨받았습니다. 공공기관은 별도 설문으로 데이터·서비스를 일반·중요·전략 등급으로 분류하고, ACN 카탈로그에서 필요한 자격의 클라우드 서비스를 확인합니다.
2. **PSN(Polo Strategico Nazionale)** — 공공기관의 데이터·서비스 이전을 지원하는 고신뢰 인프라입니다. PSN은 2026년 7월 국가회복복원계획(PNRR) 목표와 관련해 280곳 이상의 중앙행정기관·보건기관이 데이터와 서비스를 이전했다고 발표했습니다.

:::note
공급자는 공공기관에 제공하려는 클라우드 서비스 단위로 ACN 자격을 신청할 수 있습니다. PSN을 이용하는 경우에는 서비스 카탈로그에서 제공 방식과 운영 조건을 확인하세요.
:::

## EUCS와의 관계 — 통합 논의는 진행 중

EUCS(European Cybersecurity Certification Scheme for Cloud Services)는 채택 전 단계의 EU 클라우드 사이버보안 인증 스킴입니다.

- 현행 Cybersecurity Act 제57조는 EU 스킴이 포괄하는 범위에서 관련 국가 사이버보안 인증 스킴의 효력이 시행법령이 정한 날에 종료되도록 규정합니다.
- 2026년 1월 20일 발표된 Cybersecurity Act 2(CSA2)는 EU 인증 체계를 개정하는 제안입니다.
- Cloud and AI Development Act(CADA) 제안은 공공기관의 공동 조달과 주권 보증 체계를 다룹니다. [GDPR과 데이터 주권](../../eu/gdpr-sovereignty/)에서 EUCS 배경을 확인할 수 있습니다.

조달 시에는 대상 기관이 현행 국내 요건에 따라 받는 증빙을 확인합니다.

## 국가별 조달 게이트 — 요약

국가마다 감사 보고서, 서비스 자격, 공공조달용 인프라의 역할이 다릅니다.

| 국가 | 스킴 | 성격 | 하이퍼스케일러 이용 시 확인 사항 |
| --- | --- | --- | --- |
| 독일 | BSI C5 | 보안 통제 감사 | AWS·Azure·Google Cloud의 서비스별 감사 범위 |
| 프랑스 | SecNumCloud 3.2 | 기술·운영 통제 및 자본·지배구조 요건 | S3NS의 자격 범위와 Bleu 심사 상태 |
| 스페인 | ENS (Basic/Medium/High) | 정보시스템 보안과 적합성 증빙 | AWS·Azure·Google Cloud의 ENS High 범위 |
| 이탈리아 | ACN 자격·PSN | 클라우드 서비스 자격과 공공 이전 인프라 | 서비스별 ACN 자격 및 PSN 이용 경로 |

## 실무 시사점

- **국가별 요구 사항** — 목표 회원국의 조달 기관·규제 당국별로 필요한 증빙을 확인하세요.
- **프랑스** — 적용 대상 민감 데이터를 처리할 때는 자격 범위를 확인하고, Bleu처럼 심사 중인 서비스를 계약·이전 일정에 반영할 때 심사 완료를 전제하지 마세요.
- **독일·스페인** — 감사 보고서나 인증서가 필요한 서비스와 리전을 포괄하는지 확인하세요.
- **이탈리아** — ACN 카탈로그에서 필요한 자격을 확인하세요. PSN 경유 서비스를 이용할 때는 서비스별 운영 통제와 SLA를 확인하세요.
- **EUCS** — 국가 스킴의 증빙을 바꾸기 전에 EU 스킴의 채택 여부와 시행법령의 적용 범위를 확인하세요.

## 참고하기

- [BSI — C5 소개](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Empfehlungen-nach-Angriffszielen/Cloud-Computing/Kriterienkatalog-C5/C5_Einfuehrung/C5_Einfuehrung_node.html)
- [BSI — C5:2026 카탈로그](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Empfehlungen-nach-Angriffszielen/Cloud-Computing/Kriterienkatalog-C5/C5_2025/C5_2025_node.html)
- [Légifrance — SecNumCloud 3.2 승인 부령](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054678082)
- [ANSSI — SecNumCloud 3.2 요건](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/comprendre-levaluation-de-securite/qualification-de-produit-et-services/referentiels-qualification/)
- [ANSSI — SecNumCloud 심사 중인 서비스](https://cyber.gouv.fr/offre-de-service/solutions-certifiees-et-qualifiees/services-de-securite-evalue/solutions-en-cours-de-qualification/prestataires-secnumcloud/)
- [AWS — Esquema Nacional de Seguridad(ENS) 준수](https://aws.amazon.com/compliance/esquema-nacional-de-seguridad)
- [Google Cloud — ENS 준수](https://cloud.google.com/security/compliance/ens)
- [Cloud Italia — 공공부문 클라우드 자격 절차와 ACN 카탈로그](https://cloud.italia.it/it/qualificazioni/)
- [Polo Strategico Nazionale — PNRR 이전 결과](https://www.polostrategiconazionale.it/media/news/centrato-il-target-pnrr-oltre-280-pubbliche-amministrazioni-migrate-al-cloud-sovrano-di-polo-strategico-nazionale/)
- [유럽의회 조사처 — CADA 제안과 EUCS 검토](https://research.europarl.europa.eu/EPRS_BRI%282026%29797046)
- [ANSSI — SecNumCloud 인증·자격 카탈로그](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf)
