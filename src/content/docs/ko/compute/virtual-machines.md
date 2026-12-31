---
title: "가상머신"
description: "범용, Arm, GPU 가상머신 제품과 이미지(OS 템플릿)를 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

자체 전산센터에서 서버를 운영하려면 하드웨어 구매, 설치, OS 설정, 네트워크 구성을 직접 해야 합니다. 장비 도입에 수 주가 걸리고, 사양을 바꾸려면 물리적으로 교체해야 합니다.

**가상머신** (VM)은 이 과정을 소프트웨어로 대체합니다. 몇 분 안에 원하는 사양의 서버를 생성하고, 필요 없어지면 즉시 삭제할 수 있습니다. 물리 서버의 유연성 문제를 해결한 클라우드의 가장 기본적인 서비스입니다.

다만 VM은 여전히 OS 패치, 보안 설정, 장애 대응을 사용자가 직접 관리해야 합니다. 이 관리 부담을 줄이기 위해 컨테이너, 서버리스 같은 더 높은 수준의 추상화가 등장했습니다.

## 제품 비교

### 범용 VM

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | EC2 (M/C/R 인스턴스: 최신 M8/M9g, C8/C9g, R8/R9g 등) | 인스턴스 유형이 가장 다양. 1초 단위 과금 |
| Azure | Virtual Machines (D/F/E 시리즈: 최신 v7/v6 등) | Windows 워크로드에 강점 (Azure Hybrid Benefit으로 라이선스 절감) |
| Google Cloud | Compute Engine (N/C/E/M 머신 시리즈: 최신 N4/N4D, C4/C4D, M4 등) | Custom Machine Type (CPU/메모리 비율 자유 지정) |
| OCI | OCI Compute (Standard4/Standard3, E6/E5, Ampere A4/A2/A1 등) | Flexible Shape으로 CPU/메모리 자유 조합. Ampere A1 무료 티어 |

### Arm 기반 VM

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | EC2 Graviton (최신 m9g/c9g/r9g, m8g, t9g(버스터블, GA), t4g 등) | 자체 설계 Arm 프로세서(최신 Graviton5, 이전 세대 Graviton4/3/2 병행). x86 대비 높은 가격 대비 성능. Graviton5의 I9g/I9ge/X9g/X9gd는 GA, C9gn(Nitro v7 기반)과 X9gdz는 프리뷰. |
| Azure | Cobalt 200 VM (Dpsv7/Epsv7 등, GA) / Cobalt 100 (Dpsv6 등) / Dpsv5 시리즈 | 자체 설계 Cobalt 200/100 및 Ampere Altra 기반. Cobalt 200은 일부 리전에서 제공하며 2026년 말까지 확대 계획 |
| Google Cloud | Axion (C4A, N4A) / Tau T2A | 자체 설계 Axion 및 Arm 기반 범용 |
| OCI | Ampere A4 / A2 / A1 Compute | AmpereOne M(A4), AmpereOne(A2), Ampere Altra(A1) 기반. Ampere A1 무료 티어 제공 |

### GPU / AI 가속기

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | P7 (GA, EC2 Capacity Blocks for ML 경유), P6 (P6-B200/B300, P6e-GB200/GB300), P5/P5en, G7/G7e, G6/G6e, G5, Inf2, Trn1/Trn2, Trn3 (GA) | NVIDIA (Rubin, GB300/GB200, B300/B200, H200/H100, RTX PRO 4500/6000 Blackwell, L40S/L4) + 자체 칩(Inferentia, Trainium). G7은 주요 클라우드 최초로 RTX PRO 4500 Blackwell 제공 |
| Azure | ND (GB300-v6, GB200-v6, H200 v5, H100 v5, MI300X v5 등), NC (RTX PRO 6000 BSE v6, H100 v5 등), NV 시리즈 | NVIDIA (GB300, GB200, H200, H100, A100, RTX PRO 6000 Blackwell) 및 AMD Instinct MI300X |
| Google Cloud | A5X, A4X Max/A4X, A4, A3 (Ultra 등), A2, G4, G2 시리즈 + TPU (v5p/v6e/Ironwood) | NVIDIA (Vera Rubin, GB300/GB200, B200, H200/H100, RTX PRO 6000 Blackwell, L4) + 자체 TPU (7세대 Ironwood/TPU7x GA, 8세대 TPU 8t/8i 계열 출시 예정) |
| OCI | GPU Instances (GB300, GB200, B300, B200, H200, H100, RTX PRO 6000 Blackwell, L40S, A100, A10 / AMD MI355X, MI300X) | NVIDIA 및 AMD Instinct GPU. Bare Metal 옵션 제공 |

