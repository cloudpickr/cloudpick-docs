---
title: "컨테이너 서비스"
description: "관리형 Kubernetes, 서버리스 컨테이너, 컨테이너 레지스트리를 벤더별로 비교하고 컨트롤/데이터 플레인을 설명합니다."
---

> 문서 기준: 2026년 10월

## 개요

VM은 유연하지만, 하나의 앱을 배포하기 위해 OS 전체를 포함한 무거운 이미지를 관리해야 합니다. 앱이 10개면 VM도 10개, OS 패치도 10번입니다. 환경 간 "내 PC에서는 되는데 서버에서는 안 돼요" 문제도 빈번합니다.

**컨테이너**는 앱과 그 의존성만 가볍게 패키징하여 어디서든 동일하게 실행되도록 합니다. VM보다 가볍고, 시작이 빠르고, 환경 차이 문제를 해결합니다.

:::note
EKS를 아시는 분을 위해: Azure는 AKS, Google Cloud는 GKE, OCI는 OKE입니다.
:::

컨테이너가 수십–수백 개로 늘어나면 이를 관리하는 오케스트레이션이 필요합니다. 직접 Kubernetes를 설치하고 운영할 수도 있지만, 클라우드 벤더의 **관리형 서비스**를 사용하면 컨트롤 플레인 관리, 업그레이드, 보안 패치를 벤더가 담당합니다. 사용자는 앱 배포에만 집중할 수 있습니다.

## 제품 비교

