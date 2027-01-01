---
title: "Managed RDB"
description: "Compares the difference between managed RDB and cloud-native DB, HA configuration, and PITR across vendors."
---

> Last reviewed: December 2026

## Overview

Running a database on-premises requires you to handle server installation, OS patching, DB engine installation, backup configuration, replication setup, and failover entirely yourself. A **managed RDB** has the vendor take on this operational burden instead, letting you focus solely on data and queries.

:::note
For those familiar with AWS RDS: Azure has Azure SQL/Flexible Server, Google Cloud has Cloud SQL, and OCI has Autonomous Database.
:::

### The changing role of the DBA

| Area | On-premises DBA | Managed RDB environment |
| --- | --- | --- |
| OS/patch management | Performed directly | Handled by the vendor |
| Backup/recovery | Writing and testing scripts | Automatic backup + built-in PITR |
| HA/replication setup | Designed and operated directly | A multi-AZ checkbox |
| Performance tuning | Both queries and infrastructure | **Focus on query/schema optimization** |
| Capacity planning | Purchasing/expanding disks | Online expansion or auto-scaling |

:::caution
Choose managed by default unless there's a specific reason not to. Installing directly on a VM makes sense when there's a clear requirement, such as "the managed offering doesn't support this engine/version," "OS-level access is required," or "reducing BYOL license costs."
:::

:::note
For operations after choosing a DB — scaling patterns, query performance, caching, HA, backup — see [Database Operations](../../database/operations/).
:::

## Product comparison

### General-purpose managed RDB

| Vendor | Product | Type | Supported engines |
| --- | --- | --- | --- |
| AWS | RDS | Managed | MySQL, PostgreSQL, MariaDB, Oracle, SQL Server, IBM Db2. [Blue/Green Deployments](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-rds-blue-green-encryption-changes/) support encrypting unencrypted databases and changing KMS keys with minimal downtime for MySQL, PostgreSQL, and MariaDB (including Aurora, excluding Global Databases) (Dec 2026) |
| AWS | Aurora | **Native** | MySQL/PostgreSQL compatible. In-house designed distributed storage. Supports Aurora PostgreSQL Limitless Database (automated horizontal sharding, GA) |
| AWS | Aurora DSQL | **Native** | PostgreSQL-compatible distributed SQL. Serverless. Designed for 99.99% single-Region / 99.999% multi-Region availability. GA (May 2025). CDC support GA (Jul 2026). Audit logging GA (Nov 2026). [SAVEPOINT](https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-dsql-savepoints/) support GA (Dec 2026; serialization failure SQLSTATE 40001 still requires full transaction rollback) |
| Azure | Azure SQL Database / SQL Managed Instance | Managed | Based on SQL Server. Database Agents in Preview (Fabric Database Hub; manual response required) |
| Azure | Azure Database for MySQL/PostgreSQL (Flexible Server) | Managed | Managed open-source engines. PostgreSQL supports Elastic Clusters (Citus-based horizontal sharding), percentage-based storage autogrow for Premium SSD v2 (GA, Dec 2026), PITR backup immutability (Preview, Nov 2026; cannot be disabled once enabled, Elastic Clusters not supported), the PostgreSQL 19 AI extension stack (azure_ai, pg_diskann, Apache AGE, pgvector; Preview, Dec 2026, Flexible Server only), and Database Agents in limited preview (VS Code; approval required) |
| Azure | Azure HorizonDB | **Native** | PostgreSQL compatible. Disaggregated compute and distributed storage. Built-in vector indexing (pgvector, DiskANN). GA (Nov 2026) |
| Google Cloud | Cloud SQL | Managed | MySQL, PostgreSQL, SQL Server. Cloud SQL for MySQL blue-green deployments GA (Nov 2026) |
| Google Cloud | AlloyDB | **Native** | PostgreSQL compatible. In-house design. Built-in vector search. AlloyDB Omni (K8s Operator 1.9.0 GA) for on-premises/multicloud. PostgreSQL 18 compatible. AlloyDB Express (PostgreSQL 18, scale-to-zero and monthly free tier for the first 12 months) Preview (Nov 2026) |
| OCI | Autonomous AI Database | **Native** | Based on Oracle DB. Automatic tuning/patching/scaling |
| OCI | MySQL HeatWave / OCI Database with PostgreSQL | Managed | Managed MySQL (unified OLTP + OLAP processing) and PostgreSQL |

### What is a cloud-native DB

Standard managed offerings (RDS, Cloud SQL) use the existing DB engine as-is, with only operations automated. **Cloud-native DBs** such as Aurora and AlloyDB have a fundamentally different architecture, having designed the storage layer themselves.

| Item | Standard managed | Cloud-native |
| --- | --- | --- |
| **Storage** | Block disk attached to the instance | Distributed storage decoupled from compute |
| **Replication** | Full data copy to a separate instance | The storage layer itself is multi-AZ replicated |
| **Adding a read replica** | Requires copying data (slow) | Shares the same storage (fast) |
| **Failover** | Switch to a standby instance (tens of seconds) | Attach new compute (seconds) |
| **Capacity** | Initial disk size specified; auto-scaling available for some products | Auto-scaling |

