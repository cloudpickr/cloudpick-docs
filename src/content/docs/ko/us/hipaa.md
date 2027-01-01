---
title: "HIPAA/HITECH"
description: "미국 헬스케어 데이터 보호 규제 HIPAA/HITECH의 PHI 정의, BAA 체결 구조, HITRUST CSF와의 관계, 암호화·감사 로그 요건을 정리합니다."
---

> 문서 기준: 2026년 10월

## 개요

:::note[선행 지식 및 연결 문서]
미국 클라우드 규제 전반은 [미국 가이드](../../us/), 데이터 보호 일반 원칙은 [데이터 보호](../../security/data-protection/)를 먼저 참고하세요. 이 문서는 미국 헬스케어 정보 보호 법제인 HIPAA/HITECH에 초점을 둡니다.
:::

HIPAA(Health Insurance Portability and Accountability Act, 1996)는 미국의 헬스케어 정보 보호 연방법으로, HHS(보건복지부) 산하 OCR(민권실, Office for Civil Rights)이 집행을 담당합니다. 2009년 제정된 HITECH(Health Information Technology for Economic and Clinical Health Act)는 전자 의료 기록 확산에 맞춰 HIPAA의 집행력을 강화하고, 데이터 유출 시 통지 의무(Breach Notification Rule)를 신설했습니다. 두 법은 통상 함께 "HIPAA/HITECH"로 묶여 언급됩니다.

HHS는 HIPAA 준수를 위한 인증 제도를 운영하지 않습니다. 준수는 적용 대상 기관과 업무 위탁 대상자가 요건을 충족하는 공동 책임입니다.

## PHI(보호대상 건강정보) 정의

PHI(Protected Health Information)는 적용 대상 기관 또는 업무 위탁 대상자가 보유·전송하는 개인 식별 가능 건강정보입니다. 전자·서면·구두 형태를 모두 포함합니다.

- 개인의 과거·현재·미래 신체적·정신적 건강 상태, 의료 제공, 의료비 지급과 관련됩니다.
- 개인을 식별하거나 합리적으로 식별에 사용될 수 있어야 합니다.
- 고용주 자격으로 보유한 고용 기록과 FERPA 적용 교육 기록은 PHI에서 제외됩니다.

클라우드에서는 주로 전자 형태(ePHI)가 저장·전송·처리 대상이 됩니다.

## Covered Entity, Business Associate, BAA 체결 구조

HIPAA는 규제 대상을 두 그룹으로 나눕니다.

- **Covered Entity(적용 대상 기관)**: 건강보험, 의료 정보 교환기관, 그리고 HIPAA 표준 거래를 전자적으로 수행하는 의료 제공자
- **Business Associate(업무 위탁 대상자)**: Covered Entity를 대신해 PHI를 생성·수령·유지·전송하는 자. 전자 PHI를 처리·저장하는 클라우드 서비스 제공자가 여기에 해당할 수 있습니다.

Covered Entity가 PHI 처리를 외부에 위탁할 때는 **BAA(Business Associate Agreement)** 등 서면 약정으로 보호 확약을 받아야 합니다. Business Associate가 하위 수탁자에게 PHI를 맡기기 전에도 하위 BAA가 필요합니다.

:::note
전자 PHI를 처리하거나 저장하도록 위탁받은 클라우드 서비스 제공자는 Business Associate가 될 수 있습니다. 이 경우 BAA가 PHI 위탁의 전제입니다.
:::

## 벤더별 BAA 적용 서비스 범위 확인법

주요 클라우드 벤더는 BAA를 제공하지만, **BAA가 모든 서비스와 모든 사용 방식을 자동으로 허용하지는 않습니다.**

- **AWS**: AWS Artifact에서 계정 단위로 BAA를 수락합니다. PHI는 BAA에 정의된 HIPAA 적격 서비스에서만 처리·저장·전송해야 합니다.
- **Azure**: HIPAA BAA는 Microsoft Product Terms(이전 명칭 Online Services Terms)에 포함되며, 적용 범위 안의 서비스에 대해 제공됩니다.
- **Google Cloud**: BAA는 Google Cloud 인프라 전체를 포함합니다. PHI를 다룰 때는 BAA가 지원하지 않는 서비스를 비활성화해야 합니다.

설계 시 각 벤더의 최신 공식 범위 페이지를 확인해야 합니다. BAA는 벤더 측 의무를 다루며, 서비스 구성·접근 제한·암호화는 고객 책임으로 남습니다.

## HITRUST CSF와의 관계