### 관리형 Kubernetes

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | Amazon EKS (Elastic Kubernetes Service) | 컨트롤 플레인 유료. EKS Auto Mode는 노드 수명 주기를 관리. [지원 버전](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html) 확인 |
| Azure | AKS (Azure Kubernetes Service) | Free 계층은 클러스터 관리 요금 없음. Agent Grid(제한 Preview, 접근 승인 필요), Agent Sandbox 확장(Preview, ACI 쿼터 필요), 자체 AKS의 Foundry 호스팅 에이전트(Preview, 전용 노드 풀 필요), Flex nodes(Preview, 외부 Linux 호스트는 사용자 관리) |
| Google Cloud | GKE (Google Kubernetes Engine) | Autopilot은 노드를 관리하고 범용 워크로드를 Pod 단위로 과금. [채널별 지원 버전](https://docs.cloud.google.com/kubernetes-engine/versioning) 확인. Agent Sandbox(GA), Agent Substrate(GA, Standard 1.37 이상), Agent Gateway(Preview, Rapid 채널) |
| OCI | OKE (Oracle Kubernetes Engine) | Basic 클러스터 관리 요금 없음. Virtual Nodes는 Enhanced에서 지원 |

### 서버리스 / 간편 컨테이너 실행

서버(노드)를 직접 관리하지 않고 컨테이너를 실행하는 서비스입니다. AWS Fargate, Azure Container Apps, Google Cloud Cloud Run, OCI Container Instances 등이 있으며, 각 제품의 상세 비교는 [서버리스](../../compute/serverless/#서버리스-컨테이너) 문서를 참고하세요.

| 벤더 | 대표 제품 |
| --- | --- |
| AWS | AWS Fargate · [Amazon ECS Express Mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) · [AWS App Runner](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html) (기존 고객만) |
| Azure | Container Apps · Container Instances (ACI) |
| Google Cloud | Cloud Run |
| OCI | OCI Container Instances |

### 컨테이너 레지스트리

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | ECR (Elastic Container Registry) | [ECR Public 프리미엄 콘텐츠](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ecr-public-premium-content/)로 AWS Marketplace 유료 이미지 구매·풀 지원(Amazon Inspector 취약점 스캔 공개, IAM 접근 제어, 풀 스루 캐시 동기화 및 풀마다 구독 권한 검증) |
| Azure | ACR (Azure Container Registry) | |
| Google Cloud | Artifact Registry | 컨테이너 외 패키지도 지원 |
| OCI | OCI Container Registry (OCIR) | |

## 핵심 차이점

- **AWS** — ECS와 EKS를 제공합니다. ECS의 CPU·메모리 목표 추적 정책은 20초 주기 메트릭을 지원합니다. AWS 벤치마크에서 스케일아웃 트리거 시간은 363초에서 86초로 줄었습니다.
- **Azure** — Container Apps에서 Kubernetes 클러스터를 직접 운영하지 않고 컨테이너를 실행할 수 있습니다. Container Apps Express (GA)는 컨테이너 이미지에서 배포하고 유휴 시 0으로 축소할 수 있습니다.
- **Google Cloud** — Cloud Run은 컨테이너 이미지나 지원되는 소스 코드에서 배포할 수 있습니다.
- **OCI** — OKE Basic은 클러스터 관리 요금이 없고, Enhanced는 Virtual Nodes로 서버리스 Kubernetes를 지원합니다.

## 결정 트리

```mermaid
flowchart TD
    A[컨테이너 워크로드] --> B{K8s 직접 운영 가능한 팀?}
    B -->|예| C{멀티클라우드/온프레미스 이식성 필요?}
    B -->|아니오| D{서버리스로 충분?}
    C -->|예| E[관리형 K8s<br/>EKS/GKE/AKS/OKE]
    C -->|아니오| G[벤더 특화 컨테이너 PaaS<br/>ECS/Container Apps]
    D -->|예| F[서버리스 컨테이너<br/>Fargate/Cloud Run/Container Apps]
    D -->|아니오| E
```

## 언제 무엇을 선택할 것인가

| 상황 | 추천 |
| --- | --- |
| Kubernetes 없이 간단하게 컨테이너를 운영하고 싶을 때 | AWS ECS 또는 Azure Container Apps |
| 호환되는 컨테이너 이미지를 서버리스로 실행하고 싶을 때 | Google Cloud Cloud Run |
| Kubernetes 클러스터 관리 요금을 아끼고 싶을 때 | AKS Free 또는 OKE Basic |
| 노드 관리 없이 워크로드의 요청 리소스에 따라 과금받고 싶을 때 | GKE Autopilot (범용 Pod) 또는 AWS Fargate |
| 서버리스 Kubernetes를 원할 때 | OCI OKE Virtual Nodes |
| 소스 코드에서 바로 배포하고 싶을 때 | [Cloud Run 소스 배포](https://docs.cloud.google.com/run/docs/deploying-source-code) |

## Kubernetes 컨트롤 플레인 vs 데이터 플레인

관리형 Kubernetes는 두 계층으로 구성됩니다.

| 계층 | 담당 | 관리 주체 |
| --- | --- | --- |
| **컨트롤 플레인** | API 서버, etcd, 스케줄러, 컨트롤러 매니저 | 벤더가 관리 |
| **데이터 플레인** | 워커 노드(VM), kubelet, 컨테이너 런타임 | 사용자가 관리 (또는 서버리스 노드로 위임) |

### 컨트롤 플레인 비용

| 벤더 | 컨트롤 플레인 비용 | 비고 |
| --- | --- | --- |
| AWS EKS | 유료 (클러스터당 시간 과금) | [EKS 요금](https://aws.amazon.com/eks/pricing/) |
| Azure AKS | Free 계층은 관리 요금 없음 | Uptime SLA가 있는 Standard·Premium은 유료 |
| Google Cloud GKE Standard | 유료 (클러스터당 관리 요금) | 모든 모드에 클러스터 관리 요금. 월 크레딧으로 zonal/Autopilot 1개 상당 상쇄 가능. [GKE 요금](https://cloud.google.com/kubernetes-engine/pricing) |
| Google Cloud GKE Autopilot | 유료 (클러스터 관리 요금) | 범용 Pod는 요청 리소스 기준, 특정 하드웨어를 선택하면 노드 기준 과금. 무료 티어 크레딧은 관리 요금에 적용. [GKE 요금](https://cloud.google.com/kubernetes-engine/pricing) |
| OCI OKE | Basic 무료, Enhanced 유료 | Virtual Nodes는 Enhanced에서 사용 가능 |

## 노드 관리 전략

데이터 플레인의 노드를 관리하는 방법에 따라 운영 부담이 달라집니다.

| 전략 | 설명 | 장점 | 단점 |
| --- | --- | --- | --- |
| **셀프 매니지드 노드** | 사용자가 노드 AMI, 패치, 스케일링 직접 관리 | 완전한 제어 | 운영 부담 큼 |
| **관리형 노드 그룹** | 벤더가 노드 프로비저닝/업그레이드 관리 (AWS Managed Node Groups, AKS Node Pools, GKE Node Pools) | 자동 업그레이드, 롤링 업데이트 | 여전히 노드 수 관리 필요 |
| **서버리스 노드 (Fargate/Virtual Nodes/Autopilot)** | 노드 개념 자체가 없음. Pod 단위 실행 | 운영 부담 최소 | Pod별 오버헤드 비용, 일부 제약(hostNetwork, DaemonSet 등) |

### 노드 풀 구성

단일 워크로드 유형이 아닌 다양한 요구사항(GPU, Spot, 스토리지 타입)에 따라 여러 노드 풀을 구성합니다.

- **범용 노드 풀** — 대부분의 애플리케이션
- **GPU 노드 풀** — ML 추론/학습 Pod
- **Spot/Preemptible 노드 풀** — 배치 작업, CI
- **ARM 노드 풀** — 비용 최적화 (Graviton, Cobalt, Ampere, Axion)

:::note
GPU 노드 풀의 device plugin·GPU 공유(MIG/MPS/time-slicing)·쿼터·gang scheduling·관측성은 [GPU 인프라 — GPU 쿠버네티스와 스케줄링](../../ai/gpu-infra/kubernetes-and-scheduling/)에서 자세히 다룹니다.
:::

## 컨테이너 런타임 전환

Kubernetes 1.24에서 Dockershim이 제거된 이후 **containerd**가 사실상 표준 런타임입니다. 2025년 8월 containerd 1.6 EOL을 기점으로 **containerd 2.x** 전환이 본격화되었습니다.

### containerd 2.x 주요 변경

| 변경 | 영향 | 대응 |
| --- | --- | --- |
| Docker Image Manifest Schema 1 기본 비활성화 (2.0), 완전 제거 (2.1) | 매우 오래된 이미지(2017년 이전 빌드)가 Pull 실패. containerd 2.0은 환경 변수로 재활성화할 수 있으나 2.1에서 제거. 관리형 K8s 노드 이미지는 벤더·버전에 따라 재활성화가 제한될 수 있음 | `docker manifest inspect`로 Schema 버전 확인. Schema 2 또는 OCI 이미지로 재빌드. 벤더 노드 OS/런타임 릴리스 노트 확인 |
| CRI 플러그인 설정 구조 변경 | 기존 `containerd config.toml` 호환 불가 가능 | 노드 업그레이드 전 설정 마이그레이션 검증 |
| 새 샌드박스(sandbox) API | 향상된 Pod 격리 | 관리형 K8s 사용 시 벤더가 처리 |

### 벤더별 런타임 현황

| 벤더 | 기본 런타임 | 비고 |
| --- | --- | --- |
| AWS EKS | containerd | AMI 자동 업데이트로 containerd 2.x 전환 |
| Azure AKS | containerd (Azure Linux 3.0) | AKS 1.32+부터 Azure Linux 3.0 기본. Azure Linux 2.0은 2025.11 EOL |
| Google Cloud GKE | containerd | COS(Container-Optimized OS) 자동 관리 |
| OCI OKE | containerd (Oracle Linux 8/9) | 노드 풀 OS 이미지 업그레이드로 전환 |

:::caution
**Docker Schema 1 이미지를 사용 중이라면** containerd 2.x에서 Pull이 실패합니다. 레지스트리에서 `mediaType: "application/vnd.docker.distribution.manifest.v1+json"` 이미지를 검색하고 재빌드하세요.
:::

## Kubernetes 프로덕션 준비 체크리스트

- [ ] 노드를 멀티 AZ에 분산 배치했는가
- [ ] Pod에 리소스 요청(requests)과 제한(limits)을 설정했는가
- [ ] Liveness/Readiness Probe를 설정했는가
- [ ] Horizontal Pod Autoscaler를 구성했는가
- [ ] Network Policy로 Pod 간 통신을 제한했는가
- [ ] Workload Identity로 클라우드 IAM과 연동했는가 (Service Account Key 미사용)
- [ ] 이미지를 프라이빗 레지스트리에서만 Pull하도록 제한했는가
- [ ] 로그/메트릭/트레이스 수집을 구성했는가
- [ ] etcd/PV 백업 전략을 수립했는가 (Velero 등)
- [ ] 클러스터 업그레이드 전략을 결정했는가
- [ ] containerd 2.x 호환 여부를 확인했는가 (Docker Schema 1 이미지 미지원)

:::note
Day-2 운영 상세는 [Kubernetes 운영](../../devops/kubernetes-operations/)을 참고하세요.
:::

## 자주 하는 실수

- **K8s 없이 될 것을 K8s로** — 단순한 웹 앱이나 소규모 서비스에 Kubernetes를 도입하면 운영 복잡도만 높아집니다. ECS, Cloud Run, Container Apps로 충분한지 먼저 검토하세요.
- **리소스 제한 미설정** — Pod에 requests/limits를 설정하지 않으면 하나의 Pod가 노드 전체 리소스를 점유하여 다른 Pod가 OOMKill되거나 스케줄링에 실패합니다.
- **latest 태그 사용** — 이미지 태그를 `latest`로 사용하면 어떤 버전이 배포되었는지 추적할 수 없고, 롤백이 불가능합니다.

## 체크리스트

- [ ] 모든 Pod에 리소스 requests/limits를 설정했는가
- [ ] 컨테이너 이미지 태그를 SHA 또는 시맨틱 버전으로 고정했는가
- [ ] Liveness/Readiness Probe(헬스체크)를 설정했는가
- [ ] 네임스페이스를 환경/팀별로 분리했는가

## 관련 문서

- [CI/CD](../../devops/cicd/)
- [IaC](../../devops/iac/)
- [서버리스](../../compute/serverless/)

## 참고하기

### AWS

- [Amazon EKS 문서](https://docs.aws.amazon.com/ko_kr/eks/)
- [Amazon ECS 문서](https://docs.aws.amazon.com/ko_kr/ecs/)
- [AWS Fargate 문서](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html)

### Azure

- [AKS 문서](https://learn.microsoft.com/ko-kr/azure/aks/)
- [Container Apps 문서](https://learn.microsoft.com/ko-kr/azure/container-apps/)
- [Container Instances 문서](https://learn.microsoft.com/ko-kr/azure/container-instances/)

### Google Cloud

- [Google Kubernetes Engine 문서](https://docs.cloud.google.com/kubernetes-engine/docs)
- [Google Cloud Run 문서](https://docs.cloud.google.com/run/docs)
- [Google Artifact Registry 문서](https://docs.cloud.google.com/artifact-registry/docs)

### OCI

- [OKE (Oracle Kubernetes Engine) 문서](https://docs.oracle.com/en-us/iaas/Content/ContEng/home.htm)
- [OCI Container Instances 문서](https://docs.oracle.com/en-us/iaas/Content/container-instances/home.htm)
- [OCI Container Registry 문서](https://docs.oracle.com/en-us/iaas/Content/Registry/home.htm)
