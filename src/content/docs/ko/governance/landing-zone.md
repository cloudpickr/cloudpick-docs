---
title: "랜딩존"
description: "멀티 계정 클라우드 기반 설정인 랜딩존의 구성 요소, 벤더별 비교, 도입 순서를 설명합니다."
---

> 문서 기준: 2026년 10월

## 랜딩존이란

랜딩존(Landing Zone)은 멀티 계정 클라우드 환경을 안전하고 일관되게 운영하기 위한 기반 설정입니다. 일반적으로 다음 요소를 포함합니다:

:::note
계정/조직의 기본 개념, 빌링 구조, 쿼타 관리는 [계정과 조직 구조](../../about-cloud/accounts-and-organizations/)를 참고하세요. 이 문서는 그 위에 구축하는 **구현 가이드**입니다.
:::

- **네트워크**: 표준화된 VPC/VNet 구조, 허브-스포크 토폴로지, 연결 정책
- **보안**: 계정 간 보안 경계, 암호화 정책, 위협 탐지
- **로깅**: 중앙 집중식 로그 수집, 감사 추적, 규정 준수 증적
- **가드레일**: 예방적/탐지적 정책으로 조직 전체에 일관된 거버넌스 적용

랜딩존을 통해 새로운 워크로드 계정을 빠르고 안전하게 프로비저닝할 수 있으며, 조직의 보안·규정 준수 요구사항을 자동으로 적용할 수 있습니다.

:::note
랜딩존은 특정 제품 하나가 아니라 계정 구조, 네트워크, 보안, 로깅, 정책을 함께 설계한 운영 기반입니다.
:::

```mermaid
graph TB
    subgraph "랜딩존 구성 요소"
        A[조직 루트] --> B[보안 OU]
        A --> C[공유 서비스 OU]
        A --> D[워크로드 OU]
        B --> B1[로그 아카이브 계정]
        B --> B2[보안 감사 계정]
        C --> C1[네트워크 허브 계정]
        C --> C2[공유 서비스 계정]
        D --> D1[프로덕션 계정]
        D --> D2[개발 계정]
        D --> D3[테스트 계정]
    end
```

## 주요 CSP 랜딩존 비교

