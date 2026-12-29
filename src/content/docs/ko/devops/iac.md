---
title: "코드로 관리하는 인프라 (IaC)"
description: "IaC 개념, 벤더 네이티브/멀티클라우드 도구 비교, Terraform 상태 관리와 모듈 설계를 다룹니다."
---

> 문서 기준: 2026년 12월

## 개요

콘솔에서 직접 변경하면 같은 환경을 재현하고 변경 의도를 추적하기 어렵습니다. CLI 스크립트의 재실행이 안전하려면 현재 상태 확인과 중복 실행 처리를 설계해야 합니다.

**IaC** (Infrastructure as Code)는 인프라의 원하는 상태를 코드로 정의하여, 버전 관리, 코드 리뷰, 자동 배포, 변경 추적을 가능하게 합니다. 온프레미스에서 서버 설정을 문서로 관리하던 것을, 실행 가능한 코드로 대체하는 것입니다.

| 방식 | 문제 | IaC로 해결 |
| --- | --- | --- |
| 콘솔 클릭 | 수동 절차 재현과 변경 의도 추적이 어려움 | 실행 가능한 구성의 버전 관리 |
| CLI 스크립트 | 상태 확인과 멱등성을 별도로 구현해야 함 | 선언형 도구가 현재 구성과 목표 구성의 차이를 계획 |
| 수동 문서화 | 문서와 실제가 불일치할 수 있음 | 코드에서 원하는 상태를 정의 |

### 명령형 vs 선언형

- **명령형** (Imperative) — "이것을 만들어라, 저것을 삭제해라" 순서대로 실행. CLI 스크립트.
- **선언형** (Declarative) — 원하는 상태를 정의합니다. 도구가 실제 상태와 비교해 필요한 변경을 계획합니다.

## 제품 비교

### 벤더 네이티브 IaC

| 벤더 | 제품 | 언어/형식 | 비고 |
| --- | --- | --- | --- |
| AWS | CloudFormation | YAML, JSON | AWS 전용. 스택 단위 관리 |
| AWS | AWS CDK (Cloud Development Kit) | TypeScript, JavaScript, Python, Java, Go, C# | 프로그래밍 언어로 CloudFormation 템플릿 생성 |
| Azure | Bicep | Bicep DSL | ARM Template의 간결한 대안 |
| Azure | ARM Templates | JSON | Azure Resource Manager의 선언형 템플릿 |
| Google Cloud | Infrastructure Manager / Config Connector | HCL (Terraform) / K8s YAML | 관리형 Terraform(지원 종료된 Deployment Manager의 후속) 및 K8s 기반 관리 |
| OCI | OCI Resource Manager | HCL (Terraform) | Terraform 기반. OCI 네이티브 관리형 |

### 멀티클라우드 IaC

| 제품 | 언어 | 비고 |
| --- | --- | --- |
| Terraform / OpenTofu | HCL (HashiCorp Configuration Language) | 프로바이더로 여러 클라우드 관리. 안정 계열: Terraform 1.17 / OpenTofu 1.13 |
| Pulumi | TypeScript, JavaScript, Python, Go, .NET, Java, YAML | 일반 프로그래밍 언어와 YAML 지원. Pulumi Agents에 내장 에이전트 Neo 제공 |
| Crossplane | Kubernetes YAML | Kubernetes API를 확장해 클라우드 리소스와 조합형 API를 관리 |

### 통합 리소스 관리 API

IaC 도구는 벤더의 관리 API로 리소스를 조회하고 변경합니다. 지원되는 리소스에는 공통 인터페이스를 사용할 수 있습니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | Cloud Control API | 지원되는 AWS·서드파티 리소스 유형에 공통 CRUD-L 제공. Terraform AWSCC 프로바이더에서 사용 |
| Azure | Azure Resource Manager (ARM) REST API | Azure 리소스 관리 계층. AzAPI Terraform 프로바이더에서 직접 호출 |
| Google Cloud | Infrastructure Manager API / Kubernetes API | 관리형 Terraform 실행 또는 Config Connector를 통한 Kubernetes 리소스 조정 |
| OCI | OCI Resource Manager API | Terraform State 관리 + 리소스 프로비저닝 API |

