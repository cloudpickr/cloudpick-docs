---
title: "클라우드 보안 시작하기"
description: "클라우드 보안의 접근 방식과 보호 영역을 구조화하여 보안 섹션의 읽기 가이드를 제공합니다."
---

> 문서 기준: 2026년 12월

## 보안은 "무엇을 보호할지"부터

**자산 식별 → 데이터 분류 → 위협 모델링 → 보호 우선순위 결정** 순서로 접근하세요.

1. **자산 식별** — 무엇을 보호할지 모르면 무엇을 막아야 할지도 모릅니다.
2. **데이터 분류** — 공개 / 내부 / 기밀 / 극비로 등급을 나누고, 각 등급에 맞는 보호 수준을 결정합니다.
3. **위협 모델링** — 누가, 어떤 경로로, 무엇을 노릴 수 있는지 식별합니다.
4. **보호 우선순위** — 가장 큰 영향을 줄 수 있는 위협부터 대응합니다.

## 클라우드 보안 관점의 전환

온프레미스와 클라우드 모두에 다음 보안 관행을 적용할 수 있습니다.

| 기본 접근 | 함께 적용할 관행 |
| --- | --- |
| 경계 방어 (방화벽으로 트래픽 제한) | 제로 트러스트 (리소스 접근 시 검증) |
| 사전 차단 | 감사 로그와 이상 탐지를 활용한 자동 대응 |
| 정기 수동 감사 | 구성과 정책 준수 상태의 지속적 평가 |
| 문서화된 정책 | 코드로 관리하는 정책 (OPA, AWS SCP, Azure Policy) |
| 변경 통제 위원회 | 가드레일 + 자동 차단 (예방적 통제) |

:::note
핵심 메시지: 먼저 무조건 차단하는 것이 아니라, **감사(Audit)로 확인하고, 정책(Policy)으로 막고, 탐지(Detection)로 잡는다**.
:::

## 보호 영역 구조 — 보안 섹션 읽기 가이드

클라우드 보안은 여러 계층으로 구성됩니다. 각 계층에 해당하는 CloudPick 문서를 매핑합니다.

| 계층 | 역할 | CloudPick 문서 |
| --- | --- | --- |
| 거버넌스 & 정책 | 책임 범위, 규정 준수 | [공동 책임 모델](../../about-cloud/shared-responsibility/), [컴플라이언스](../../governance/compliance/) |
| 신원 & 접근 제어 | 누가 무엇을 할 수 있는지 | [IAM 심화](../../security/iam/), [제로 트러스트](../../security/zero-trust/) |
| 네트워크 보안 | 트래픽 격리와 필터링 | [VPC/서브넷](../../networking/vpc-subnet/) |
| 데이터 보호 | 암호화, 키 관리, DLP | [데이터 보호](../../security/data-protection/), [시크릿 관리](../../security/secrets/) |
| 탐지 & 대응 | 위협 탐지, 사고 대응 | [보안 태세 관리](../../security/security-posture/), [사고 대응](../../security/incident-response/) |
| DevSecOps | 파이프라인 보안 | [DevSecOps](../../devops/devsecops/) |
| AI 보안 | 모델/데이터 보호 | [AI 보안](../../security/ai-security/) |

## 보안 성숙도 단계

한 번에 모든 것을 적용하려 하지 마세요. 단계적으로 성숙도를 높여갑니다.

| 단계 | 초점 | 예시 |
| --- | --- | --- |
| 1. 기본 | IAM 최소 권한, MFA, 암호화 기본 | 루트 계정 보호, 기본 암호화 설정 확인 |
| 2. 가시성 | 로깅, 감사, 자산 인벤토리 | AWS CloudTrail 수집 설정, AWS Config와 AWS Security Hub CSPM 활성화 |
| 3. 자동화 | 정책 as Code, 자동 탐지/차단 | SCP, GuardDuty, 자동 격리 |
| 4. 지속적 | 레드팀, 카오스 보안, 위협 인텔리전스 | 침투 테스트, 위협 모델링 정기화 |

## 자주 하는 실수

- **보안 도구부터 도입하고 자산 식별을 건너뜀** — 보호 대상과 중요도를 정의해 Amazon GuardDuty와 Microsoft Defender for Cloud 등의 경보에 대응할 우선순위를 정합니다.
- **모든 것을 한 번에 적용하려 함** — 보안 성숙도 단계를 무시하고 제로 트러스트까지 한꺼번에 도입하려다 아무것도 완성하지 못함
- **기본 감사 로그에만 의존** — AWS CloudTrail 이벤트 기록과 Azure Activity Log는 기본 제공됩니다. 조사에 필요한 이벤트 유형과 보존 기간을 정하고, 필요에 따라 추가 수집과 내보내기를 구성하세요.

## 체크리스트

- [ ] 보호 대상 자산을 식별하고 데이터 분류(공개/내부/기밀/극비)를 완료했는가
- [ ] 모든 계정에서 필요한 감사 이벤트(CloudTrail, Azure Activity Log, Cloud Audit Logs)의 수집과 보존을 확인했는가
- [ ] 보안 성숙도 1단계(IAM 최소 권한, MFA, 기본 암호화)를 먼저 완료했는가

## 참고하기

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [AWS Well-Architected 보안 원칙](https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html)
- [Azure Security Documentation](https://learn.microsoft.com/azure/security/)
- [Google Cloud Security Best Practices](https://cloud.google.com/security/best-practices)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