:::note
According to the October 2026 announcement, RDS for Oracle and SQL Server can also auto-scale additional storage volumes when a maximum limit is configured ([AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-rds-oracle-sqlserver-autoscaling-additional-storage-volumes/)), and as of December 2026, DB instances using additional storage volumes also support cross-Region automated backups (GA).
:::

### Globally distributed DB

A DB that distributes data worldwide across regions and allows reads/writes in each region. Unlike a standard managed offering's "cross-region read replica," some services support **multi-region writes**.

| Type | Vendor | Product | Multi-region writes | Consistency |
| --- | --- | --- | --- | --- |
| **RDB** | AWS | Aurora Global Database | — (reads distributed only; writes single-region) | Strong consistency (primary) |
| **RDB** | AWS | Aurora DSQL | Supported (active-active multi-region; three-active configuration with reads and writes in all three Regions) | Strong consistency (distributed transactions) |
| **RDB** | Google Cloud | Spanner (GoogleSQL / PostgreSQL interface) | Supported | Strong consistency (global transactions) |
| **NoSQL** | Azure | Cosmos DB | Supported | 5 selectable consistency levels |
| **NoSQL** | AWS | DynamoDB Global Tables | Supported | Eventual consistency (MREC) or strong consistency (MRSC) |
| **RDB** | OCI | Autonomous Data Guard / Globally Distributed Autonomous AI Database | Autonomous Data Guard is single-region write (cross-region replication); Globally Distributed supports cross-region shard placement | Strong consistency (primary / per shard) |

### Why global DBs are hard

Synchronizing data across regions is constrained by physics (the speed of light). Intercontinental RTT can reach hundreds of milliseconds, so synchronously replicating every write drastically degrades performance.

| Trade-off | Description |
| --- | --- |
| **Strong consistency + multi-region writes** | Supported by Spanner, Aurora DSQL, and DynamoDB Global Tables (MRSC). Consider cross-region write latency and cost |
| **Eventual consistency + multi-region writes** | DynamoDB Global Tables (MREC), Cosmos DB. Requires a conflict-resolution strategy |
| **Strong consistency + single-region writes** | Aurora Global DB. Only reads are distributed. Simplest but has write latency |

:::caution
Global DBs are expensive and complex to design. For most workloads, review in this order:
1. Is a single region sufficient? (Solve read latency with CDN + API caching)
2. Do only reads need to be distributed? (Cross-region read replica)
3. Do writes also need to be distributed? (Global DB — requires accepting conflict-resolution/consistency trade-offs)
:::

## Key differences

**AWS Aurora** — MySQL/PostgreSQL compatible. Storage is automatically replicated as 6 copies across 3 AZs. Aurora Serverless can bring compute cost to zero while idle (storage is still billed). Aurora PostgreSQL offers database branching (Preview, Dec 2026; PostgreSQL 17 and higher, billed for branch serverless compute and changed data), continuous replication integration with Amazon S3 Tables (Preview, Dec 2026; PostgreSQL 16.4, 17.4, and 18.3 and higher), and data groups for multi-tenant isolation in a shared cluster (Preview, Dec 2026; limited to PostgreSQL 19 beta 4 in the Amazon RDS Database Preview environment). Aurora MySQL (limited to Aurora MySQL 8.4 in select regions) and Aurora PostgreSQL (limited to PostgreSQL 19.0 in the Amazon RDS Database Preview Environment) offer database cluster groups for managing and routing across multiple clusters (Preview, Dec 2026).

