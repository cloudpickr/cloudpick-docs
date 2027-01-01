---
title: "리전과 가용영역"
description: "리전, 가용영역, 엣지 로케이션의 개념과 DR 시 인접 리전을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 10월

## 개요

자체 전산센터를 한 도시 IDC 하나에만 두면, 그 건물에 화재나 정전이 발생하면 서비스 전체가 중단됩니다. 서로 다른 도시에 IDC를 두고 이중화하면 한쪽에 장애가 나도 다른 쪽에서 서비스를 유지할 수 있습니다.

클라우드의 **리전**과 **가용영역**은 바로 이 이중화 개념을 벤더가 대규모로 구현한 것입니다. 리전을 선택하는 것은 단순히 "서버 위치"를 고르는 것이 아니라, 지연 시간, 데이터 주권, 재해복구 전략까지 결정하는 것입니다.

### 리전 (Region)

**리전** 은 클라우드 리소스를 배치하는 지리적 영역입니다. 같은 리전에는 하나 이상의 데이터센터가 있으며, 리전 간 물리적 거리는 위치에 따라 다릅니다.

### 가용영역 (Availability Zone)

**가용영역** (AZ)은 리전 내에서 장애를 격리하도록 설계된 배치 영역입니다. 여러 AZ를 제공하는 리전에서는 보통 AZ 사이를 저지연 네트워크로 연결합니다. 단일 AZ에 배치한 워크로드는 그 AZ가 중단되면 영향을 받을 수 있습니다.

온프레미스로 비유하면, 같은 도시 내에 있지만 서로 다른 건물에 위치한 서버실과 비슷합니다.

```mermaid
graph TB
    subgraph "Region"
        subgraph "AZ-a"
            DC1[데이터센터 1]
        end
        subgraph "AZ-b"
            DC2[데이터센터 2]
        end
        subgraph "AZ-c"
            DC3[데이터센터 3]
        end
        AZ-a <-->|"고속 전용 네트워크"| AZ-b
        AZ-b <-->|"고속 전용 네트워크"| AZ-c
        AZ-a <-->|"고속 전용 네트워크"| AZ-c
    end
```

### 엣지 로케이션 (Edge Location)

**엣지 로케이션** 은 사용자와 가까운 네트워크 거점입니다. CDN은 엣지에서 캐시 가능한 콘텐츠를 제공하며, 일부 벤더는 같은 거점에서 공개 DNS나 네트워크 가속 서비스도 제공합니다.

## 벤더별 비교

| 개념 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **리전** | Region | Region | Region | Region |
| **가용영역** | Availability Zone | Availability Zone | Zone | Availability Domain (AD) |
| **리전·영역 계층** | Region → AZ | Geography → Region → AZ(지원 시) | Region → Zone | Realm → Region → AD → Fault Domain |
| **리전별 영역 구성** | 최소 3 AZ | 리전에 따라 다름. AZ 미지원 리전도 있음 | 범용 리전은 최소 3개를 목표로 함 | 리전별 1개 또는 3개 AD. AD마다 3 Fault Domain |
| **주요 대륙 커버리지** | 북미, 남미, 유럽, 아시아, 오세아니아, 중동, 아프리카 | 북미, 남미, 유럽, 아시아, 오세아니아, 중동, 아프리카 | 북미, 남미, 유럽, 아시아, 오세아니아, 중동, 아프리카 | 북미, 남미, 유럽, 아시아, 오세아니아, 중동, 아프리카 |

### 벤더별 특징

#### AWS

| 항목 | 내용 |
| --- | --- |
| 계층 구조 | Region → Availability Zone (AZ) |
| VPC 범위 | 리전 단위 |
| Local Zone | 특정 도시에 초저지연 인프라 배치 |
| Sovereign Cloud | [AWS European Sovereign Cloud](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/)는 독립 인프라로 운영되며, 첫 리전은 독일 브란덴부르크에 있음 |

#### Azure

