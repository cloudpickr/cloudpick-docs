---
title: "Data Analytics Platforms"
description: "Compares data warehouses, data lakehouses, and analytics platforms across vendors."
---

> Last reviewed: September 2026

## Overview

:::note[Prerequisites and related documents]
For transactional database selection, see [Managed RDB](../../database/managed-rdb/) and [NoSQL](../../database/nosql/) first. Data ingestion and transformation connect to [Data Pipelines](../../database/data-pipeline/). This document focuses on analytics (OLAP) workloads such as large-scale aggregation, BI, and data warehousing.
:::

### OLTP vs. OLAP — why they're separated

Operational databases ([managed RDB](../../database/managed-rdb/), [NoSQL](../../database/nosql/)) are optimized for transaction processing (OLTP). Aggregating and analyzing large volumes of data requires a separate analytics platform (OLAP).

**Analogy:** An operational DB is a store's checkout counter (fast, individual transaction processing), while a warehouse is the headquarters' business analytics team (aggregating data across all stores to analyze trends). Running business analytics at the checkout counter makes the line grow long.

Running large aggregation queries against an operational DB causes:
- Degraded transaction processing performance (orders slow down)
- Analytical queries against a normalized schema requiring dozens of joins — slow and complex
- Hence the separation: operational DB → ETL → dedicated analytics DB (warehouse)

| Aspect | OLTP (operational DB) | OLAP (analytics platform) |
| --- | --- | --- |
| **Purpose** | Individual transaction processing (orders, payments) | Aggregating/analyzing large volumes of data (revenue trends, user behavior) |
| **Query pattern** | Reading/writing small numbers of rows (ms scale) | Scanning/aggregating large numbers of rows (seconds to minutes) |
| **Data size** | GB-TB | TB-PB |
| **Schema** | Normalized (3NF) | Denormalized (star/snowflake) or schemaless |

## Analytics platform comparison by vendor

