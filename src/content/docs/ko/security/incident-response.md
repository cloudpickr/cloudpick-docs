---
title: "보안 사고 대응"
description: "클라우드 환경에서의 보안 사고 대응 절차, 벤더별 도구, 자동화 패턴을 설명합니다."
---

> 문서 기준: 2026년 12월

## 개요

[보안 태세 관리](../../security/security-posture/)로 예방하고 탐지하더라도, 보안 사고는 발생할 수 있습니다. 클라우드 환경에서는 온프레미스와 다른 대응 절차가 필요합니다 — 계정 격리, 토큰 회수, API 기반 증거 보존, 자동 격리 등.

## 대응 흐름

:::caution
보안 사고 대응은 **사고가 발생한 뒤에 준비할 수 없습니다.** 런북(대응 절차서), 역할 분담, 연락 체계, 격리 스크립트를 사전에 작성하고 정기적으로 훈련해야 합니다. 준비 없이 사고를 맞으면 판단 지연, 증거 유실, 피해 확대로 이어집니다.
:::

```mermaid
graph LR
    A[탐지] --> B[분류·심각도 판정] --> C[격리] --> D[증거 보존] --> E[제거·복구] --> F[사후 분석]
```

| 단계 | 활동 | 클라우드 특화 포인트 |
| --- | --- | --- |
| **탐지** | GuardDuty/Defender/SCC 알림, SIEM 상관 분석 | 자동 탐지 서비스 활용 |
| **분류** | 심각도 판정 (Critical/High/Medium/Low), 영향 범위 파악 | 어떤 계정/리전/서비스가 영향받는지 |
| **격리** | 침해된 리소스를 네트워크/권한에서 분리 | SG 변경, IAM 키 비활성화, 역할 세션 차단 |
| **증거 보존** | 포렌식용 데이터 확보 | 디스크 스냅샷, 메모리 덤프, 감사 로그 보존 |
| **제거/복구** | 위협 제거 후 서비스 복구 | 감염 인스턴스 교체 (Immutable), 키 교체 |
| **사후 분석** | 근본 원인 분석, 재발 방지 | 타임라인 재구성, 정책 개선 |

## 클라우드 격리 패턴

### IAM 기반 격리

| 상황 | 조치 | 벤더별 방법 |
| --- | --- | --- |
| **API 키·자격 증명 유출** | 키를 비활성화하고 이미 발급된 세션과 토큰을 별도로 회수 | AWS: Access Key 비활성화 및 관련 역할 세션 취소. Azure: Entra ID 사용자 세션 취소. Google Cloud: 유출된 서비스 계정 키를 비활성화하고, 이미 발급된 단기 자격 증명까지 회수해야 하면 서비스 계정 비활성화 |
| **역할·권한 탈취** | 침해된 주체의 권한을 제한하고 이미 발급된 세션의 차단 여부 확인 | AWS: 역할 세션 취소와 함께 역할 신뢰 정책 수정 또는 SCP·권한 경계로 Deny를 유지(세션 취소는 취소 시점 이전 자격 증명만 차단). Azure: 사용자 접근 차단 및 세션 취소. Google Cloud: 침해된 주체에 부여한 IAM 역할 검토 및 회수 |
| **계정 전체 침해** | 계정·구독·프로젝트 단위로 접근을 제한하고 증거 수집·복구 경로 확보 | 조직 관리 계정과 벤더 지원 채널을 통해 대응. 조치 전에 영향 범위와 복구 권한 확인 |

### 네트워크 기반 격리

| 조치 | 방법 |
| --- | --- |
| **인스턴스 격리** | 인바운드·아웃바운드를 제한하고 기존 연결이 차단됐는지 확인. Amazon EC2에서 보안 그룹만 교체하면 기존에 추적된 연결은 유지될 수 있음 |
| **서브넷 격리** | 서브넷 경계를 통과하는 트래픽을 네트워크 ACL로 제한하고 실제 차단 범위 확인 |
| **DNS 싱크홀** | 악성 도메인을 내부 DNS에서 싱크홀로 리다이렉트 |

:::caution
**격리 중에는 인스턴스 종료 전에 휘발성 증거를 수집하세요.** 메모리와 활성 연결 정보를 수집하고, 디스크는 별도로 스냅샷을 확보합니다. 수집 순서와 격리 범위는 사고의 확산 위험에 맞춰 결정하세요.
:::

## 증거 보존

| 증거 유형 | 수집 방법 | 보존 위치 |
| --- | --- | --- |
| **디스크** | EBS/Managed Disk 스냅샷 | 포렌식 전용 계정의 암호화된 스토리지 |
| **메모리** | 실행 중인 인스턴스에서 사전 검증한 도구로 메모리 수집 (예: AWS Systems Manager Run Command로 수집 도구 실행) | S3/Blob (암호화) |
| **로그** | CloudTrail/Activity Log/Audit Log 보존 기간 연장 | 별도 로그 아카이브 계정 (변조 방지) |
| **네트워크** | VPC Flow Logs, DNS 쿼리 로그 | 장기 보존 스토리지 |
| **타임라인** | 이벤트 시간순 정리 | 사고 대응 문서 |