Terraform에서 AWSCC 프로바이더를 사용할 때는 해당 리소스 유형이 Cloud Control API를 지원하는지 확인하세요.

## 핵심 차이점

**AWS CloudFormation / CDK** — CDK는 프로그래밍 언어의 조건문, 반복문, 추상화를 활용해 CloudFormation 템플릿을 생성합니다. CDK Mixins는 2026년 3월 정식 출시되어 재사용 가능한 구성을 합성할 수 있습니다. CDK v2의 Construct Library와 CLI는 별도 패키지입니다. CloudFormation [스택 별칭](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html)(2026년 12월)을 쓰면 스택과 리소스를 다시 만들지 않고 기존 스택에 새 이름을 하나 붙일 수 있습니다. 원래 이름도 계속 쓸 수 있지만, 스택 생성과 StackSets 작업에는 별칭을 쓸 수 없습니다.

**Azure Bicep** — ARM Template의 복잡한 JSON을 간결한 DSL로 대체합니다. VS Code 확장으로 자동 완성과 검증을 제공합니다.

**Terraform** — 프로바이더를 사용해 하나의 언어(HCL)로 AWS, Azure, Google Cloud 등의 리소스를 관리합니다. 관리 대상과 실제 리소스의 매핑은 상태에 저장됩니다.

**OpenTofu** — Terraform의 MPL-2.0 오픈소스 포크이자 CNCF Sandbox 프로젝트입니다. 상태 암호화와 조기 변수 평가를 지원합니다. 마이그레이션 전에는 모듈과 프로바이더 호환성을 확인하세요.

**OCI Resource Manager** — Terraform 기반의 관리형 IaC 서비스로, 상태 파일 관리와 리소스 프로비저닝을 OCI 콘솔에서 통합 운영할 수 있습니다.

## Terraform 상태 관리

Terraform은 상태를 구성된 백엔드에 저장합니다. 기본 로컬 백엔드의 파일 이름은 `terraform.tfstate`입니다. 상태는 다음 역할을 합니다.

- **리소스 매핑** — 코드의 리소스를 실제 클라우드 리소스 ID와 연결
- **의존성 메타데이터** — 구성에서 리소스를 제거한 뒤에도 삭제 순서를 판단하는 데 사용
- **속성 캐시** — 조회한 리소스 속성을 상태에 기록. 기본 `plan`은 실제 리소스를 다시 조회

### 로컬 vs 원격 백엔드

:::caution
`terraform.tfstate` 파일에는 리소스 ID, IP 등이 담겨 있으며, 시크릿이 **평문으로 저장**될 수 있습니다. 로컬에 저장하지 말고 반드시 **원격 백엔드를 사용**하고, 상태 파일 접근 권한을 최소화하세요.
:::

| 방식 | 장점 | 단점 |
| --- | --- | --- |
| **로컬 상태** | 설정 간단 | 공유와 복구를 별도 관리. 시크릿이 평문으로 저장될 수 있음 |
| **원격 백엔드** | 상태 공유. 잠금, 암호화, 버전 관리는 백엔드와 설정에 따라 지원 | 초기 설정 필요 |

### 원격 백엔드 옵션

| 백엔드 | 사용 사례 |
| --- | --- |
| **Amazon S3** | 상태 저장 및 `use_lockfile`로 잠금. DynamoDB 기반 잠금은 사용 중단 예정(deprecated) |
| **Azure Storage** | Azure 환경. Blob Storage + Lease 기반 잠금 |
| **GCS** | Google Cloud 환경. 객체 버전 관리로 이력 추적 |
| **OCI Resource Manager** | OCI에서 Terraform 상태와 작업 실행을 관리하는 서비스 |
| **HCP Terraform** | 멀티클라우드. UI, 정책, 팀 관리 통합 |

## 모듈 설계 모범사례

Terraform 모듈은 재사용 가능한 인프라 단위입니다.

### 계층 구조

```text
environments/
├── dev/
│   └── main.tf       # 모듈 호출
├── staging/
│   └── main.tf
└── prod/
    └── main.tf

modules/
├── vpc/              # 범용 VPC 모듈
├── eks-cluster/      # EKS 클러스터 모듈
└── rds-instance/     # RDS 모듈
```