:::note
여러 GPU 인스턴스를 하나의 클러스터로 묶어 대규모 학습·추론을 돌리려면, 통신망·배치·분산 학습·용량 확보 설계가 필요합니다. [GPU 인프라](../../ai/gpu-infra/workload-and-architecture/) 문서군을 참고하세요.
:::

### 이미지 (OS 템플릿)

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | AMI (Amazon Machine Image) | Marketplace에서 3rd party 이미지 제공. [Allowed AMIs](https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-allowed-ami-org/)에서 조직 경로 스탬핑 기반 조직·OU 단위 허용 통제 지원 (2026.12, 활성화 전 생성 AMI에는 소급 미적용) |
| Azure | VM Image / Azure Compute Gallery | |
| Google Cloud | Image / Image Family | |
| OCI | Custom Image / Platform Image | Marketplace에서 3rd party 이미지 제공 |

:::note
VM은 **관리 부담이 가장 큰 컴퓨팅 서비스**입니다. OS 패치, 보안 설정, 고가용성 구성을 직접 해야 합니다. 운영 부담을 줄이고 싶다면 관리형 컨테이너 서비스나 서버리스를 검토하세요.
:::

## 핵심 차이점

- **AWS** — 인스턴스 유형이 가장 다양하고, 자체 Arm 프로세서(Graviton)로 비용 절감 가능합니다.
- **Azure** — 기존 Windows 라이선스를 활용한 Hybrid Benefit으로 비용을 줄일 수 있습니다.
- **Google Cloud** — CPU와 메모리를 자유롭게 조합하는 Custom Machine Type을 제공합니다.
- **OCI** — Flexible Shape으로 CPU/메모리를 자유 조합하며, Ampere A1 무료 티어를 제공합니다.

## 언제 무엇을 선택할 것인가

| 이럴 때 | 이것을 선택 |
| --- | --- |
| Windows 워크로드 + 기존 라이선스 활용 | Azure VM (Hybrid Benefit) |
| 인스턴스 유형 선택지가 가장 많아야 할 때 | AWS EC2 |
| CPU/메모리를 유연하게 조합하고 싶을 때 | Google Cloud Compute Engine (Custom Machine Type) 또는 OCI (Flexible Shape) |
| Arm 기반 비용 절감이 목표일 때 | AWS EC2 Graviton |
| 무료 티어로 Arm VM을 사용하고 싶을 때 | OCI Ampere A1 |
| GPU/AI 가속기 + 자체 칩(Inferentia, Trainium)이 필요할 때 | AWS EC2 (P7/P6/P5, Inf2, Trn1/Trn2/Trn3) |
| Bare Metal 서버가 필요할 때 | OCI Bare Metal, AWS Bare Metal 또는 Google Cloud C4D 베어메탈(GA). 로컬 SSD를 갖춘 `*-lssd-metal`과 인스턴스당 최대 10개 NIC 지원은 2026-12-15 GA이며, 베어메탈 인스턴스는 전용 호스트 서버가 필요합니다 |

## 구매 옵션 (가격 모델)

같은 VM이라도 약정 방식에 따라 가격이 크게 차이납니다.

| 옵션 | 설명 | 할인율 | 위험 |
| --- | --- | --- | --- |
| **온디맨드 (On-Demand / Pay-As-You-Go)** | 사용한 만큼 초/시간 단위 과금 | 0% (기준가) | 없음 |
| **예약 (Reserved)** | 1년 또는 3년 약정 | 최대 72% | 사용 안 해도 요금 발생 |
| **약정 사용 할인 (Savings Plans / Savings Plan / CUD)** | 시간당 사용 금액 약정 | 최대 72% (Azure 최대 65%) | 유연하지만 사용량 약정 |
| **Spot / Preemptible** | 남는 용량을 저렴하게 이용 | 최대 90% | 언제든 회수될 수 있음 |
| **Reserved Capacity** | 특정 AZ/존에 용량 예약 | — | 용량 확보 보장 |