## 벤더별 사고 대응 도구

| 영역 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **탐지** | GuardDuty | Defender for Cloud | Security Command Center | Cloud Guard |
| **조사** | Amazon Detective, AWS Security Incident Response | Microsoft Sentinel (Defender 포털) | Google Security Operations (Google Unified Security 구성 요소) | Oracle Log Analytics |
| **자동 대응** | EventBridge → Lambda/Step Functions | Microsoft Sentinel 플레이북 (Logic Apps) | Cloud Run functions / Workflows | Events → Functions |
| **포렌식** | 스냅샷 + SSM + Athena (로그 쿼리) | Disk Snapshot + Log Analytics | Disk Snapshot + BigQuery | Block Volume Backup + Logging |
| **로그 장기 보존** | Amazon S3 (Object Lock) | Azure Blob Storage (불변 스토리지) | Cloud Storage (Bucket Lock) | Object Storage (Retention Rules) |

## 사전 준비 사항

사고가 발생하기 **전에** 준비해야 할 것들:

- [ ] **포렌식 전용 계정** — 증거를 격리 보존할 별도 계정/구독/프로젝트
- [ ] **비상 접근(Break-glass) 계정** — 일상 작업에 사용하지 않고, 평소 인증 경로에 장애가 생겨도 접근 가능한지 정기적으로 검증. 사용 시 감사 필수
- [ ] **로그 보존 정책** — 감사 로그(CloudTrail/Activity Log/Audit Log/OCI Audit)를 최소 1년 이상 보존 (변조 방지 설정)
- [ ] **연락 체계** — 보안팀, 경영진, 법무, 벤더 지원 연락처
- [ ] **Runbook** — 사고 유형별 대응 절차 문서화 (IAM 키 유출, 데이터 유출, 랜섬웨어 등)
- [ ] **정기 훈련** — Tabletop Exercise (시나리오 기반 모의 훈련) 분기 1회

## 지속적으로 해야 할 것

- **정기 훈련(테이블탑 연습)** — 분기 1회 이상 시나리오 기반 모의 훈련을 수행하여 대응 역량을 유지합니다.
- **플레이북 업데이트** — 실제 사고나 훈련 후 발견된 개선점을 즉시 플레이북에 반영합니다.
- **사후 분석(Post-mortem) 반영** — 사고 후 근본 원인 분석 결과를 탐지 규칙과 대응 절차에 피드백합니다.

## 자주 하는 실수

- **사고 발생 후에야 런북을 작성** — 사전 준비 없이 사고를 맞으면 판단 지연, 증거 유실, 피해 확대로 이어짐
- **침해된 인스턴스를 즉시 종료** — 메모리와 활성 연결 정보 등 휘발성 증거를 잃을 수 있습니다. 종료하기 전에 필요한 데이터를 수집하세요.
- **기본 감사 로그 보존에 의존** — 로그 유형마다 기본 보존 기간을 확인하고, 조사에 필요한 기간만큼 내보내거나 별도 보존을 설정하세요.

## 체크리스트

- [ ] 사고 유형별 런북(IAM 키 유출, 데이터 유출, 랜섬웨어)을 사전에 작성하고 정기 훈련을 수행하는가
- [ ] 포렌식 전용 계정을 분리하고, 감사 로그를 최소 1년 이상 변조 방지 설정으로 보존하는가
- [ ] Break-glass(비상 접근) 계정을 준비하고, 사용 시 사후 감사 절차가 정의되어 있는가

## 참고하기

### AWS

- [AWS Security Incident Response 사용자 가이드](https://docs.aws.amazon.com/security-ir/latest/userguide/)
- [AWS Security Incident Response 서비스](https://aws.amazon.com/security-incident-response/) — 보안 탐지 결과 자동 모니터링·분류, AI 기반 조사, 격리 지원, 24시간 대응 엔지니어 지원을 제공하는 관리형 서비스

### Azure

- [Azure Security Incident Response](https://learn.microsoft.com/azure/security/fundamentals/incident-response-overview)

### Google Cloud

- [Google Cloud Responding to Security Incidents](https://docs.cloud.google.com/docs/security/incident-response)

### OCI

- [OCI Security Best Practices](https://docs.oracle.com/en-us/iaas/Content/Security/Concepts/security_guide.htm)

### 표준 및 커뮤니티

- [NIST SP 800-61 Rev.3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management (CSF 2.0 Community Profile)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [SANS Incident Handler's Handbook](https://www.sans.org/white-papers/33901/)

:::note
NIST SP 800-61은 2025년 4월에 Rev.3가 최종 발표되었습니다. Rev.3는 기존 "사고 처리 가이드"에서 CSF 2.0과 연계된 "사이버보안 리스크 관리를 위한 인시던트 대응 권장사항" 문서로 전환되었습니다. 새 프레임워크에 맞춰 대응 절차를 점검하세요.
:::