| 항목 | 내용 |
| --- | --- |
| 계층 구조 | Geography → Region → Availability Zone |
| VNet 범위 | 리전 단위 |
| 리전 쌍 (Region Pair) | 일부 리전은 대체로 같은 Geography의 리전과 쌍을 이룸. 일부 서비스가 지리 복제에 사용 |
| 리전 쌍 예시 | 같은 국가 안에서 in-country DR가 가능한 쌍이 있음 (예: Australia East–Southeast). 국가별 현황은 국가 가이드 참고 |

#### Google Cloud

| 항목 | 내용 |
| --- | --- |
| 계층 구조 | Region → Zone |
| VPC 범위 | **글로벌** — 하나의 VPC에 여러 리전의 서브넷 배치 가능 |
| Cloud Storage 위치 | Dual-region은 선택한 두 리전에 복제. Multi-region은 지리 영역 내 서로 다른 위치에 복제 |
| Assured Workloads | 선택한 제어 패키지에 따라 데이터 레지던시 등 정책을 적용 |

#### OCI

| 항목 | 내용 |
| --- | --- |
| 계층 구조 | Realm → Region → Availability Domain (AD) → Fault Domain |
| VCN 범위 | 리전 단위. 서브넷은 리전 또는 AD 단위 배치 가능 |
| 다중 AD 리전 | 물리적으로 분리된 3개 AD |
| 단일 AD 리전 | 1개 AD 내 3 Fault Domain으로 하드웨어 장애 격리 |

## 리전 선택 시 고려사항

- **지연 시간** — 사용자와 가까운 리전을 선택합니다. 대상 사용자와 같은 국가·권역의 리전이 있으면 그것이 최선인 경우가 많습니다.
- **서비스 가용성** — 모든 서비스가 모든 리전에 있지는 않습니다. 특히 AI/ML, 최신 서비스는 특정 리전에서만 제공됩니다.
- **비용** — 후보 리전별로 컴퓨팅, 스토리지, 데이터 전송 요금을 비교합니다.
- **규정 준수** — 규제에 따라 특정 국가에 데이터를 저장해야 할 수 있습니다.

:::caution
**모든 서비스가 모든 리전에서 제공되지 않습니다.** 특히 신규 AI/ML 서비스는 특정 리전에서만 먼저 출시됩니다. 아키텍처 설계 전에 원하는 서비스가 선택 리전에서 제공되는지 반드시 확인하세요.
:::

## 장애 도메인과 가용성 설계

리전과 AZ를 이해했다면, 워크로드를 어떤 수준으로 분산 배치할지 결정해야 합니다.

| 분산 수준 | 장애 대응 | 적합한 워크로드 |
| --- | --- | --- |
| **단일 AZ** | AZ 장애 시 중단 | 개발/테스트 |
| **멀티 AZ** | 충분한 용량, 복제, 트래픽 전환을 갖추면 단일 AZ 장애에 대응 가능 | 프로덕션 |
| **멀티 리전** | 복제와 복구 절차를 구성·검증하면 리전 장애에 대응 가능 | 리전 단위 재해복구가 필요한 워크로드 |

:::note
멀티 AZ는 리전 내 고가용성 설계에 활용합니다. 리전 장애에 대비한 재해복구 전략은 워크로드의 RPO/RTO에 맞춰 설계합니다. 백업 복원부터 액티브-액티브까지의 전략은 [재해복구 (DR)](../../governance/dr/)를 참고하세요.
:::

## 국가·규제별 리전

리전 선택은 지연뿐 아니라 **데이터가 어디에 저장되는가**의 문제입니다. 국가별 로컬 리전 코드, in-country DR, 개인정보 국외이전 요건은 각 국가 가이드를 참고하세요.

- [한국](../../korea/) — 서울·부산·춘천 리전, CSAP, 개인정보보호법
- [미국](../../us/) — FedRAMP, 데이터 레지던시
- [EU](../../eu/) — GDPR, 소버린 클라우드
- [일본](../../japan/) — ISMAP, 가버먼트 클라우드
- [싱가포르](../../singapore/) — MTCS, PDPA

### 데이터 주권

개인정보를 여러 관할권에서 처리하는 경우 적용 규정과 국외 이전 요건을 확인하세요. 리전뿐 아니라 복제본, 백업, 서비스 운영 인력의 접근 위치도 확인합니다.