**Azure SQL Database** — Based on SQL Server. Provides the smoothest migration path for existing SQL Server workloads. Scales up to 128TB for a single database (100TB for an elastic pool) in the Hyperscale tier and supports up to four active geo-replicas (GA, Nov 2026). The [Upgrade to Hyperscale experience](https://learn.microsoft.com/ssms/migrate/upgrade-to-azure-sql-hyperscale) in SSMS 22 or later integrates assessment, pool provisioning, and BACPAC migration in Preview (Dec 2026); databases larger than 200 GB require Azure DMS. [mssql-python](https://techcommunity.microsoft.com/blog/sqlserver/mssql-python-1-19-and-1-20-native-vectors-table-valued-parameters-retries-and-ca/4583441) for Python and [tedious](https://techcommunity.microsoft.com/blog/sqlserver/native-vector-support-in-tedious-for-node-js/4583440) for Node.js support native reads and writes of the vector data type (GA, Dec 2026). The Azure SQL Managed Instance Next-gen General Purpose tier supports zone redundancy (GA, Nov 2026), subject to regional support for Azure Elastic SAN ZRS. Database Agents, which detects and investigates supported performance issues and provides guidance, is in Preview in Fabric Database Hub and requires manual response for all changes. Database Agents for Azure Database for PostgreSQL flexible server is available as a limited preview in Visual Studio Code and requires approval.

**Azure HorizonDB** — PostgreSQL-compatible cloud-native DB (GA, Nov 2026). Provides a disaggregated compute-and-storage architecture with zone-resilient storage by default, along with pgvector and DiskANN vector indexing, Microsoft Foundry integration, and native Terraform (`azurerm` provider) provisioning (GA, Dec 2026).

**Google Cloud AlloyDB** — PostgreSQL compatible. Built-in vector search is a strength for AI workload integration, and PostgreSQL 17 and later support built-in SQL AI functions such as `ai.analyze_sentiment` with smart batching acceleration (GA, Nov 2026). [Optimized AI functions](https://docs.cloud.google.com/alloydb/docs/release-notes#December_22_2026) are generally available (Dec 2026). By default, the first `ai.if()` query and concurrent queries requesting the same model wait up to 60 seconds for proxy model training. AlloyDB Omni enables on-premises and multicloud (including GDC) deployments, with PostgreSQL 18 compatibility and Transparent Data Encryption (TDE) support. AlloyDB Express, aimed at rapid prototyping and agentic workflows, provides scale-to-zero compute when idle and a monthly free tier for the first 12 months (Preview, Nov 2026; PostgreSQL 18 only).

**OCI Autonomous AI Database** — Based on Oracle DB. Automatic tuning, automatic patching, automatic scaling. Autonomous AI Database Serverless also offers Autonomous AI Vector Database for RAG, vector similarity search, and embedding model management (released Nov 2026). MySQL HeatWave supports unified OLTP+OLAP processing, and OCI Database with PostgreSQL is also available as a managed service.

## Database@Cloud

Oracle is pursuing a strategy of placing its own database directly inside competitors' data centers.

| Service | Location | Characteristics |
| --- | --- | --- |
| [Oracle Database@Azure](https://www.oracle.com/cloud/azure/) | Azure DC | Native provisioning from the Azure Portal. Offered as Oracle AI Database@Azure and supports linking multiple private offers and Azure subscriptions from the same Azure tenant to one OCI tenancy (GA, Oct 2026; one private offer per subscription) |
| [Oracle Database@AWS](https://www.oracle.com/cloud/aws/) | AWS DC | Direct provisioning from the AWS console. Rebranded as Oracle AI Database@AWS. Supported regions and per-service physical zone availability continue to expand; see the [official Regional Availability documentation](https://docs.oracle.com/en-us/iaas/Content/database-at-aws/oaaws-regions.htm) for the latest list |
| [Oracle Database@Google Cloud](https://www.oracle.com/cloud/google/) | Google Cloud DC | Used directly from the Google Cloud console. Offered as Oracle AI Database@Google Cloud, supporting OCI-managed Exadata infrastructure and Autonomous AI Database inside Google Cloud data centers |

With the app and DB in the same data center, this minimizes latency, eliminates egress cost, and satisfies data sovereignty requirements.

## What to choose when

| Situation | Recommendation |
| --- | --- |
| MySQL/PostgreSQL + high availability + automatic storage expansion | AWS Aurora |
| Migrating an existing SQL Server workload | Azure SQL Database |
| PostgreSQL + integrated AI/vector search | Google Cloud AlloyDB, Azure HorizonDB |
| Oracle DB + automatic tuning/patching | OCI Autonomous AI Database |
| Zero compute cost while idle (dev/test) | Aurora Serverless, Azure SQL Serverless |
| Unified OLTP + OLAP MySQL | OCI MySQL HeatWave |

## Common mistakes

- **Single-AZ deployment** — Deploying a production DB in a single AZ means the service goes down completely if that AZ fails. Always enable multi-AZ.
- **Not testing backups** — Setting up automatic backups without actually testing recovery can mean recovery fails or takes longer than expected during an incident.
- **Operating without indexes** — Operating without proper indexes causes query performance to degrade sharply as data grows, and full table scans increase DB load.

## Checklist

- [ ] Have you enabled multi-AZ (or another high-availability configuration)?
- [ ] Have you set up automatic backups and performed a recovery test?
- [ ] Have you enabled and are you monitoring the slow query log?
- [ ] Have you configured connection pooling (RDS Proxy, PgBouncer, etc.)?

## References

### AWS

- [Amazon RDS documentation](https://docs.aws.amazon.com/ko_kr/rds/)
- [Amazon Aurora documentation](https://docs.aws.amazon.com/ko_kr/AmazonRDS/latest/AuroraUserGuide/)

### Azure

- [Azure SQL Database documentation](https://learn.microsoft.com/ko-kr/azure/azure-sql/)
- [Azure Database for PostgreSQL documentation](https://learn.microsoft.com/ko-kr/azure/postgresql/)
- [Azure HorizonDB documentation](https://learn.microsoft.com/azure/horizondb/overview/overview)

### Google Cloud

- [Cloud SQL documentation](https://cloud.google.com/sql/docs)
- [AlloyDB documentation](https://cloud.google.com/alloydb/docs)

### OCI

- [OCI Autonomous Database documentation](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/index.html)
- [OCI MySQL HeatWave documentation](https://docs.oracle.com/en-us/iaas/mysql-database/index.html)
