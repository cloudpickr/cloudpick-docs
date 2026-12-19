---
title: "멀티클라우드 네트워크 아키텍처"
description: "Hub-and-Spoke 등 트랜짓 아키텍처, Cross-Cloud Interconnect, 이그레스 비용 최적화, 멀티클라우드 DNS 통합 전략을 설명합니다."
---

> 문서 기준: 2026년 12월

:::note[선행 지식 및 연결 문서]
연결 방식 개요와 CIDR 설계 등 기초는 [멀티클라우드 네트워크 설계 기초](../../networking/multicloud-networking/)를 먼저 참고하세요. 이 문서는 그 위에서 Hub-and-Spoke·트랜짓 아키텍처, Cross-Cloud Interconnect, 이그레스 비용 최적화 등 심화 설계에 초점을 둡니다.
:::

## 개요

여러 클라우드에 워크로드가 분산되면, 단순한 1:1 연결로는 관리·비용·보안이 급격히 복잡해집니다. 이 문서는 다수의 클라우드·계정·리전을 확장 가능하게 연결하는 트랜짓 아키텍처와, 그에 따르는 이그레스 비용·DNS 통합 전략을 다룹니다.

## 트랜짓 아키텍처 패턴

### Hub-and-Spoke

중앙 허브를 두고 각 클라우드를 스포크로 연결하는 패턴입니다.

```mermaid
flowchart TD
    Hub[Hub VPC · Transit] --> AWS[AWS Spoke]
    Hub --> Azure[Azure Spoke]
    Hub --> GCP[Google Cloud Spoke]
    Hub --> OCI[OCI Spoke]
```

- **허브 위치:** 가장 트래픽이 많은 벤더 또는 온프레미스
- **장점:** 보안 정책을 허브에서 중앙 관리, 라우팅 단순화
- **단점:** 허브가 병목/단일 장애점이 될 수 있음

### 클라우드 간 연결 방식별 서비스 매핑

