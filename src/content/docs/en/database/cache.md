---
title: "Cache and In-Memory Databases"
description: "Compares the concept of in-memory caching, cache patterns, and vendor-managed services."
---

> Last reviewed: December 2026

## Overview

Database lookups are slower than memory access because of disk I/O. An **in-memory cache** keeps frequently accessed data in memory and reduces response time. Redis documentation describes server processing time as being in the sub-microsecond range.

:::note
For anti-patterns to watch for when operating a cache (using it as permanent storage, not setting TTLs, cache-dependent architecture, etc.), see [Database Operations — Cache Anti-Patterns](../../database/operations/#cache-operations-considerations).
:::

## Cache patterns

| Pattern | Behavior | Suitable for |
| --- | --- | --- |
| **Cache-Aside** | App checks the cache → on a miss, queries the DB → stores it in the cache | Read-heavy, most common |
| **Write-Through** | App writes to the cache → the cache synchronously writes to the DB | Consistency matters, write latency tolerable |
| **Write-Behind** | App writes to the cache → the cache asynchronously writes to the DB | Write performance matters, temporary inconsistency tolerable |
| **Read-Through** | The cache performs the DB lookup on the app's behalf | When the cache library supports DB integration |

## Comparison of vendor services

| Vendor | Service | Engine | Characteristics |
| --- | --- | --- | --- |
| AWS | [ElastiCache for Valkey](https://docs.aws.amazon.com/elasticache/) | Valkey (Redis fork) | Default engine for new clusters. Serverless option. Search requires node-based Valkey 8.2 or later, and Serverless Valkey 9.0 or 9.1 |
| AWS | [ElastiCache for Redis](https://docs.aws.amazon.com/elasticache/) | Redis OSS | For compatibility with existing workloads |
| AWS | [MemoryDB for Valkey](https://docs.aws.amazon.com/memorydb/) | Valkey | Durable in-memory database. Usable as a primary DB |
| Azure | [Azure Managed Redis](https://learn.microsoft.com/en-us/azure/redis/overview) | Redis Enterprise | Successor to Azure Cache for Redis. Enterprise retires on 2027-03-31; Basic, Standard, and Premium retire on 2028-09-30 |
| Google Cloud | [Memorystore for Valkey](https://cloud.google.com/memorystore/docs) | Valkey | Cluster Mode Enabled/Disabled. Replicas and automatic failover |
| Google Cloud | [Memorystore for Redis](https://cloud.google.com/memorystore/docs) | Redis | For existing compatibility |
| OCI | [OCI Cache](https://docs.oracle.com/en-us/iaas/Content/ocicache/overview.htm) | Valkey 9.2 (Console default, Dec 2026). Valkey 8.1 and 7.2, Redis 7.0 | Managed cache cluster |

:::note
**What is Valkey?** When Redis changed its license in 2024 (BSD → RSALv2/SSPL), Valkey emerged as a BSD-licensed open-source fork under the Linux Foundation. It is compatible with existing Redis clients. AWS uses Valkey as the default engine for new ElastiCache clusters. The OCI Cache Console defaults to Valkey 9.2 for new clusters. To upgrade a Redis 7.0 or Valkey 7.2 cluster to 9.2, upgrade to [Valkey 8.1](https://docs.oracle.com/en-us/iaas/releasenotes/oci-cache/dec2026-valkey-9-2-support.htm) first.
:::

## Valkey/Redis vs. Memcached

| Item | Valkey/Redis | Memcached |
| --- | --- | --- |
| **Data structures** | String, Hash, List, Set, Sorted Set, Stream | Simple types (strings and objects) |
| **Persistence** | RDB/AOF snapshots possible | None |
| **Replication/HA** | Replicas supported. Automatic failover is configured with Sentinel or equivalent | No replication, no automatic failover |
| **Pub/Sub** | Supported | Not supported |
| **Suitable for** | Session store, leaderboards, real-time analytics, Pub/Sub | Simple caching |

## What to choose when

| Requirement | Recommendation |
| --- | --- |
| DB read load distribution (general cache) | ElastiCache and Memorystore Valkey, Azure Managed Redis, OCI Cache (Cache-Aside) |
| Session store (TTL + structured data) | Valkey / Redis (Hash type) |
| Primary DB replacement (durability required) | MemoryDB for Valkey |
| Simple key-value cache | Memcached |
| Real-time leaderboard/counters | Valkey / Redis (Sorted Set) |

## Common mistakes

- **Using the cache as permanent storage** — A cache can disappear at any time. If original data isn't stored elsewhere, an outage causes data loss.
- **Not setting a TTL on every key** — Caching without TTLs leaves data around forever, causing inconsistency with the DB and eventual memory exhaustion.
- **Not implementing a fallback for cache failure** — In a cache-dependent architecture, if the cache goes down the entire service can stop. Always secure a direct-to-DB path for cache misses.

## Checklist

- [ ] Does every cache key have a TTL set that matches business requirements?
- [ ] Is a fallback path to query the DB directly implemented for cache failures?
- [ ] Have you checked cache memory usage monitoring and the eviction policy (LRU/LFU)?

## References

### Open source

- [Valkey official site](https://valkey.io/) — a Redis fork under the Linux Foundation
- [Valkey GitHub](https://github.com/valkey-io/valkey)

### AWS

- [Amazon ElastiCache documentation](https://docs.aws.amazon.com/elasticache/)
- [Amazon MemoryDB documentation](https://docs.aws.amazon.com/memorydb/)

### Azure

- [Azure Managed Redis documentation](https://learn.microsoft.com/en-us/azure/redis/overview)
- [Azure Cache for Redis retirement FAQ](https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/retirement-faq)

### Google Cloud

- [Memorystore documentation](https://cloud.google.com/memorystore/docs)

### OCI

- [OCI Cache documentation](https://docs.oracle.com/en-us/iaas/Content/ocicache/overview.htm)