### 모범사례

- **작게 나누기** — 한 모듈이 너무 많은 리소스를 관리하면 재사용이 어려움
- **입력 변수로 유연성 확보** — 하드코딩 지양, `variables.tf`로 노출
- **출력(outputs)으로 의존성 명시** — 다른 모듈이 참조할 수 있도록
- **버전 고정** — Git 태그 또는 Terraform Registry 버전으로 고정
- **기본값 신중히** — 프로덕션에 부적합한 기본값(예: `deletion_protection = false`)은 피하기

## 드리프트(Drift) 관리

IaC 외부에서 리소스가 수동으로 변경되면 코드와 실제 상태가 불일치하게 됩니다(드리프트).

| 벤더 | 드리프트 탐지 도구 |
| --- | --- |
| AWS | CloudFormation Drift Detection과 드리프트 인식 변경 세트, AWS Config Rules |
| Azure | Azure Policy로 규정 준수 평가 |
| Google Cloud | Config Connector (지원하는 리소스의 상태를 선언과 조정) |
| OCI | Resource Manager Drift Detection |
| Terraform | `terraform plan` (현재 상태와 코드 비교) |

수동 변경을 줄이려면 IaC 파이프라인을 기본 변경 경로로 지정하고, IAM 권한과 조직 정책으로 직접 변경 범위를 제한하세요. IaC 코드 자체의 보안 검증(Checkov, tfsec 등)은 [DevSecOps](../../devops/devsecops/)를 참고하세요.

## 자주 하는 실수

- **콘솔 직접 수정 후 drift 방치** — 콘솔에서 리소스를 수동 변경하면 코드와 실제 상태가 불일치(drift)합니다. 이를 방치하면 다음 `apply` 시 예상치 못한 변경이 발생합니다.
- **상태 파일 로컬 저장** — 팀에서는 상태 공유와 복구를 위해 원격 백엔드를 사용하세요.
- **모듈화 없이 복사-붙여넣기** — 동일한 코드를 여러 환경에 복사하면 변경 시 모든 곳을 수동으로 수정해야 하며, 불일치가 발생합니다.
- **Azure에서 사용자 계정으로 IaC 실행** — 사용자 ID에는 Azure CLI 등 관리 도구에서 MFA 요구 사항이 적용됩니다. 무인 CI/CD에서는 관리 ID 또는 워크로드 ID 페더레이션을 구성한 서비스 주체를 사용하세요. 상세는 [IAM — Azure MFA 의무화](../../security/iam/)를 참고하세요.

## 체크리스트

- [ ] 원격 상태 저장소(Amazon S3, Azure Storage, GCS 등)를 사용하고 있는가
- [ ] drift 탐지를 정기적으로 수행하고 있는가 (`terraform plan`, Config Rules 등)
- [ ] 공통 인프라를 모듈로 분리하여 재사용하고 있는가
- [ ] `plan` 결과를 코드 리뷰에서 확인하는 프로세스가 있는가

## 관련 문서

- [CI/CD](../../devops/cicd/)
- [클라우드 관리 도구 (콘솔, CLI, SDK)](../../about-cloud/console-cli-sdk/)

## 참고하기

### AWS

- [AWS CloudFormation 문서](https://docs.aws.amazon.com/ko_kr/cloudformation/)
- [AWS CDK 문서](https://docs.aws.amazon.com/ko_kr/cdk/)

### Azure

- [Bicep 문서](https://learn.microsoft.com/ko-kr/azure/azure-resource-manager/bicep/)
- [ARM Templates 문서](https://learn.microsoft.com/ko-kr/azure/azure-resource-manager/templates/)

### Google Cloud

- [Config Connector 문서](https://docs.cloud.google.com/config-connector/docs)

### OCI

- [OCI Resource Manager 문서](https://docs.oracle.com/en-us/iaas/Content/ResourceManager/home.htm)
- [OCI Terraform Provider](https://registry.terraform.io/providers/oracle/oci/latest/docs)

### 멀티클라우드

- [Terraform 문서](https://developer.hashicorp.com/terraform/docs)
- [OpenTofu 문서](https://opentofu.org/docs/)
- [Pulumi 문서](https://www.pulumi.com/docs/)