| 벤더 | 내부 트랜짓 | 클라우드 간 직접 연결 |
| --- | --- | --- |
| AWS | AWS Transit Gateway / AWS Cloud WAN | AWS Interconnect – multicloud |
| Azure | Virtual WAN / VNet Peering | [Azure Multicloud Interconnect](https://learn.microsoft.com/azure/multicloud-interconnect/overview) (AWS GA, Google Cloud 프리뷰), Oracle Interconnect for Azure |
| Google Cloud | Network Connectivity Center (NCC) | Cross-Cloud Interconnect / Partner Cross-Cloud Interconnect |
| OCI | DRG (Dynamic Routing Gateway) | Oracle Interconnect (Azure, Google Cloud, AWS) |

## 벤더 간 직접 연결 (Cross-Cloud Interconnect)

주요 CSP는 경쟁 관계이면서도, 고객의 멀티클라우드 수요에 대응하여 벤더 간 전용 네트워크를 제공합니다. 인터넷을 거치지 않고 프라이빗하게 클라우드를 연결할 수 있습니다.

2025년 12월 AWS re:Invent에서 AWS와 Google Cloud가 **오픈 상호운용 스펙** 기반의 공동 멀티클라우드 인터커넥트를 발표했습니다. Microsoft Azure도 이 스펙에 참여를 확인했으며, Oracle도 연동을 발표(2026.04)했습니다. 이 흐름은 단일 벤더의 이니셔티브가 아니라, 업계 전반의 멀티클라우드 상호운용 표준화 움직임입니다.

| 서비스 | 연결 구간 | 상태 |
| --- | --- | --- |
| [**AWS Interconnect – multicloud**](https://aws.amazon.com/interconnect/multicloud/) | AWS ↔ Google Cloud / OCI / Azure | GA. Google Cloud(2026.04), OCI(2026.07, us-east-1). Azure GA(2026.11, AWS us-east-1·ap-southeast-2·eu-central-1) |
| [**Cross-Cloud Interconnect**](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/cci-overview) | Google Cloud ↔ AWS/Azure/OCI | 전용 연결 GA. [Partner 연결](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/partner-cci-for-csp-overview)은 AWS GA(NCC 연동 포함), Azure 공개 프리뷰(1 Gbps) |
| [**Oracle Interconnect for Azure**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-azure.htm) | OCI ↔ Azure | GA. OCI 전송 요금 없음. Azure는 ExpressRoute 요금제에 따름 |
| [**Oracle Interconnect for AWS**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-aws.htm) | OCI ↔ AWS | GA (2026.07). us-east-1 대응. AWS는 대역폭·티어별 시간 요금 적용 |
| [**Oracle Interconnect for Google Cloud**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-gcp.htm) | OCI ↔ Google Cloud | GA. 크로스 클라우드 데이터 전송 무료 |

### 가용 구간 매트릭스

> ✅ GA = 정식 출시, 🔶 프리뷰 = 미리보기, 예정 = 미출시

| | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **AWS** | — | ✅ GA | ✅ GA | ✅ GA |
| **Azure** | ✅ GA | — | ✅ 전용 연결 GA / 🔶 Partner 프리뷰 | ✅ GA |
| **Google Cloud** | ✅ GA | ✅ 전용 연결 GA / 🔶 Partner 프리뷰 | — | ✅ GA |
| **OCI** | ✅ GA | ✅ GA | ✅ GA | — |

### Cross-Cloud Interconnect vs 전용 연결 + IX

| 비교 항목 | Cross-Cloud Interconnect | 전용 연결 + IX (Direct Connect + ExpressRoute 등) |
| --- | --- | --- |
| **경유 지점** | 벤더 간 프라이빗 연결 | IX 또는 코로케이션 시설 경유 |
| **설정 복잡도** | 관리형 파트너 연결은 프로비저닝 통합. 전용 연결은 양쪽 벤더 설정 필요 | 양쪽 전용 연결 + IX 포트 + BGP 설정 |
| **레이턴시** | 벤더의 연결 위치와 실제 경로에 따라 달라짐 | IX 위치와 실제 경로에 따라 달라짐 |
| **비용 구조** | 포트·회선 및 전송 요금은 서비스별로 다름 | 양쪽 전용 연결 비용 + IX 포트 비용 |
| **가용 구간** | 벤더가 지원하는 구간만 | IX 사업자와 양쪽 벤더가 지원하는 구간 |

**선택 기준:**

- 벤더 간 관리형 연결이 지원되면 프로비저닝 단계를 줄일 수 있음
- 관리형 연결이 지원되지 않는 구간은 IX 경유 방식 검토. 온프레미스 연결은 IX 또는 전용 연결 검토

## 이그레스 비용 비교

클라우드 간 이동 비용을 산정할 때는 이그레스(아웃바운드)와 포트·회선 요금을 함께 계산합니다.

| 구간 | 요금 구조 또는 예시 | 비고 |
| --- | --- | --- |
| AWS → 인터넷 | 리전과 사용량 구간별 과금 | 월 100GB 무료 (중국·GovCloud 제외, 서비스·리전 합산) |
| Azure → 인터넷 | $0.087/GB (북미·유럽, Premium Global Network, 무료 구간 후 10TB) | 처음 100GB/월 무료 ([Bandwidth 가격](https://azure.microsoft.com/pricing/details/bandwidth/)) |
| Google Cloud → 인터넷 | Standard Tier 예시 $0.085/GiB (무료 구간 후 10,240GiB까지) | Standard Tier는 계정당 처음 200GiB/월 무료 |
| OCI → 인터넷 | 처음 10TB/월 무료 | 초과분은 출발 지역별 과금 |
| AWS → Direct Connect | 송신 리전 및 Direct Connect 위치별 과금 | 포트 시간 요금 별도 |
| Azure → ExpressRoute | Metered Data는 아웃바운드 종량 과금, Unlimited Data는 전송 요금 포함 | 고정 포트 요금 별도 |
| Google Cloud → Interconnect | 약 $0.05/GiB | 회선비 별도 |
| OCI → FastConnect | 데이터 전송량에 따른 요금 없음 (프라이빗 피어링) | 포트 및 회선비 별도 |

> Google Cloud Interconnect의 전송 단가는 연결 위치와 VLAN 연결 리전에 따라 달라집니다. 표의 Google Cloud 단가는 인도네시아 내 연결의 $0.0484/GiB를 반올림한 예입니다. 회선 또는 VLAN 연결 요금은 별도입니다. 최신 가격은 각 벤더의 공식 가격표를 확인하세요.

### 비용 최적화 팁

- **데이터 지역성:** 자주 통신하는 워크로드는 같은 클라우드에 배치
- **전용 연결:** 전송량에 따른 요금과 고정 회선비를 VPN 비용과 비교
- **압축/캐싱:** 클라우드 경계를 넘는 데이터는 압축 후 전송
- **비동기 배치:** 실시간이 불필요한 데이터는 야간 배치로 이동

## DNS 통합 전략

멀티클라우드에서 서비스 디스커버리의 핵심은 DNS입니다. 각 벤더의 프라이빗 DNS가 분리되어 있으므로 통합 전략이 필요합니다.

### 각 벤더의 프라이빗 DNS

| 벤더 | 서비스 | 특징 |
| --- | --- | --- |
| AWS | Route 53 Private Hosted Zone | VPC 연결. Route 53 VPC Resolver 규칙으로 조건부 포워딩 |
| Azure | Azure Private DNS Zone | VNet 링크 |
| Google Cloud | Cloud DNS Private Zone | VPC 바인딩 |
| OCI | OCI DNS Private View | VCN 연결 |

### 통합 패턴: 조건부 포워딩

도메인 접미사 기반으로 각 클라우드의 프라이빗 DNS 엔드포인트로 포워딩합니다.

| 도메인 패턴 | 포워딩 대상 |
| --- | --- |
| `*.aws.internal` | Route 53 VPC Resolver 인바운드 엔드포인트 |
| `*.azure.internal` | Azure DNS Private Resolver 인바운드 엔드포인트 |
| `*.gcp.internal` | Cloud DNS 인바운드 서버 정책이 생성한 진입점 |
| `*.oci.internal` | OCI Private DNS Resolver 수신(Listening) 엔드포인트 |
| `*.corp.internal` | 온프레미스 DNS |

**구현 방법:**
1. 각 클라우드에 인바운드 DNS 엔드포인트 생성
2. 조건부 포워딩 규칙 설정 (도메인 접미사 기반)
3. 온프레미스 DNS 서버 또는 허브 VPC의 DNS를 중앙 포워더로 사용

:::note
**팁:** Route 53 VPC Resolver의 아웃바운드 엔드포인트를 허브로 사용하면, AWS에서 Azure/Google Cloud의 프라이빗 레코드를 조회할 수 있습니다.
:::

## 자주 하는 실수

- **이그레스 비용을 사전에 추정하지 않음** — 클라우드 간 데이터 이동이 월 수천 달러에 달할 수 있습니다. 아키텍처 설계 시 데이터 흐름과 비용을 함께 계산하세요.
- **DNS 조건부 포워딩을 설정하지 않아 크로스 클라우드 이름 해석 실패** — 각 클라우드의 프라이빗 DNS는 기본적으로 격리되어 있습니다. 인바운드 엔드포인트 + 포워딩 규칙을 반드시 구성하세요.
- **허브 네트워크의 이중화 없이 단일 VPN 터널만 구성** — 허브 장애 시 모든 클라우드 간 통신이 중단됩니다. Active-Active 또는 대체 경로를 확보하세요.

## 체크리스트

- [ ] 클라우드 간 월간 이그레스 비용이 추정되어 있고, 임계치 알림이 설정되어 있는가?
- [ ] DNS 조건부 포워딩으로 모든 클라우드의 프라이빗 레코드가 상호 해석 가능한가?
- [ ] 허브 장애 시 대체 경로(failover)가 테스트되어 있는가?

## 참고하기

### AWS

- [AWS — Hybrid Connectivity](https://docs.aws.amazon.com/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html)
- [AWS Direct Connect](https://aws.amazon.com/ko/directconnect/)
- [AWS Interconnect](https://aws.amazon.com/interconnect/)

### Azure

- [Azure — Hub-spoke Network Topology](https://learn.microsoft.com/azure/architecture/networking/architecture/hub-spoke)
- [Azure ExpressRoute](https://azure.microsoft.com/ko-kr/products/expressroute/)

### Google Cloud

- [Google Cloud — Hybrid and Multi-cloud Network Architectures](https://cloud.google.com/architecture/network-hybrid-multicloud)
- [Google Cloud Interconnect](https://cloud.google.com/network-connectivity/docs/interconnect)

### OCI

- [OCI FastConnect](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/fastconnect.htm)
- [Oracle Interconnect for Azure](https://docs.oracle.com/iaas/Content/multicloud/interconnect-azure.htm)

### 표준 및 커뮤니티

- [Megaport](https://www.megaport.com/) — 글로벌 Cloud Exchange
- [Equinix Fabric](https://www.equinix.com/interconnection-services/equinix-fabric) — 글로벌 Cloud Exchange. 국가별 IX는 국가 가이드 참고
- [NIST Multi-Cloud Security Public Working Group](https://csrc.nist.gov/projects/mcspwg)
- [RFC 1918 — Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)
