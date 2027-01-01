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

HHS OCR은 2026년 11월 16일 Privacy Rule 최종 규칙을 발행했습니다. Privacy Rule 연혁은 2026년 11월 19일 게재를 표시합니다. 발효일은 2027년 1월 19일, 준수일은 2027년 7월 19일입니다. 2027년 1월 1일 기준으로 발행되었으나 아직 발효되지 않았습니다. 최종 규칙은 접근 요청 응답 기한을 현행 30일에서, 가능한 한 빨리 응답하되 요청 접수 후 최대 15일력일로 줄입니다. 1회에 한해 최대 30일력일의 연장이 가능합니다.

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

설계 시 각 벤더의 최신 공식 범위 페이지를 확인해야 합니다. HHS는 업무 위탁 대상자인 클라우드 사업자도 Security Rule에 따라 ePHI를 보호해야 한다고 설명합니다. 암호화와 접근 통제의 분담은 서비스와 BAA 조건에 따라 달라지며, 고객은 자체 위험 분석과 구성을 수행해야 합니다.

## HITRUST CSF와의 관계

HITRUST CSF는 민간 조직 HITRUST가 운영하는 보안 프레임워크로, 60개 이상의 권위 있는 출처를 하나의 인증 가능 프레임워크로 통합합니다.

- HIPAA는 법이고, HITRUST CSF는 그 법을 포함한 여러 표준을 준수하기 위한 실무적 프레임워크입니다.
- HITRUST CSF 인증이 자동으로 HIPAA 준수를 의미하지는 않습니다. HIPAA에는 공식 인증 제도가 없습니다.
- 고객이 HITRUST 인증을 요구할 수 있으므로, 판매 전에 대상 고객의 요구를 확인합니다.

## 암호화·감사 로그 요건

현행 HIPAA Security Rule은 모든 표준을 지키도록 하며, 일부 구현 명세를 required와 addressable로 구분합니다. addressable은 선택이 아닙니다. 합리적이고 적절한 경우 해당 명세를 적용하고, 그렇지 않으면 목적을 달성하는 대안을 적용한 뒤 그 이유를 문서화해야 합니다. 문서 보존 요건은 작성일 또는 최종 효력일 중 늦은 날부터 6년입니다.

HHS OCR은 2024년 12월 27일 Security Rule 개정 NPRM을 발행했고, 연방관보에는 2025년 1월 6일 게재되었습니다.

:::caution
이 개정안은 2027년 1월 1일 현재 **확정되지 않았습니다.** 의견 제출 기한은 2025년 3월 7일이었습니다. 2026 Unified Agenda는 RIN 0945-AA22를 Long-Term Actions로 두고 Final Action을 07/00/2027로 표시합니다. 현행 Security Rule은 그대로 적용됩니다. 아래는 제안 단계이며, HHS 공식 발표로 재확인이 필요합니다.
:::

제안된 주요 변경 사항:

- required와 addressable 구분을 없애고, 한정된 예외를 두고 모든 구현 명세를 required로 함
- ePHI의 저장 및 전송 암호화를 한정된 예외와 함께 요구
- 한정된 예외와 함께 다중 인증(MFA) 사용을 요구
- 관련 전자정보시스템의 활동을 실시간으로 모니터링하는 기술 통제를 제안. 활동 기록 검토 주기는 기록 유형에 따라 합리적이고 적절한 주기로 정함
- 활동 기록은 기록·로그 유형별로 합리적이고 적절한 기간 보관. 현행 6년 보존은 문서에 적용
- 취약점 스캔은 위험분석에 따른 주기 또는 최소 6개월마다 중 더 잦은 쪽으로 수행
- 침투 테스트는 최소 12개월마다 또는 위험분석에 따른 주기 중 더 잦은 쪽으로 수행

개정안 확정 여부와 무관하게, 저장·전송 구간 암호화와 접근 로그 기록은 신규 아키텍처에 선제적으로 반영하는 것이 안전합니다.

## 헬스케어 SaaS 아키텍처 시사점

- **벤더별 BAA 범위 확인**: PHI를 다루는 서비스가 각 벤더의 공식 BAA 범위에 들어가는지 설계 단계에서 확인합니다. AWS는 HIPAA 적격 서비스, Azure는 적용 범위 서비스, Google Cloud는 BAA 인프라 범위와 지원하지 않는 서비스 비활성화를 확인합니다.
- **암호화 기본값화**: 현행 규칙의 addressable 명세와 별개로, 저장·전송 구간 암호화를 기본 아키텍처 요건으로 채택합니다.
- **접근 통제와 감사 로그**: PHI 접근 최소 권한 원칙, MFA, 중앙 집중식 감사 로그(SIEM 연동) 및 보관 정책을 갖춥니다. 관련 아키텍처는 [데이터 보호와 워크로드 보안](../../security/data-protection/) 및 [보안 인시던트 대응](../../security/incident-response/) 참고.
- **HITRUST 인증 고려**: 대상 고객이 HITRUST CSF 인증을 요구하는지 초기부터 확인합니다.
- **하위 벤더 BAA 체인 관리**: 자사가 사용하는 모든 하위 클라우드·SaaS 벤더와 BAA 체결 여부를 계약 관리 차원에서 추적합니다.

## 참고하기

- [HHS HIPAA 공식 페이지](https://www.hhs.gov/hipaa/)
- [HHS Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [AWS HIPAA 컴플라이언스](https://aws.amazon.com/compliance/hipaa-compliance/)
- [Microsoft Azure HIPAA/HITECH](https://learn.microsoft.com/azure/compliance/offerings/offering-hipaa-us)
- [Google Cloud HIPAA 컴플라이언스](https://docs.cloud.google.com/docs/security/compliance/hipaa)
- [HITRUST 규제 준수](https://hitrustalliance.net/regulatory-compliance)
