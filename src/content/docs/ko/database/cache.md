---
title: "캐시와 인메모리 데이터베이스"
description: "인메모리 캐시의 개념, 캐시 패턴, 벤더별 관리형 서비스를 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

데이터베이스 조회는 디스크 I/O 때문에 메모리 조회보다 느립니다. **인메모리 캐시**는 자주 조회되는 데이터를 메모리에 두어 응답 시간을 줄입니다. Redis 문서는 서버 처리 시간을 서브마이크로초 범위로 설명합니다.

:::note
캐시 운영 시 주의할 안티패턴(영구 저장소처럼 사용, TTL 미설정, 캐시 의존 아키텍처 등)은 [데이터베이스 운영 — 캐시 안티패턴](../../database/operations/#캐시-운영-주의사항)을 참고하세요.
:::

## 캐시 패턴

| 패턴 | 동작 | 적합한 경우 |
| --- | --- | --- |
| **Cache-Aside** | 앱이 캐시 확인 → 미스 시 DB 조회 → 캐시 저장 | 읽기 중심, 가장 일반적 |
| **Write-Through** | 앱이 캐시에 쓰기 → 캐시가 DB에 동기 쓰기 | 일관성 중요, 쓰기 지연 허용 |
| **Write-Behind** | 앱이 캐시에 쓰기 → 캐시가 비동기로 DB에 쓰기 | 쓰기 성능 중요, 일시적 불일치 허용 |
| **Read-Through** | 캐시가 DB 조회를 대행 | 캐시 라이브러리가 DB 연동 지원 시 |

## 벤더별 서비스 비교

| 벤더 | 서비스 | 엔진 | 특징 |
| --- | --- | --- | --- |
| AWS | [ElastiCache for Valkey](https://docs.aws.amazon.com/elasticache/) | Valkey (Redis 포크) | 신규 클러스터 기본 엔진. Serverless 옵션. 검색은 노드형 Valkey 8.2 이상, Serverless Valkey 9.0 또는 9.1 |
| AWS | [ElastiCache for Redis](https://docs.aws.amazon.com/elasticache/) | Redis OSS | 기존 워크로드 호환용 |
| AWS | [MemoryDB for Valkey](https://docs.aws.amazon.com/memorydb/) | Valkey | 내구성 있는 인메모리 DB. 프라이머리 DB로 사용 가능 |
| Azure | [Azure Managed Redis](https://learn.microsoft.com/en-us/azure/redis/overview) | Redis Enterprise | Azure Cache for Redis 후속. Enterprise는 2027-03-31, Basic·Standard·Premium은 2028-09-30 종료 |
| Google Cloud | [Memorystore for Valkey](https://cloud.google.com/memorystore/docs) | Valkey | Cluster Mode Enabled/Disabled. 복제본과 자동 장애 조치 |
| Google Cloud | [Memorystore for Redis](https://cloud.google.com/memorystore/docs) | Redis | 기존 호환용 |
| OCI | [OCI Cache](https://docs.oracle.com/en-us/iaas/Content/ocicache/overview.htm) | Valkey 9.2 (콘솔 기본값, 2026.12). Valkey 8.1·7.2, Redis 7.0 | 관리형 캐시 클러스터 |

:::note
**Valkey란?** Redis가 2024년 라이선스를 변경(BSD → RSALv2/SSPL)하면서, Linux Foundation 산하에서 BSD 라이선스 오픈소스 포크로 나온 프로젝트입니다. 기존 Redis 클라이언트와 호환됩니다. AWS는 신규 ElastiCache 클러스터의 기본 엔진으로 Valkey를 사용합니다. OCI Cache 콘솔은 신규 클러스터에 Valkey 9.2를 기본 선택합니다. Redis 7.0 또는 Valkey 7.2 클러스터를 9.2로 업그레이드하려면 먼저 [Valkey 8.1](https://docs.oracle.com/en-us/iaas/releasenotes/oci-cache/dec2026-valkey-9-2-support.htm)로 업그레이드해야 합니다.
:::

## Valkey/Redis vs Memcached

| 항목 | Valkey/Redis | Memcached |
| --- | --- | --- |
| **데이터 구조** | String, Hash, List, Set, Sorted Set, Stream | 단순 자료형(문자열·객체) |
| **영속성** | RDB/AOF 스냅샷 가능 | 없음 |
| **복제/HA** | 리플리카 지원. 자동 장애 조치는 Sentinel 등으로 구성 | 복제 없음, 자동 장애 조치 없음 |
| **Pub/Sub** | 지원 | 미지원 |
| **적합한 경우** | 세션 스토어, 리더보드, 실시간 분석, Pub/Sub | 단순 캐시 |

## 언제 무엇을 선택할 것인가

| 요구사항 | 권장 |
| --- | --- |
| DB 읽기 부하 분산 (일반 캐시) | ElastiCache·Memorystore Valkey, Azure Managed Redis, OCI Cache (Cache-Aside) |
| 세션 스토어 (TTL + 구조화 데이터) | Valkey / Redis (Hash 타입) |
| 프라이머리 DB 대체 (내구성 필요) | MemoryDB for Valkey |
| 단순 key-value 캐시 | Memcached |
| 실시간 리더보드/카운터 | Valkey / Redis (Sorted Set) |

## 자주 하는 실수

- **캐시를 영구 저장소처럼 사용** — 캐시는 언제든 사라질 수 있습니다. 원본 데이터 없이 캐시에만 저장하면 장애 시 데이터가 유실됩니다.
- **모든 키에 TTL을 설정하지 않음** — TTL 없이 캐시하면 데이터가 영원히 남아 DB와 불일치가 발생하고 메모리가 고갈됩니다.
- **캐시 장애 시 fallback을 구현하지 않음** — 캐시 의존 아키텍처에서 캐시가 죽으면 서비스 전체가 중단됩니다. 캐시 미스 시 DB 직접 조회 경로를 반드시 확보하세요.

## 체크리스트

- [ ] 모든 캐시 키에 비즈니스 요건에 맞는 TTL이 설정되어 있는가
- [ ] 캐시 장애 시 DB 직접 조회로 fallback하는 경로가 구현되어 있는가
- [ ] 캐시 메모리 사용량 모니터링과 eviction 정책(LRU/LFU)을 확인했는가

## 참고하기

### 오픈소스

- [Valkey 공식 사이트](https://valkey.io/) — Linux Foundation 산하 Redis 포크
- [Valkey GitHub](https://github.com/valkey-io/valkey)

### AWS

- [Amazon ElastiCache 문서](https://docs.aws.amazon.com/elasticache/)
- [Amazon MemoryDB 문서](https://docs.aws.amazon.com/memorydb/)

### Azure

- [Azure Managed Redis 문서](https://learn.microsoft.com/en-us/azure/redis/overview)
- [Azure Cache for Redis 종료 FAQ](https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/retirement-faq)

### Google Cloud

- [Memorystore 문서](https://cloud.google.com/memorystore/docs)

### OCI

- [OCI Cache 문서](https://docs.oracle.com/en-us/iaas/Content/ocicache/overview.htm)
