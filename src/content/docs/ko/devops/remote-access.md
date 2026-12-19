---
title: "원격 접근 관리"
description: "대상 인스턴스에 퍼블릭 IP를 부여하지 않고 접근하는 관리형 서비스를 벤더별로 비교합니다."
---

> 문서 기준: 2026년 9월

## 개요

:::note[선행 지식 및 연결 문서]
네트워크 격리·서브넷 설계는 [VPC와 서브넷](../../networking/vpc-subnet/), 신원·권한 제어는 [IAM](../../security/iam/)을 먼저 참고하세요. 이 문서는 퍼블릭 IP 노출 없이 인스턴스에 접근하는 관리형 원격 접근에 초점을 둡니다.
:::

서버 관리에 SSH나 RDP를 사용합니다. 인터넷에서 직접 접속하는 경우에는 관리 포트 노출과 SSH 키 관리에 주의해야 합니다.

클라우드 벤더는 **에이전트 기반 또는 프록시 기반**의 관리형 접근 서비스를 제공하여, 퍼블릭 IP 없이도 프라이빗 서브넷의 인스턴스에 안전하게 접근할 수 있게 합니다.

## 전통적 접근 vs 관리형 접근

| 항목 | 전통적 (SSH/RDP 직접) | 관리형 서비스 |
| --- | --- | --- |
| **대상 퍼블릭 IP** | 인터넷 직접 접속 시 필요 | 불필요 |
| **포트 개방** | 대상의 SSH/RDP 포트에 클라이언트 접근 허용 | 에이전트는 아웃바운드 연결, 프록시는 대상 포트에 제한된 인바운드 허용 |
| **키 관리** | 호스트 인증 수단을 직접 관리 | 서비스 접근은 IAM 등으로 제어. 호스트 인증은 연결 방식에 따라 별도 적용 |
| **감사 로그** | 호스트 로그 구성 | 접근 감사와 세션 내용 기록을 서비스별로 구성 |
| **네트워크 경로** | 클라이언트 → 대상 | 서비스 채널 또는 관리형 프록시 → 대상 |

## 벤더별 서비스 비교

