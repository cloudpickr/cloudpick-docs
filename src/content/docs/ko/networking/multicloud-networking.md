---
title: "멀티클라우드 네트워크 설계 기초"
description: "멀티클라우드 네트워크를 시작하기 위한 CIDR 계획, 클라우드 간 연결 방식 비교, 선택 기준을 설명합니다."
---

> 문서 기준: 2026년 12월

:::note
트랜짓 아키텍처, 이그레스 비용, DNS 통합 등 심화 내용은 [멀티클라우드 네트워크 아키텍처](../../networking/multicloud-connectivity/)를 참고하세요.
:::

## 왜 클라우드 간 네트워킹이 중요한가

멀티클라우드 환경에서 가장 먼저 부딪히는 기술적 과제는 "**클라우드 A의 워크로드가 클라우드 B의 워크로드와 어떻게 통신하는가?**" 입니다. 단일 벤더 내에서는 VPC 피어링이나 프라이빗 링크로 간단히 해결되지만, 벤더 경계를 넘으면 네트워크 설계, 비용, 보안 모두 복잡해집니다.

## CIDR 계획 — IP 충돌 방지

멀티클라우드의 첫 번째 규칙: **모든 클라우드의 VPC/VNet CIDR이 겹치지 않아야 합니다.**

IP가 겹치면 라우팅이 불가능하고, 나중에 변경하려면 워크로드를 재배포해야 합니다. 처음부터 전체 IP 공간을 계획하세요.

### 분할 원칙

CIDR 분할에서 중요한 것은 특정 벤더에 특정 대역을 배정하는 규칙이 아니라, 다음 원칙입니다.

- **겹치지 않게** — 모든 클라우드·온프레미스의 대역이 서로 중복되지 않도록 전체 IP 공간을 사전에 나눕니다.
- **성장 여지 확보** — 리전·환경(prod/dev)·워크로드 증가를 감안해 각 영역에 넉넉한 블록을 남깁니다.
- **온프레미스 포함** — 하이브리드 연결이 있거나 예정이라면 온프레미스 대역도 반드시 계획에 포함합니다.
- **일관된 크기 단위** — 예컨대 벤더별로 `/16`을 배정하고 그 안에서 `/24` 서브넷으로 나누면 관리와 확장이 단순해집니다.

RFC 1918 프라이빗 대역(`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`)을 위 원칙에 따라 나누면 됩니다. 아래는 **하나의 배치 예시**일 뿐이며, 어떤 대역을 어느 벤더에 두는지는 조직 상황에 맞게 정하면 됩니다.

| 대역 (예시) | 배치 (예시) | 세부 분할 (예시) |
| --- | --- | --- |
| `10.0.0.0/8` | 벤더 A | `10.0.0.0/16` (prod), `10.1.0.0/16` (dev) |
| `172.16.0.0/12` | 벤더 B | `172.16.0.0/16` (prod), `172.17.0.0/16` (dev) |
| `192.168.0.0/16` | 벤더 C / 기타 | `192.168.0.0/20`, `192.168.16.0/20` |

:::note
대역 크기가 서로 다르므로(`/8` > `/12` > `/16`), 가장 많은 서브넷·리전이 필요한 영역에 더 큰 대역을 배치하는 식으로 조정하세요.
:::

### 주의사항

- Google Cloud는 VPC가 글로벌이므로 리전별 서브넷만 다르면 됩니다
- Azure VNet은 리전 단위이므로 리전마다 별도 CIDR 할당 필요

## 클라우드 간 연결 방식

### Site-to-Site VPN

가장 빠르게 시작할 수 있는 방법입니다. 인터넷을 통해 IPsec 터널을 구성합니다.

| 항목 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **서비스명** | Site-to-Site VPN | VPN Gateway | Cloud VPN | Site-to-Site VPN |
| **최대 대역폭** | 5 Gbps (대용량 터널; 표준 1.25 Gbps) | 10 Gbps (VpnGw5AZ) | 3 Gbps (HA VPN) | 인터넷 회선 의존 (다중 터널 ECMP 확장) |
| **HA 구성** | 2 터널 기본 제공 | Active-Active 모드 | HA VPN (99.99% SLA) | 이중화 터널 권장 |
| **비용 (예시)** | $0.05/h (표준, US 기준) + 이그레스 | 시간당 과금 + 이그레스 (SKU·리전별 상이) | $0.05–$0.075/h (터널당) + 이그레스 | VPN 연결 무료 + 이그레스 (월 10TB 무료) |

> 위 수치는 문서 작성 시점 기준이며 변동될 수 있습니다. 최신 가격은 각 벤더 공식 가격표를 확인하세요.

**AWS ↔ Google Cloud 연결 예시:**
1. AWS에서 Customer Gateway(Google Cloud의 외부 IP) + VPN Connection 생성
2. Google Cloud에서 External VPN Gateway(AWS의 외부 IP) + HA VPN 터널 생성
3. BGP로 경로 교환 (AWS ASN: 64512, Google Cloud ASN: 65001 등)

:::note
**언제 사용:** 대역폭 1Gbps 이하, 빠른 PoC, 비용 민감한 환경
:::

### 전용 연결 (Dedicated Interconnect)

물리적 전용 회선으로 연결합니다. 지연시간이 낮고 대역폭이 크지만, 설치에 수 주가 걸립니다.

