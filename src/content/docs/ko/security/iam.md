---
title: "IAM 실무 설계와 보안 운영"
description: "IAM 실무 설계, 인증 방식, 권한 모델, 최소 권한 도구, 장기 자격 증명 위험을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

이 문서는 IAM의 **실무 운영**에 집중합니다 — 자격 증명 선택, ID 유형별 적용, 최소 권한 실천, 보안 점검.

:::note
벤더별 제품 비교, 인증 방식, 권한 모델 개요는 [IAM 개요](../../about-cloud/iam-overview/)를 참고하세요.
:::

## 자격 증명의 종류

클라우드에서 인증하는 방법은 크게 3가지입니다. **어떤 ID에 어떤 자격 증명을 쓰느냐**가 보안의 핵심입니다.

| 방식 | 특징 | 적합한 대상 |
| --- | --- | --- |
| **장기 자격 증명** (Access Key, API Key) | 오래 유효할 수 있어 유출 시 노출 기간이 길어질 수 있음 | ❌ 가능하면 사용하지 말 것 |
| **역할 기반 임시 자격 증명** (IAM Role, Managed Identity) | 자동 발급/만료. 코드에 시크릿 불필요 | ✅ 기기/서비스 (워크로드) |
| **페더레이션** (OIDC, SAML, Workload Identity) | 외부 IdP 토큰을 클라우드 권한으로 교환 | ✅ 사람(SSO), 서드파티, CI/CD |

:::caution
**원칙:** 사람은 SSO + MFA + 페더레이션, 서비스는 역할 기반 임시 자격 증명, 서드파티는 페더레이션 + 시간 제한. 장기 키는 최후의 수단입니다.
:::

:::danger
**장기 키가 위험한 이유:** Git 저장소·로그·환경변수에 노출되면 즉시 악용 가능. 퇴사자 키가 회수되지 않으면 외부에서 계속 접근 가능. 교체를 자동화하지 않으면 수년간 같은 키가 사용됩니다.
:::

:::tip
**역할 기반 인증의 장점:** 토큰이 자동 발급/만료되어 유출 시 피해가 제한됩니다. 코드에 시크릿을 넣을 필요가 없고, 교체도 자동으로 이루어져 관리 부담이 없습니다.
:::

## ID 유형별 적용

IAM에서 관리하는 ID는 크게 3가지입니다. 각각 생성/권한 부여/회수 방법이 다릅니다.

### 사람 (직원/계약직)

| 라이프사이클 | 해야 할 일 | 벤더별 방법 |
| --- | --- | --- |
| **입사** | 계정 생성 + 그룹 배정 + MFA 강제 | AWS: Identity Center에서 사용자 생성 또는 외부 IdP(Okta, Microsoft Entra ID) 연동. Azure: Entra ID 사용자 생성. Google Cloud: Cloud Identity 또는 Workspace. OCI: Identity Domain 사용자 생성 |
| **부서 이동** | 기존 그룹 제거 + 새 그룹 배정 | 그룹 기반 권한이면 그룹만 변경. 개별 정책 부여했다면 수동 정리 필요 |
| **퇴사** | 계정 비활성화 → 세션 무효화 → 일정 기간 후 삭제 | 계정 삭제 전에 감사에 필요한 식별 정보와 활동 기록 보존 |
| **정기 검토** | 미사용 계정/과다 권한 탐지 | AWS: Access Analyzer, Azure: Access Reviews, Google Cloud: IAM Recommender |

**실무 원칙:**
- 개별 사용자에게 직접 정책을 붙이지 말 것 → **그룹 기반** 권한 관리
- 콘솔 접근은 **SSO + MFA** 필수
- 퇴사 프로세스에 "클라우드 계정 비활성화"를 HR 체크리스트에 포함

### 기기/서비스 (워크로드)

EC2, Lambda, 컨테이너, CI/CD 파이프라인 등 **사람이 아닌 워크로드**에 권한을 부여하는 방법입니다.

| 벤더 | 권장 방식 | 설명 |
| --- | --- | --- |
| AWS | **IAM Role** (Instance Profile, Task Role, Execution Role) | EC2/ECS/Lambda에 역할을 연결하면 임시 자격 증명이 자동 주입됨. AI 에이전트·워크로드용으로 기존 IAM 역할 위에 SPIFFE 호환 검증 가능 ID를 부여하는 IAM for agents(Preview, 2026-12-01; Amazon EKS·Bedrock AgentCore Runtime/Gateway 지원)도 제공 |
| Azure | **Managed Identity** (System-assigned / User-assigned) | VM·App Service·Azure Functions에서 토큰 발급. AI 에이전트 전용 ID에는 Microsoft Entra Agent ID(GA) 사용 가능 |
| Google Cloud | **연결된 서비스 계정** / Workload Identity Federation for GKE | GKE 워크로드는 키 파일 없이 인증. Agent Identity로 에이전트 자체 ID를 사용해 외부 서비스 및 Cloud Run·GKE 워크로드에 인증 가능(GA). GKE에서 실행되는 에이전트용 Agent Identity도 GA |
| OCI | **Instance Principal / Resource Principal** | Compute/Function에 동적 그룹 매칭으로 권한 부여 |