| 항목 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| 서비스명 | [AWS Control Tower](https://aws.amazon.com/controltower/) | [Azure Landing Zone](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/) | [Google Cloud Enterprise Foundations Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations) | [OCI Core Landing Zone](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/oci-core-landing-zone.htm) |
| 계정 구조 | AWS Organizations + OU | Management Group + Subscription. [Azure Service Groups](https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/azure-governance--management--microsoft-ignite-2026/4571751)는 기존 계층을 유지하면서 리소스를 논리적으로 그룹화하며, 그룹 생성과 계층·멤버십 관리는 GA입니다. | Organization + Folder + Project | Tenancy + Compartment |
| 가드레일 | Controls (예방적/탐지적/사전 예방적) | Azure Policy | Organization Policy | CIS Benchmark 기반 정책 |
| 네트워크 구성 예시 | VPC + Transit Gateway | Hub-Spoke VNet + Azure Firewall | Shared VPC + Cloud Interconnect | Hub-Spoke VCN + DRG |
| IaC 제공 | Account Factory Customization (CloudFormation), [Account Factory for Terraform](https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html) (AFT) | [Azure Landing Zones IaC Accelerator](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/implementation-options) (Bicep / Terraform) | Terraform 모듈 | Terraform 모듈 |
| 로깅·보안 모니터링 | AWS CloudTrail + Config | Activity Log + Defender for Cloud | Cloud Audit Logs + Security Command Center | Audit + Cloud Guard |

- **가드레일** — 공개 프리뷰에는 Azure Baseline Security Mode(초기 대상은 Azure Storage와 Key Vault), Azure Policy Enrollments(Enroll 모드의 정책 할당에 적용), IP 필터링(요청의 IP 주소 또는 CIDR 범위 기준), Custom Policy Versioning(사용자 지정 정책 정의 및 이니셔티브 대상)이 포함됩니다.
- **가드레일** — Azure Resource Manager MCP 서버도 공개 프리뷰이며, 서버를 통한 요청에도 Azure Policy가 적용됩니다.

## 설계 체크리스트

랜딩존을 설계할 때는 다음 항목을 먼저 정리합니다.

- **조직 구조** — 계정, 구독, 프로젝트, 컴파트먼트를 어떤 기준으로 나눌지 결정합니다.
- **환경 분리** — 운영, 개발, 테스트, 보안, 공유 서비스 계정을 분리합니다.
- **네트워크 경계** — 허브-스포크, 인터넷 진입점, 온프레미스 연결 방식을 정합니다.
- **ID 연동** — 사내 IdP, SSO, MFA, 관리자 권한 부여 방식을 표준화합니다.
- **로깅과 감사** — 모든 계정의 감사 로그를 중앙 저장소로 수집합니다.
- **가드레일** — 금지 리전, 공개 스토리지 차단, 암호화 강제 같은 정책을 자동 적용합니다.

## 도입 순서

| 단계 | 설명 |
| --- | --- |
| 1 | 최소 계정 구조와 중앙 로그 저장소를 먼저 만듭니다. |
| 2 | 네트워크, 보안, IAM 표준을 IaC로 템플릿화합니다. |
| 3 | 신규 워크로드 계정 생성 절차를 자동화합니다. |
| 4 | 정책 위반 탐지와 예외 승인 프로세스를 운영합니다. |

:::caution
랜딩존을 한 번에 완벽하게 만들려고 하면 도입이 지연될 수 있습니다. 중앙 로깅, 관리자 권한 통제, 필수 보안 가드레일부터 시작하고 반복적으로 확장하는 것이 현실적입니다.
:::

## 멀티 계정 VPC 분리 패턴

랜딩존에서 VPC 설계는 핵심 요소입니다. 워크로드별 VPC를 분리하여 보안 경계를 만들고, 공유 서비스는 중앙 VPC에 배치합니다.

### 워크로드별 분리

| 분리 기준 | 예시 | 이유 |
| --- | --- | --- |
| 환경별 | dev / staging / prod VPC | 프로덕션 격리, 실수 방지 |
| 팀/서비스별 | 팀A VPC / 팀B VPC | 보안 경계, 독립적 운영 |
| 규제별 | PCI VPC / 일반 VPC | 규정 준수 범위 최소화 |

### 공유 서비스 VPC

로깅, 보안 도구, DNS, 프록시 등을 중앙 VPC에 배치하고 다른 VPC에서 접근하는 패턴입니다.

### 벤더별 구현

| 벤더 | 계정/프로젝트 분리 | VPC 공유 | 허브 연결 |
| --- | --- | --- | --- |
| AWS | Organizations + OU | RAM으로 서브넷 공유 | Transit Gateway |
| Azure | 구독별 분리 | — | VNet 피어링 또는 Virtual WAN |
| Google Cloud | Organization + Folder + Project | 호스트 프로젝트에서 서브넷 공유 | Network Connectivity Center (VPC spokes) |
| OCI | Compartment 분리 | IAM 정책을 통한 서브넷 이용 | DRG 허브 |

### CIDR 계획

계정/프로젝트 간 IP 대역 충돌을 방지하기 위해 사전에 CIDR 블록을 할당합니다.

- 기존 사설 주소 사용 현황과 향후 연결할 환경을 확인해 계정·환경별로 중복 없는 CIDR 블록을 할당
- AWS VPC 피어링은 중복 CIDR을 허용하지 않으며, Transit Gateway는 중복되는 새 VPC 연결의 경로를 전파하지 않음
- 향후 확장을 고려하여 여유 있게 할당 (서브넷 추가, 새 계정 생성)

네트워크 설계 상세는 [VPC와 서브넷](../../networking/vpc-subnet/)을 참고하세요.

## 랜딩존 도입 체크리스트

- [ ] 조직 구조(OU/폴더/컴파트먼트) 설계를 완료했는가
- [ ] 환경 분리 전략을 결정했는가 (프로덕션/스테이징/개발/보안/공유서비스)
- [ ] 네트워크 토폴로지를 결정했는가 (Hub-Spoke, 중앙 이그레스)
- [ ] 가드레일(예방적/탐지적 정책)을 정의했는가
- [ ] 중앙 로깅 계정을 구성했는가 (CloudTrail/Activity Log 집중)
- [ ] 보안 감사 계정을 분리했는가
- [ ] ID 제공자(IdP)를 연동했는가 (SSO/SAML)
- [ ] 비용 할당 태그 정책을 정의했는가
- [ ] 새 계정 자동 프로비저닝 파이프라인을 구성했는가 (IaC)
- [ ] Break-glass(비상 접근) 절차를 문서화했는가

## 자주 하는 실수

- **CIDR 계획 없이 VPC를 생성** — 주소 범위가 겹치면 피어링이나 중앙 허브 연결을 구성하기 어려워짐
- **중앙 로깅 없이 워크로드 계정부터 생성** — 감사 로그가 각 계정에 분산되어 보안 사고 시 통합 조사가 불가능
- **가드레일 없이 계정을 배포** — 개발자가 실수로 퍼블릭 S3 버킷을 만들거나 금지 리전에 리소스를 생성하는 사고 발생

## 관련 문서

- [IAM 실무 설계와 보안 운영](../../security/iam/)
- [VPC와 서브넷](../../networking/vpc-subnet/)
- [FinOps](../../governance/finops/)

## 2025-2026 랜딩존 진화

### 모듈화: 컨트롤 전용 모델

[AWS Control Tower Landing Zone 4.0](https://docs.aws.amazon.com/controltower/latest/userguide/key-changes-lz-v4.html)은 2025년 11월에 출시되었습니다. 4.0에서는 보안 OU 구조를 직접 관리하고 서비스 통합을 선택할 수 있습니다.

| 이전 | LZ 4.0 이후 |
| --- | --- |
| 보안 OU를 Control Tower가 생성 | 보안 OU를 직접 관리. 통합 계정은 동일한 상위 OU에 배치 |
| Config 및 SecurityRoles 통합이 암묵적으로 활성화 | Config와 SecurityRoles 통합의 활성화 여부를 설정 |
| 랜딩존을 생성할 때 API 매니페스트 필요 | 매니페스트를 생략해 서비스 통합 없이 생성 가능 |

Azure는 Bicep·Terraform용 Azure Verified Modules를, Google Cloud는 Enterprise Foundations Blueprint의 Terraform 모듈을 제공합니다.

### 소버린 랜딩존 (Sovereign Landing Zone)

데이터 주권(Data Sovereignty) 요구가 강화되면서, 데이터 저장뿐 아니라 **처리까지 관할권 내에서 수행**하는 랜딩존이 등장했습니다.

| 벤더 | 솔루션 | 주요 기능 | 시기 |
| --- | --- | --- | --- |
| Microsoft | [Sovereign Public Cloud](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/public/overview-sovereign-public-cloud) | 데이터 레지던시, 기밀 컴퓨팅, Data Guardian | Data Guardian 단계적 배포 |
| Google Cloud | [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview) | 데이터 위치, 키 관리, 인력 접근 제어 | 폴더 방식 GA (2020년 9월) |
| AWS | [AWS European Sovereign Cloud](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/) | 기존 AWS 리전과 독립적으로 운영하는 EU 인프라 | 2026년 1월 GA |
| OCI | [EU Sovereign Cloud](https://docs.oracle.com/en/solutions/learn-about-eusc/index.html) | 다른 OCI 렐름과 격리된 EU 리전 및 운영 | 기존 |

:::note
워크로드에 적용되는 데이터 위치, 처리, 키 관리와 운영자 접근 요건을 각각 확인하세요. EU 감독 당국(ESAs)이 발표한 [2026년 DORA 중요 ICT 제3자 제공자 명단](https://www.eiopa.europa.eu/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation-2026-12-16_en)에는 AWS EMEA, Microsoft Ireland, Google Cloud EMEA가 포함됩니다. Oracle 그룹의 지정 법인은 2027년부터 Oracle EMEA Holdings Limited입니다. 이 지정은 ICT 리스크 감독 대상에 관한 것이며, 데이터·처리 위치 제약은 적용 법률, 계약, 내부 정책에서 따로 확인해야 합니다.
:::

### EU 규제 연계

| 규제 | 랜딩존 영향 |
| --- | --- |
| **[DORA](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng)** (2025년 1월 17일 적용) | 금융기관은 ICT 제3자 리스크를 관리하고, 중요하거나 핵심적인 기능을 지원하는 ICT 서비스에 출구 전략을 마련해야 함 |
| **[NIS2](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)** | 대상 필수·중요 기관의 사이버보안 위험 관리 조치를 국내 이행법에 따라 확인하고 랜딩존 통제와 증적에 매핑 |
| **[EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng)** (제50조 투명성 의무는 2026년 8월 2일부터 적용) | 고위험 AI에 대한 제III장 제1–3절의 적용일은 부속서 III 대상 2027년 12월 2일, 부속서 I 대상 2028년 8월 2일(제6조 제5항 제외). 해당 시스템의 제10조 데이터 거버넌스 요건을 분류·접근 정책에 반영 |

## 참고하기

### AWS

- [AWS Control Tower 문서](https://docs.aws.amazon.com/controltower/)
- [AWS Organizations 문서](https://docs.aws.amazon.com/organizations/)

### Azure

- [Azure Landing Zone 아키텍처](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/)
- [Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/)

### Google Cloud

- [Google Cloud Terraform 청사진](https://docs.cloud.google.com/docs/terraform/blueprints/terraform-blueprints)
- [Enterprise Foundations Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations)

### OCI

- [OCI Landing Zone 문서](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/oci-landing-zones-overview.htm)
- [CIS OCI Benchmark](https://docs.oracle.com/en/solutions/cis-oci-benchmark/)