| 항목 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **서비스명** | Direct Connect | ExpressRoute | Cloud Interconnect | FastConnect |
| **최대 대역폭** | 400 Gbps (일부 위치) | 400 Gbps (ExpressRoute Direct, 일부 위치) | 400 Gbps (번들 최대 3.2 Tbps) | 400 Gbps |
| **접속 거점 (PoP)** | 벤더별 IX/컬로케이션. 국가 가이드 참고 | 동일 | 동일 | 동일 |
| **최소 약정** | 없음 (포트 시간당 과금) | 없음 (월정액 종량제; 파트너 약정 별도) | 없음 | 없음 (포트 시간당 과금) |
| **이그레스 할인** | 일반 인터넷 대비 할인 (리전별 상이) | Metered/Unlimited 선택 (Unlimited·Local 포함) | 일반 대비 할인 | 프라이빗 VC 데이터 전송 무료 ($0) |

> 위 수치는 문서 작성 시점 기준이며 변동될 수 있습니다. 최신 가격은 각 벤더 공식 가격표를 확인하세요.

:::note
**Azure ExpressRoute의 특이점:** Unlimited Data 플랜 또는 Local 회선을 선택하면 이그레스 요금이 회선 요금에 포함되어, 대량 데이터 이동 시 비용 예측에 유리할 수 있습니다.
:::

### Cloud Exchange (Megaport, Equinix Fabric)

Cloud Exchange는 하나의 물리적 연결로 여러 클라우드에 동시 접속할 수 있는 서비스입니다. 여러 클라우드를 동시에 연결할 때 운영 효율이 높은 방식입니다.

```mermaid
graph LR
    AWS[AWS DX] --> IX[Cloud Exchange · IX]
    Azure[Azure ER] --> IX
    GCP[Google Cloud CI] --> IX
    OCI[OCI FC] --> IX
```

**Cloud Exchange 선택지 (글로벌):**
- **Megaport**, **Equinix Fabric** — 다수 리전에 PoP. 대상 국가의 로컬 PoP 여부는 국가 가이드에서 확인
- 국가별 로컬 IX는 각 국가 가이드를 참고하세요

:::note
**언제 사용:** 3개 이상의 클라우드를 연결할 때, 온프레미스도 함께 연결할 때
:::

### 연결 방식 선택 가이드

| 기준 | Site-to-Site VPN | 전용 연결 (DX/ER/CI/FC) | Cloud Exchange |
| --- | --- | --- | --- |
| **대역폭** | 1–5 Gbps (터널당) | 10–400 Gbps | 1–10 Gbps |
| **지연 시간** | 인터넷 경유 (변동) | 전용 회선 (안정) | 전용 회선 (안정) |
| **구축 시간** | 수 분–수 시간 | 수 주–수 개월 | 수일–수 주 |
| **초기 비용** | 낮음 | 높음 (포트비, 회선비) | 중간 |
| **월 데이터 전송량** | < 1TB | > 5TB | 1–5TB |
| **연결 대상** | 1:1 (클라우드 2개) | 1:1 | 1:N (여러 클라우드 동시) |
| **적합한 상황** | PoC, 소규모, 빠른 시작 | 대용량, 안정성 필수, 프로덕션 | 3개 이상 클라우드 연결, 유연성 |

## 설계 시 체크리스트

- [ ] 모든 클라우드/온프레미스의 CIDR이 겹치지 않는가?
- [ ] 연결 방식(VPN vs 전용 연결 vs Cloud Exchange)을 대역폭/비용 기준으로 선택했는가?
- [ ] 이그레스 비용을 월 단위로 추정했는가?
- [ ] DNS 조건부 포워딩으로 크로스 클라우드 이름 해석이 가능한가?
- [ ] 허브 장애 시 대체 경로(failover)가 있는가?
- [ ] 보안 그룹/방화벽 규칙이 클라우드 간 트래픽을 허용하는가?

## 자주 하는 실수

- **CIDR 계획 없이 각 클라우드에서 기본 VPC 사용** — IP 대역이 겹쳐 나중에 연결이 불가능합니다. 처음부터 전체 IP 공간을 벤더별로 분할 계획하세요.
- **PoC에서 사용한 VPN을 그대로 프로덕션에 사용** — 대역폭 부족과 인터넷 경유 지연 변동으로 장애가 발생합니다. 월 1TB 이상이면 전용 연결을 검토하세요.
- **보안 그룹/방화벽에서 클라우드 간 트래픽을 허용하지 않음** — VPN/전용 연결을 구성해도 양쪽 방화벽 규칙이 없으면 통신이 안 됩니다.

## 관련 문서

트랜짓 아키텍처 패턴, 이그레스 비용 상세 비교, DNS 통합 전략은 아래 문서에서 다룹니다.

- [멀티클라우드 커넥티비티 (심화)](../../networking/multicloud-connectivity/)

## 참고하기

### AWS

- [AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html)

### Azure

- [Azure ExpressRoute](https://learn.microsoft.com/azure/expressroute/expressroute-introduction)

### Google Cloud

- [Google Cloud Interconnect](https://cloud.google.com/network-connectivity/docs/interconnect/concepts/overview)

### OCI

- [OCI FastConnect](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/fastconnect.htm)

### 표준·상호연결

- [RFC 1918 — Address Allocation for Private Internets](https://datatracker.ietf.org/doc/html/rfc1918)
- [Megaport](https://www.megaport.com/) — 글로벌 Cloud Exchange
- [Equinix Fabric](https://www.equinix.com/product-solutions/connectivity/fabric) — 글로벌 Cloud Exchange. 국가별 IX는 국가 가이드 참고