| Vendor | Data warehouse | Characteristics | Billing model |
| --- | --- | --- | --- |
| AWS | [Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html) | Cluster-based + Serverless option. Query S3 data directly (Spectrum) | Node-hours or RPU (Serverless) |
| Azure | [Azure Synapse Analytics](https://learn.microsoft.com/azure/synapse-analytics/) | Unified analytics platform (SQL + Spark + Data Explorer). Serverless SQL pool | DWU (dedicated) or query data processed (serverless) |
| Google Cloud | [BigQuery](https://cloud.google.com/bigquery/docs) | Fully serverless. No infrastructure management. Built-in ML (BQML) | Query data scanned, or slots (reserved capacity) |
| OCI | [OCI Analytics Cloud](https://docs.oracle.com/en-us/iaas/analytics-cloud/index.html) + [Autonomous Data Warehouse](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/index.html) | Auto-tuning based on Oracle DB. Integrated BI visualization | OCPU-hours |

### Key differences

**BigQuery (Google Cloud)** — Fully serverless, requiring no cluster management. Billed based on the amount of data scanned per query, and BigQuery ML supports SQL-based ML training. Gemini models can be used directly in generative AI functions (see the [official docs](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview) for supported models), and Conversational Analytics (GA) enables natural-language data analysis. MCP (Model Context Protocol) integration allows building agent-based analytics workflows. Cross-cloud connections (GA) can query data in AWS, Azure, and Salesforce Data 360 from all BigQuery regions. [Release notes](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

BigQuery Storage API `v1beta1` shuts down on August 31, 2027. Migrate clients using it to `v1`. Since November 20, 2026, access has been limited to projects with recorded usage from March 1 through August 31, 2026. [Official reference](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

**Redshift (AWS)** — Offers both cluster-based and Serverless options. Data in S3 can be queried directly via Redshift Spectrum, making integration with a data lake straightforward. AI-driven scaling is now the default for new Serverless workgroups (Apr 2026). Three-year Serverless Reservations are available for cost savings.

Snapshot restores now automatically preserve zero-ETL and S3 event integrations (Jul 2026). [Serverless express configuration](https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/) is generally available in commercial Regions that support Redshift Serverless (Dec 2026). There are no charges while the endpoint is idle. Redshift now supports [multi-statement transactions, automatic write-conflict resolution, and time travel](https://aws.amazon.com/about-aws/whats-new/2026/11/redshift-time-travel-multi-statement/) for Apache Iceberg tables (Nov 2026).

**Synapse (Azure)** — Provides SQL analytics, Apache Spark, and Data Explorer on a single platform. The serverless SQL pool can query a data lake directly, and it integrates natively with Power BI. Integration into Microsoft Fabric is ongoing. Fabric continues to add features including enhanced VS Code integration, improved notebook resiliency, expanded ML and governance capabilities, and new real-time data processing features.

[Fabric HorizonDB](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498), serverless PostgreSQL in Microsoft Fabric, is in public preview. [Fabric apps](https://news.microsoft.com/events/ignite/2026/book-of-news) is generally available for building apps with governed data. Its [Microsoft Copilot app creation integration](https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/) is in Frontier public preview (Nov 2026).

**Autonomous DW (OCI)** — Based on Oracle Database, it offers auto-tuning and auto-scaling. Highly compatible with existing Oracle workloads. Oracle announced plans to offer [Snowflake AI Data Cloud](https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/) as a first-party service on OCI (Oct 2026).

## Data lake vs. data warehouse vs. lakehouse

| Architecture | Characteristics | Suitable for |
| --- | --- | --- |
| **Data lake** | Stores raw data as-is (S3/ADLS/GCS). Schema-on-read | Storing large volumes of varied-format data, ML training data |
| **Data warehouse** | Stores refined data in a structured form. Schema-on-write | Structured data analytics, BI reporting, dashboards |
| **Lakehouse** | Adds warehouse capabilities on top of a lake (Delta Lake, Iceberg) | When you want to unify both |

Lakehouse approach by vendor:

| Vendor | Lakehouse approach |
| --- | --- |
| AWS | S3 + Glue Catalog + Redshift Spectrum + Athena (Apache Iceberg support). Redshift Iceberg and third-party catalog discovery are generally available; Athena powered by DuckDB is in preview (Dec 2026, workgroup option); EMR and Redshift DuckDB support is planned. |
| Azure | ADLS Gen2 + Synapse + Delta Lake (unified via Microsoft Fabric) |
| Google Cloud | GCS + BigQuery (external table integration via BigLake) |
| OCI | Object Storage + Autonomous DW + OCI Data Flow (Spark) |

- **AWS** — Redshift Iceberg transactions and time travel are generally available. Glue Data Catalog discovery of datasets in Snowflake Horizon Catalog and Databricks Unity Catalog is generally available.
- **AWS** — [Athena powered by DuckDB](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb/) is in preview as a workgroup option (Dec 2026). DuckDB support for EMR and Redshift is [planned](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/).

## BI visualization tools

Turning analysis results into something people can see requires a BI (Business Intelligence) tool.

| Vendor | BI tool | Characteristics |
| --- | --- | --- |
| AWS | [AWS Quick Sight](https://aws.amazon.com/quick/) | BI functionality under AWS Quick (formerly QuickSight). AI-agent-based natural language querying, dashboards, analytics. Also accessible via the Quick Desktop app |
| Azure | [Power BI](https://powerbi.microsoft.com/) | Widest user base, Excel-friendly, Copilot integration |
| Google Cloud | [Looker / Looker Studio](https://cloud.google.com/looker) | LookML-based semantic layer; Looker Studio is free |
| OCI | [OCI Analytics Cloud](https://docs.oracle.com/en-us/iaas/analytics-cloud/index.html) | Oracle-native, self-service visualization |
| 3rd party | Tableau, Metabase, Apache Superset | Vendor-neutral, useful in multi-cloud environments |

Why BI tools matter:
- Business users who don't know SQL can still use data
- Real-time monitoring via dashboards
- Self-service analytics relieves the data team's bottleneck

## Selection criteria

| Criterion | Recommendation |
| --- | --- |
| Minimize infrastructure management + query-based billing | BigQuery |
| Integrating with an existing AWS data lake (S3) | Redshift + Spectrum |
| Unified SQL + Spark + BI platform | Synapse / Microsoft Fabric |
| Oracle DB workload + auto-tuning | OCI Autonomous DW |
| Cost predictability (fixed capacity) | Redshift cluster / BigQuery reserved slots |
| Intermittent analytics (minimize cost) | BigQuery on-demand / Redshift Serverless / Synapse serverless |

## Common mistakes

- **Running analytical queries directly against the operational DB** — Without separating OLTP and OLAP, analytical queries degrade transaction processing performance. Always split off a dedicated analytics platform.
- **Overusing `SELECT *` under scan-based billing** — In scan-volume-based billing models like BigQuery, not specifying only the needed columns can increase cost by tens of times.
- **Loading data into a data lake without governance** — Piling up data with no schema management, access control, or data catalog turns it into a "data swamp."

## Checklist

- [ ] Are OLTP (operational) and OLAP (analytics) workloads physically separated?
- [ ] Do you understand the analytics platform's billing model (scan volume/slots/nodes) and have you set a cost ceiling?
- [ ] Is a data catalog and access control policy in place?

## References

### AWS

- [Amazon Redshift documentation](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html)
- [AWS Quick documentation](https://docs.aws.amazon.com/quick/latest/userguide/what-is.html)
- [AWS Quick Desktop download](https://aws.amazon.com/quick/download/)

### Azure

- [Azure Synapse Analytics documentation](https://learn.microsoft.com/azure/synapse-analytics/)

### Google Cloud

- [Google BigQuery documentation](https://cloud.google.com/bigquery/docs)

### OCI

- [OCI Autonomous Data Warehouse documentation](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/index.html)

### Standards and community

- [Apache Iceberg](https://iceberg.apache.org/)
- [Delta Lake](https://delta.io/)