### 구매 옵션 비교

| 벤더 | 온디맨드 | 장기 약정 | Spot |
| --- | --- | --- | --- |
| AWS | On-Demand | Reserved Instance + Savings Plans | Spot Instance |
| Azure | Pay-As-You-Go | Reserved VM Instance + Savings Plan | Spot VM |
| Google Cloud | On-Demand | Committed Use Discount (CUD). Google Cloud 콘솔에서 온디맨드 예약 생성 시 예약 리소스와 일치하는 하드웨어 리소스 기반 약정을 구매하고 연결할 수 있음(GA) | Preemptible / Spot VM |
| OCI | Pay-As-You-Go | Monthly Flex / Annual Flex / Universal Credits | Preemptible Instance |

> 위 수치는 문서 작성 시점 기준이며 변동될 수 있습니다. 최신 가격은 각 벤더 공식 가격표를 확인하세요.

:::note
비용 구조에 대한 상세 내용은 [비용 구조 이해하기](../../about-cloud/pricing-model/)를 참고하세요.
:::

## 배치 그룹과 전용 호스트

고성능/규정 준수 요구사항에 따라 VM을 물리적으로 제어할 수 있습니다.

| 기능 | 설명 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- | --- |
| **동일 랙 배치** | 저지연 통신 (HPC, 분산 DB) | Placement Group (Cluster) | Proximity Placement Group | Compact Placement | Cluster Network |
| **분산 배치** | 단일 장애점 제거 | Placement Group (Spread) | Availability Set | Spread Placement | Fault Domain |
| **전용 물리 서버** | 라이선스/규정 준수 | Dedicated Host | Dedicated Host | Sole-tenant Node | Dedicated VM Host |

## 자주 하는 실수

- **온디맨드로만 운영하면서 비용 불만** — 안정적으로 사용하는 워크로드는 Reserved Instance나 Savings Plans로 최대 72% 절감할 수 있습니다. 사용 패턴을 분석하세요.
- **인스턴스 타입을 한 번 정하고 재검토하지 않음** — 벤더는 지속적으로 새로운 세대를 출시합니다. 같은 비용에 더 높은 성능을 얻을 수 있으므로 정기적으로 검토하세요.
- **Golden Image 없이 매번 수동 설정** — 인스턴스를 생성할 때마다 패키지 설치와 설정을 반복하면 일관성이 깨지고 시간이 낭비됩니다. AMI/Image를 빌드 파이프라인으로 관리하세요.

## 체크리스트

- [ ] 워크로드 특성(CPU/메모리/GPU)에 맞는 인스턴스 패밀리를 선택했는가
- [ ] 안정적 사용 워크로드에 대해 예약 인스턴스 또는 Savings Plans를 적용했는가
- [ ] OS 패치, 보안 업데이트 자동화(SSM, Azure Update Manager 등)가 구성되어 있는가

## 참고하기

### AWS

- [Amazon EC2 문서](https://docs.aws.amazon.com/ko_kr/ec2/)
- [Amazon EC2 인스턴스 유형](https://docs.aws.amazon.com/ko_kr/ec2/latest/instancetypes/)

### Azure

- [Azure Virtual Machines 문서](https://learn.microsoft.com/ko-kr/azure/virtual-machines/)
- [Azure VM 크기](https://learn.microsoft.com/ko-kr/azure/virtual-machines/sizes/)

### Google Cloud

- [Google Compute Engine 문서](https://cloud.google.com/compute/docs)
- [Google Compute Engine 머신 유형](https://cloud.google.com/compute/docs/machine-types)

### OCI

- [OCI Compute 문서](https://docs.oracle.com/en-us/iaas/Content/Compute/home.htm)
- [OCI Compute Shapes](https://docs.oracle.com/en-us/iaas/Content/Compute/References/computeshapes.htm)