| 항목 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **서비스명** | [Systems Manager Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html) | [Azure Bastion](https://learn.microsoft.com/azure/bastion/bastion-overview) | [Identity-Aware Proxy (IAP)](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding) | [OCI Bastion](https://docs.oracle.com/en-us/iaas/Content/Bastion/home.htm) |
| **방식** | 에이전트 기반 (SSM Agent) | 프록시 기반 (PaaS) | 프록시 기반 (TCP 포워딩) | 프록시 기반 (관리형 Bastion) |
| **대상 퍼블릭 IP 필요** | 불필요 | 불필요 | 불필요 | 불필요 |
| **대상 인바운드 포트** | 불필요 (서비스 엔드포인트로 아웃바운드 HTTPS) | Bastion에서 대상 SSH/RDP 포트 허용 | IAP에서 대상 TCP 포트 허용 | Bastion 프라이빗 엔드포인트에서 대상 포트 허용 |
| **인증·권한** | IAM 정책 | Azure RBAC + VM 로그인 자격 증명 | IAM으로 터널 접근 제어 + VM 로그인 자격 증명 | IAM으로 세션 제어 + 세션 SSH 키 |
| **세션 로그** | S3/CloudWatch Logs | Azure Monitor | Cloud Audit Logs | OCI Logging |
| **파일 전송** | SSH 세션을 통한 SCP | Standard 이상에서 네이티브 클라이언트 사용 | SCP over IAP 터널 | SSH 터널 경유 |
| **비용** | EC2 세션에 추가 서비스 요금 없음 | Developer 무료, 전용 SKU는 시간 및 데이터 전송 과금 | Google Cloud 내 기본 IAP는 무료 | Bastion 자체는 무료 |

## 핵심 차이점

**AWS Systems Manager Session Manager** — 관리형 노드에 SSM Agent, 필요한 IAM 권한과 서비스 엔드포인트 연결을 구성합니다. 포트 포워딩으로 RDS 등 관리형 노드에서 연결할 수 있는 다른 리소스에도 접근할 수 있습니다. 기존 Session Manager 콘솔 페이지는 2026년 12월 31일 지원 종료 예정이며, 세션 시작·기록 조회·기본 설정은 Systems Manager 통합 콘솔에서 사용할 수 있습니다.

**Azure Bastion** — Azure Portal에서 브라우저로 SSH/RDP 세션을 열 수 있습니다. Premium SKU는 Bastion 자체에도 퍼블릭 IP를 할당하지 않는 프라이빗 전용 배포를 지원합니다.

**Google Cloud Identity-Aware Proxy (IAP)** — TCP 포워딩으로 대상 VM의 SSH/RDP 등 허용된 TCP 포트에 연결합니다. 웹 애플리케이션 접근 제어에도 IAP를 사용할 수 있습니다.

**OCI Bastion** — 세션 생성 시 TTL(최대 3시간)을 지정합니다. TTL이 지나면 해당 세션을 사용할 수 없습니다.

:::note
**VPN 의존도 축소:** AWS Verified Access가 HTTP(S) 외에 TCP/SSH/RDP/DB 프로토콜까지 지원하면서, 지원 대상 프로토콜에 대해 VPN 의존도를 크게 줄일 수 있습니다. 각 벤더의 ZTNA 서비스 비교는 [제로 트러스트](../../security/zero-trust/)를 참고하세요.
:::

## 실무 권장 사항

### 접근 빈도와 운영 성숙도

인스턴스에 직접 접근(쉘 로그인)하는 빈도는 운영 성숙도의 지표입니다. 접근이 잦을수록 자동화가 부족하다는 신호입니다.

| 성숙도 단계 | 쉘 접근 빈도 | 특징 |
| --- | --- | --- |
| **Level 1 — 수동 운영** | 매일, 수시 | 로그 확인·설정 변경·배포를 수동으로 수행. 서버에 상주하는 패턴 |
| **Level 2 — 부분 자동화** | 주 수회 | CI/CD로 배포 자동화, 모니터링 대시보드 구축. 장애 시에만 접근 |
| **Level 3 — 관찰가능성 기반** | 월 수회 | 로그/메트릭/트레이스가 중앙화되어 대부분 콘솔에서 해결. 예외적 디버깅만 접근 |
| **Level 4 — Immutable/Serverless** | 거의 없음 | 인스턴스 교체로 문제 해결. 쉘 접근 자체가 보안 이벤트로 간주 |

쉘 접근을 줄이려면 다음을 자동화해야 합니다 (목표: Level 3 이상):

| 쉘에서 하던 일 | 대체 방법 |
| --- | --- |
| 로그 확인 (`tail -f`) | [모니터링](../../devops/monitoring/) 중앙화 (CloudWatch Logs / Azure Monitor / Cloud Logging) |
| 설정 파일 수정 | [구성 관리 서비스](../../security/secrets/) (Parameter Store, App Configuration) + 동적 리로드 |
| 패키지 설치/업데이트 | [Patch Manager](../../devops/patch-and-vulnerability/) + 골든 이미지 파이프라인 |
| 서비스 재시작 | Run Command 또는 Auto Scaling 인스턴스 교체 |
| 디스크 정리 | CloudWatch Agent 알림 + 자동 스크립트 (EventBridge → Lambda) |
| 디버깅 (strace, tcpdump) | [관찰가능성](../../devops/observability/) 도구로 대부분 해결. 불가피한 경우만 세션 접근 |

:::note
"**서버에 들어가야 할 일이 생기면, 그것을 자동화할 기회**" 로 보세요. 접근 로그를 주기적으로 리뷰하여 반복되는 접근 사유를 파악하고, 해당 작업을 자동화하면 접근 빈도가 자연스럽게 줄어듭니다.
:::

### 접근 제어 정책 설계

쉘 접근을 완전히 없앨 수는 없으므로, **누가, 언제, 어떤 조건에서** 접근할 수 있는지 정책을 설계합니다.

| 정책 항목 | 권장 |
| --- | --- |
| **상시 접근 권한** | 부여하지 않음. Just-In-Time (JIT) 방식으로 필요 시 요청 → 승인 → 시간 제한 부여 |
| **프로덕션 접근** | 최소 2인 승인 (Dual Control). 세션 녹화 필수 |
| **개발/테스트 접근** | 팀 단위 자율, 단 로그 기록 |
| **비상 접근 (Break-glass)** | 사전 정의된 긴급 역할. 사후 감사 필수. 24시간 내 사유 기록 |
| **접근 리뷰** | 월 1회 접근 로그 리뷰. 불필요한 접근 패턴 식별 → 자동화 |

**JIT 접근 구현 예시:**

- **AWS** — Systems Manager Just-in-time node access에서 노드 접근 요청과 승인 정책을 구성
- **Azure** — Privileged Identity Management (PIM)에서 역할 활성화 기간을 제한하고 필요 시 승인 요구
- **Google Cloud** — PAM (Privileged Access Manager) — Just-In-Time 접근 요청/승인
- **OCI** — IAM 정책으로 Bastion 세션을 생성할 수 있는 사용자를 제한하고 세션 TTL 지정(최대 3시간)

### 접근 방식 선택 기준

| 상황 | 권장 |
| --- | --- |
| 일상적 운영 (로그 확인, 설정 변경) | 관리형 서비스 사용 |
| 긴급 장애 대응 | 관리형 서비스 + 사전 권한 설정 (break-glass) |
| 대량 서버 명령 실행 | AWS Run Command / Azure Run Command |
| 개발/테스트 환경 임시 접근 | IAP 터널 또는 Session Manager 포트 포워딩 |
| 규정상 SSH 키 사용 필수 | OCI Bastion (SSH 키 기반 세션) |

### 보안 강화 팁

- **MFA 강제** — 세션 시작 시 MFA를 요구하도록 IAM 정책 설정
- **세션 시간 제한** — 유휴 타임아웃과 최대 세션 시간 설정
- **로그 중앙화** — 모든 세션 로그를 SIEM으로 전송하여 이상 접근 탐지
- **최소 권한** — 특정 인스턴스/태그에만 접근 가능하도록 정책 범위 제한
- **네트워크 분리** — 관리형 서비스를 사용하더라도 프라이빗 서브넷 유지

### 세션 로깅과 감사 추적

쉘 접근은 **누가, 언제, 어떤 인스턴스에서, 무엇을 실행했는지** 기록해야 합니다. 감사 대응과 사고 분석의 핵심 증거입니다.

**두 가지 레이어의 로그가 필요합니다:**

1. **API/관리 레이어** — "세션을 시작/종료한 행위" 자체의 기록 (누가, 언제, 어디에)
2. **세션 레이어** — "세션 안에서 실행한 명령과 출력" 기록 (무엇을 했는지)

| 벤더 | API/관리 로그 | 세션 내용 로그 | 저장 위치 |
| --- | --- | --- | --- |
| AWS | **CloudTrail** (`StartSession`, `TerminateSession`, `SendCommand`) | Session Manager 세션 로깅 (명령 입출력 스트림) | CloudTrail → S3, 세션 로그 → S3/CloudWatch Logs |
| Azure | **Activity Log** (Bastion 연결 이벤트) | Bastion 진단 로그 (연결 메타데이터) | Log Analytics Workspace |
| Google Cloud | **Cloud Audit Logs** (IAP 터널 생성/종료) | OS Login 감사 로그 (메타데이터만, 명령 내용 미기록) | Cloud Logging |
| OCI | **Audit Log** (Bastion 세션 생성/만료) | OCI Logging (세션 메타데이터) | OCI Logging / Object Storage |

**CloudTrail 연계 (AWS 예시):**

CloudTrail은 세션 접근의 "관리 행위"를 자동으로 기록합니다:

- `StartSession` — 누가 어떤 인스턴스에 세션을 열었는지 (사용자 ARN, 인스턴스 ID, 시간)
- `TerminateSession` — 세션 종료 시점
- `SendCommand` (Run Command) — 원격 명령 실행 기록 (명령 내용 포함)
- 이 이벤트들은 [보안 태세 관리](../../security/security-posture/)의 GuardDuty/Security Hub와 연동하여 비정상 패턴을 자동 탐지할 수 있습니다

**로깅 설정 체크리스트:**

- [ ] API 감사 로그 활성화 확인 (CloudTrail/Activity Log/Audit Logs — 대부분 기본 활성)
- [ ] 세션 내용 로깅 활성화 (AWS: Session Manager Preferences에서 S3/CloudWatch 설정)
- [ ] 명령 입출력 기록 활성화 (AWS는 기본 비활성, 명시적으로 켜야 함)
- [ ] 로그 보존 기간 설정 (규정 준수 요건에 따라 1년–7년)
- [ ] 로그 암호화 (KMS/Key Vault로 저장 시 암호화)
- [ ] 로그 변조 방지 (S3 Object Lock, Immutable Storage 등)
- [ ] SIEM 연동 (이상 패턴 탐지: 비정상 시간대 접근, 대량 명령 실행, 미승인 인스턴스 접근)

:::caution
**AWS Session Manager는 기본적으로 명령 입출력을 기록하지 않습니다.** Session Manager Preferences에서 S3 또는 CloudWatch Logs로의 로깅을 명시적으로 활성화해야 합니다. 활성화하지 않으면 CloudTrail에 "누가 접속했는지"만 남고 "무엇을 했는지"는 남지 않습니다.
:::

## 자주 하는 실수

- **SSH 22번 포트를 0.0.0.0/0으로 개방** — 인터넷에 관리 포트를 노출하지 마세요. 프록시 방식에서는 벤더가 지정한 연결 출발지에서만 대상 포트에 접근하도록 제한하세요.
- **공용 SSH 키를 여러 팀원이 공유** — 누가 접속했는지 식별이 불가능합니다. IAM 기반 인증으로 개인별 접근을 추적하세요.
- **세션 로깅을 활성화하지 않음** — 사고 발생 시 "누가 무엇을 했는지" 증거가 없습니다. AWS Session Manager는 기본 비활성이므로 명시적으로 켜야 합니다.

## 체크리스트

- [ ] 프로덕션 인스턴스에 퍼블릭 IP 없이 관리형 서비스(Session Manager/Bastion/IAP)로만 접근하는가?
- [ ] 프로덕션 접근 시 JIT(Just-In-Time) 승인 워크플로가 적용되어 있는가?
- [ ] 모든 세션의 명령 입출력이 로깅되고, 보존 기간이 규정 준수 요건을 충족하는가?

## 참고하기

### AWS

- [AWS Systems Manager Session Manager 문서](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html)
- [AWS Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html)

### Azure

- [Azure Bastion 문서](https://learn.microsoft.com/azure/bastion/bastion-overview)
- [Azure Run Command](https://learn.microsoft.com/azure/virtual-machines/run-command-overview)

### Google Cloud

- [Google Cloud IAP TCP 포워딩 문서](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)

### OCI

- [OCI Bastion 문서](https://docs.oracle.com/en-us/iaas/Content/Bastion/home.htm)
- [OCI Bastion IAM 정책](https://docs.oracle.com/en-us/iaas/Content/Bastion/Reference/bastionpolicyreference.htm)