**절대 하지 말 것:**
- Access Key/Service Account Key를 환경변수나 코드에 하드코딩
- 하나의 서비스 계정을 여러 워크로드가 공유 (권한 분리 불가)

**해야 할 것:**
- 워크로드별 별도 역할/ID 생성 (최소 권한 적용 가능)
- CI/CD 파이프라인은 OIDC Federation으로 임시 자격 증명 발급 (GitHub Actions → AWS Role 등)

:::danger
**Azure MFA 의무화 2단계** — 2025년 10월 1일부터 사용자 계정의 Azure 리소스 생성·수정·삭제에 MFA가 단계적으로 적용되기 시작했습니다. 읽기는 제외됩니다. 자동화에는 워크로드 ID를 사용하세요. [Microsoft 안내](https://learn.microsoft.com/entra/identity/authentication/concept-mandatory-multifactor-authentication)
:::

### 서드파티 (외부 파트너/SaaS/벤더)

외부 조직이나 SaaS 서비스에 우리 클라우드 리소스 접근을 허용해야 할 때입니다.

| 시나리오 | 권장 방법 | 주의사항 |
| --- | --- | --- |
| **외부 SaaS가 우리 S3/Blob 접근** | Cross-account Role (AWS), Service Principal + RBAC (Azure), Workload Identity Federation (Google Cloud) | 외부 계정 ID를 신뢰 정책에 명시. 와일드카드(`*`) 금지 |
| **파트너사 엔지니어가 콘솔 접근** | 별도 역할 생성 + 시간 제한 + MFA 강제 | 상시 접근 금지. JIT 방식으로 필요 시에만 활성화 |
| **감사/컨설팅 업체** | 읽기 전용 역할 + 특정 리소스만 | 전체 계정 읽기 권한 부여 금지. 필요한 서비스만 |
| **CI/CD 외부 서비스 (GitHub Actions 등)** | OIDC Federation (키 없이 토큰 교환) | 장기 키 대신 OIDC 사용. 리포지토리/브랜치 조건 제한 |

**벤더별 외부 접근 메커니즘:**

| 벤더 | 크로스 계정/테넌트 | 외부 IdP 연동 |
| --- | --- | --- |
| AWS | Cross-account IAM Role (신뢰 정책에 외부 계정 ID 지정). [IAM Cross Organization Delegation and Access (CODA)](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-crossorgdelegationaccess/)로 고객이 승인한 기간 동안 조직 간 접근 위임. 사용하려면 AWS Support를 통해 신청 | OIDC/SAML Federation, IAM Identity Center, IAM Credential Broker (Public Preview, 2026-11-29; 외부 SaaS·타 클라우드 접근용) |
| Azure | B2B Collaboration (Entra ID 게스트), Lighthouse (MSP용) | Entra External ID, Workload Identity Federation |
| Google Cloud | Cross-project IAM binding, Workload Identity Pool | Workforce Identity Federation, Workload Identity Federation |
| OCI | Cross-tenancy Policy (`define tenancy`), Identity Domain Federation | SAML/OIDC Federation |

:::caution
**서드파티 접근의 핵심 원칙:** 장기 키를 공유하지 말 것. 역할 기반 임시 접근 + 최소 권한 + 시간 제한 + 감사 로그. 계약 종료 시 즉시 신뢰 관계 제거.
:::

## 최소 권한 실천 도구

최소 권한 원칙을 지키려면, 실제 사용되는 권한을 모니터링하고 불필요한 권한을 지속적으로 제거해야 합니다. IAM 이상 행위 탐지(비정상 API 호출 등)는 [보안 태세 관리](../../security/security-posture/)의 위협 탐지 서비스와 연동됩니다.

| 벤더 | 제품 | 기능 |
| --- | --- | --- |
| AWS | IAM Access Analyzer | 미사용 역할·권한 탐지. CloudTrail 활동에서 검토용 정책 생성. [role manager를 비활성화한 계정에 120일간 미사용 액세스 분석기를 무료로 제공(계정당 1회)](https://aws.amazon.com/about-aws/whats-new/2026/12/iam-extends-no-cost-analyzer/) |
| AWS | CloudTrail | 기본 이벤트 기록은 관리 이벤트를 표시. 데이터 이벤트는 별도 수집 설정 필요 |
| Azure | Entra ID Governance (Access Reviews) | 접근 권한 검토를 정기적으로 실행하고 검토 결과를 적용 |
| Google Cloud | IAM Recommender | 미사용 권한 탐지 + 축소 권장 |
| Google Cloud | Policy Analyzer | 누가 어떤 리소스에 접근 가능한지 분석 |

### 실천 가이드

- 업무 수행에 필요한 최소 권한으로 시작하고, 실제 사용 기록을 검토해 불필요한 권한을 줄입니다.
- 정기적으로(분기별) 미사용 역할과 권한을 검토합니다.
- 서비스 간 접근은 장기 자격 증명(Access Key) 대신 역할(Role)/관리 ID를 사용합니다.

## 멀티클라우드 통합 자격 증명 (Identity Federation)

여러 클라우드를 사용할 때 각 벤더에 별도 계정을 만들면 관리가 파편화됩니다. **하나의 IdP(Identity Provider)로 모든 클라우드에 SSO(Single Sign-On)를 구성**하는 것이 멀티클라우드 IAM의 출발점입니다.

| 접근 방식 | 설명 | 도구 |
| --- | --- | --- |
| **중앙 IdP + Federation** | 하나의 IdP에서 인증 후 각 클라우드에 SAML/OIDC로 연동 | Microsoft Entra ID, Okta, Google Workspace |
| **AWS Identity Center** | AWS 전용 SSO. [인스턴스당 외부 SAML 2.0 IdP 최대 3개 연동](https://aws.amazon.com/about-aws/whats-new/2026/12/iam-identity-center-multiple-idps/)에는 SCIM 프로비저닝 필요 | AWS IAM Identity Center |
| **크로스 클라우드 워크로드 ID** | 서비스 간 인증을 장기 키 없이 처리 | OIDC Federation, Workload Identity |
| **외부 SaaS·타 클라우드 자격 증명 중개** | 앱·에이전트가 Snowflake·Databricks·Salesforce 및 Azure·GCP 서비스에 접근할 때 앱마다 OAuth·자격 증명 처리를 다시 만들지 않도록 중개 (Public Preview, 2026-11-29) | AWS IAM Credential Broker (Public Preview) |

:::note
중앙 IdP를 사용하더라도 클라우드별 권한과 감사 기록을 검토하세요.
:::

## IAM 보안 점검 체크리스트

- [ ] 루트/전역 관리자 계정에 MFA를 설정했는가
- [ ] 일상 작업에 루트 계정을 사용하지 않는가
- [ ] 장기 자격 증명(Access Key)을 사용하는 서비스가 없는가 (역할 기반으로 전환)
- [ ] 90일 이상 미사용 계정/역할을 비활성화했는가
- [ ] 과도한 권한(AdministratorAccess 등)을 가진 사용자가 없는가
- [ ] 서비스 간 접근은 역할/Managed Identity/Instance Principal을 사용하는가
- [ ] 외부 접근(서드파티)에 시간 제한과 조건을 설정했는가
- [ ] CloudTrail/Activity Log/Audit Log가 활성화되어 있는가
- [ ] 정기적(분기별) 권한 리뷰를 수행하는가
- [ ] 퇴사자 계정 비활성화가 HR 프로세스에 포함되어 있는가
- [ ] 멀티클라우드 사용 시 중앙 IdP로 SSO를 구성했는가

## 자주 하는 실수

- **개별 사용자에게 직접 정책을 부여** — 그룹 기반 관리를 하지 않아 퇴사/이동 시 권한 정리가 누락되고 과다 권한이 누적됨
- **CI/CD에 장기 Access Key 사용** — OIDC Federation 대신 장기 키를 시크릿에 저장하여 유출 시 즉시 악용 가능
- **기록 보존 전에 퇴사자 계정을 삭제** — 계정을 비활성화하고 조직 정책에 따라 감사 기록을 보존한 후 삭제합니다.

## 참고하기

### AWS

- [AWS IAM 문서](https://docs.aws.amazon.com/ko_kr/iam/)
- [IAM Identity Center 문서](https://docs.aws.amazon.com/ko_kr/singlesignon/)
- [IAM Access Analyzer](https://docs.aws.amazon.com/ko_kr/IAM/latest/UserGuide/what-is-access-analyzer.html)
- [IAM 모범 사례](https://docs.aws.amazon.com/ko_kr/IAM/latest/UserGuide/best-practices.html)
- [Well-Architected — 권한 지속 축소](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_permissions_continuous_reduction.html)

### Azure

- [Microsoft Entra ID 문서](https://learn.microsoft.com/ko-kr/entra/identity/)
- [Azure RBAC 문서](https://learn.microsoft.com/ko-kr/azure/role-based-access-control/)
- [Entra ID Governance](https://learn.microsoft.com/ko-kr/entra/id-governance/)
- [Conditional Access](https://learn.microsoft.com/ko-kr/entra/identity/conditional-access/)

### Google Cloud

- [Cloud IAM 문서](https://cloud.google.com/iam/docs)
- [IAM 역할 추천](https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview)
- [Policy Analyzer](https://cloud.google.com/policy-intelligence/docs/analyze-iam-policies)
- [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation)

### OCI

- [OCI IAM 문서](https://docs.oracle.com/en-us/iaas/Content/Identity/home.htm)
- [OCI Identity Domains](https://docs.oracle.com/en-us/iaas/Content/Identity/domains/overview.htm)
- [OCI 정책 구문](https://docs.oracle.com/iaas/Content/Identity/policyreference/policyreference.htm)