HITRUST CSF는 정부가 아닌 민간 조직(HITRUST Alliance)이 운영하는 보안 프레임워크로, HIPAA를 포함한 40여 개 보안·규제 표준을 하나로 통합해 제공합니다.

- HIPAA는 법이고, HITRUST CSF는 그 법을 포함한 여러 표준을 준수하기 위한 실무적 프레임워크입니다.
- HITRUST CSF 인증을 받는다고 자동으로 "HIPAA 준수"가 되는 것은 아니지만(HIPAA에는 애초에 공식 인증 제도가 없음), 제3자 감사를 거친 HITRUST 인증은 HIPAA 요건을 충족하고 있다는 강력한 정황 증거로 널리 활용됩니다.
- 미국 병원의 상당수와 건강보험사 다수가 HITRUST를 벤더 평가·자체 준수 입증 수단으로 채택하고 있어, 헬스케어 SaaS를 미국 엔터프라이즈 고객에게 판매하려는 경우 HITRUST CSF 인증이 사실상의 시장 요구 사항으로 작동하는 경우가 많습니다.

## 암호화·감사 로그 요건

현행 HIPAA Security Rule은 다수의 보호조치를 "필수(Required)"와 "권장(Addressable, 대안 채택 가능)"으로 구분해 왔습니다. 그러나 HHS는 2024년 12월(연방관보 게재 2025년 1월) 이 구분을 없애고 대부분의 보호조치를 의무화하는 개정안(NPRM)을 발표했습니다.

:::caution
이 개정안은 2026년 9월 현재 **확정되지 않았습니다.** 2025년 3월 의견수렴이 종료된 이후, OMB Unified Agenda 기준 최종 규칙 목표 시점이 2027년 7월로 재조정된 상태입니다. 아래 내용은 제안 단계이며, 실제 시행 여부·시점은 HHS 공식 발표로 재확인이 필요합니다.
:::

제안된 주요 변경 사항:

- ePHI의 저장(at rest) 및 전송(in transit) 시 암호화를 원칙적으로 의무화(제한적 예외만 허용)
- PHI 시스템 접근에 대한 다중 인증(MFA) 의무화
- 실시간에 가까운 자동화된 감사 로그 모니터링, 로그 보호 통제 강화
- 로그 장기 보관 강화 — 기존 6년 보존 요건은 정책·절차 등 문서에 적용되는 것이며, 이를 로그 영역까지 확장하려는 제안
- 최소 6개월 주기 취약점 스캔, 연 1회 침투 테스트

개정안 확정 여부와 무관하게, 저장·전송 구간 암호화와 접근 로그 기록은 이미 업계 표준 관행으로 자리 잡고 있어 신규 아키텍처에는 선제적으로 반영하는 것이 안전합니다.

## 헬스케어 SaaS 아키텍처 시사점

- **적격 서비스만 사용**: PHI가 흘러가는 모든 서비스가 벤더의 BAA 적격 목록에 포함되는지 설계 단계에서부터 확인합니다.
- **암호화 기본값화**: 현재 규정이 "권장"으로 분류하더라도 저장·전송 구간 암호화를 기본 아키텍처 요건으로 채택합니다. 향후 의무화에 대비할 수 있습니다.
- **접근 통제와 감사 로그**: PHI 접근 최소 권한 원칙, MFA, 중앙 집중식 감사 로그(SIEM 연동) 및 장기 보관 정책을 갖춥니다. 관련 아키텍처는 [데이터 보호와 워크로드 보안](../../security/data-protection/) 및 [보안 인시던트 대응](../../security/incident-response/) 참고.
- **HITRUST 인증 고려**: 미국 헬스케어 엔터프라이즈 고객 대상 영업 시 HITRUST CSF 인증이 사실상 필요 조건이 되는 경우가 많으므로, 초기부터 인증 획득 로드맵을 고려합니다.
- **하위 벤더 BAA 체인 관리**: 자사가 사용하는 모든 하위 클라우드·SaaS 벤더와 BAA 체결 여부를 계약 관리 차원에서 추적합니다.

## 참고하기

- [HHS HIPAA 공식 페이지](https://www.hhs.gov/hipaa/)
- [HHS Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [AWS HIPAA 컴플라이언스](https://aws.amazon.com/compliance/hipaa-compliance/)
- [Microsoft Azure HIPAA/HITECH](https://learn.microsoft.com/azure/compliance/offerings/offering-hipaa-us)
- [Google Cloud HIPAA 컴플라이언스](https://cloud.google.com/security/compliance/hipaa)
- [HITRUST Alliance](https://hitrustalliance.net/)