클라우드 정책으로 리소스 배치나 요청 리전을 제한할 수 있습니다. 글로벌 서비스와 정책 적용 대상의 예외를 확인하세요.

- **AWS** — SCP에서 `aws:RequestedRegion` 조건으로 요청 리전을 제한
- **Azure** — Azure Policy로 허용 리전 제한
- **Google Cloud** — Organization Policy로 리소스 생성 가능 리전 제한
- **OCI** — IAM 정책에 `request.region` 조건을 적용해 요청 리전 제한

### 주권 클라우드 (Sovereign Cloud)

주권 클라우드 옵션은 별도 인프라를 운영하는 방식과 기존 퍼블릭 클라우드에 주권 통제를 적용하는 방식이 있습니다.

| 벤더 | 소버린 옵션 | 핵심 특징 |
| --- | --- | --- |
| AWS | [European Sovereign Cloud](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/) | 독립 인프라, EU 내 운영 인력. 첫 리전은 독일 브란덴부르크 |
| Azure | [Microsoft Sovereign Public Cloud](https://learn.microsoft.com/azure/azure-sovereign-clouds/public/overview-sovereign-public-cloud) | 퍼블릭 클라우드에 소버린 랜딩존·기밀 컴퓨팅 적용. Data Guardian은 EU·EFTA 내 대상 시스템 접근을 감독 |
| Google Cloud | [Sovereign Controls by Partners](https://docs.cloud.google.com/sovereign-controls-by-partners/docs/overview), Google Distributed Cloud | 파트너 운영 데이터 레지던시·키 관리 제어. GDC는 연결형 또는 에어갭 배포 지원 |
| OCI | [Oracle EU Sovereign Cloud](https://www.oracle.eu/) | 별도 EU Realm. EU 소재 법인과 EU 거주 인력이 운영·지원 |

:::note
소버린 랜딩존의 가드레일 설계와 벤더별 구현 상세는 [랜딩존 — 소버린 랜딩존](../../governance/landing-zone/#소버린-랜딩존-sovereign-landing-zone)을 참고하세요.
:::

## 자주 하는 실수

- **"리전은 그냥 가까운 곳을 고르면 된다"** — 지연 시간 외에도 서비스 가용성, 비용, 규정 준수 요건을 함께 고려해야 합니다.
- **"가용영역 하나면 충분하다"** — 단일 AZ 배치는 AZ 장애 시 서비스 전체가 중단됩니다. 프로덕션은 반드시 멀티 AZ로 구성하세요.
- **"모든 서비스가 모든 리전에 있다"** — 특히 AI/ML, 최신 서비스는 특정 리전에서만 제공됩니다. 아키텍처 설계 전에 서비스 가용성을 확인하세요.

## 체크리스트

- [ ] 대상 사용자 위치와 규제 요건을 기준으로 리전을 선정했는가?
- [ ] 프로덕션 워크로드를 멀티 AZ로 배치하여 단일 AZ 장애에 대비했는가?
- [ ] 사용할 서비스가 선택한 리전에서 제공되는지 벤더 공식 페이지에서 확인했는가?

## 참고하기

### AWS

- [AWS 리전 및 가용영역](https://docs.aws.amazon.com/ko_kr/AWSEC2/latest/UserGuide/using-regions-availability-zones.html)
- [AWS Local Zones](https://aws.amazon.com/about-aws/global-infrastructure/localzones/)
- [AWS European Sovereign Cloud](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/)

### Azure

- [Azure 지역 및 가용성 영역](https://learn.microsoft.com/ko-kr/azure/reliability/availability-zones-overview)
- [Azure 리전 쌍 (Region Pairs)](https://learn.microsoft.com/ko-kr/azure/reliability/regions-paired)

### Google Cloud

- [Google Cloud 위치](https://cloud.google.com/about/locations)
- [Assured Workloads](https://cloud.google.com/assured-workloads/docs)

### OCI

- [OCI 리전 및 가용 도메인](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm)
- [OCI Public Cloud Regions](https://www.oracle.com/cloud/public-cloud-regions/)
