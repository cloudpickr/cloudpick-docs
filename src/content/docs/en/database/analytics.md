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
| Azure | [Azure Synapse Analytics](https://learn.microsoft.com/azure/synapse-analytics/) · [Microsoft Fabric](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview) | Synapse SQL/Spark. Fabric OneLake. Data Explorer ended 2025-10-07 | DWU or data processed; Fabric capacity |
| Google Cloud | [BigQuery](https://cloud.google.com/bigquery/docs) | Fully serverless. No infrastructure management. Built-in ML (BQML) | Query data scanned, or slots (reserved capacity) |
| OCI | [Autonomous AI Lakehouse](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/about-autonomous-database-workloads.html) | ADW successor. Iceberg. Auto-tune | ECPU |

### Key differences

**BigQuery (Google Cloud)** — Fully serverless, requiring no cluster management. Billed based on the amount of data scanned per query, and BigQuery ML supports SQL-based ML training. Gemini models can be used directly in generative AI functions (see the [official docs](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview) for supported models), and Conversational Analytics (GA) enables natural-language data analysis. MCP (Model Context Protocol) integration allows building agent-based analytics workflows. Cross-cloud connections (GA) can query data in AWS, Azure, and Salesforce Data 360 from all BigQuery regions. [Release notes](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

BigQuery Storage API `v1beta1` shuts down on August 31, 2027. Migrate clients using it to `v1`. Since November 20, 2026, access has been limited to projects with recorded usage from March 1 through August 31, 2026. [Official reference](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

**Redshift (AWS)** — Cluster and Serverless. Spectrum queries S3. AI scaling defaults for new Serverless workgroups (Apr 2026). 3-year reservations available.

Same-namespace Serverless restore keeps zero-ETL and S3 events (Jul 2026). Not other namespaces or provisioned clusters. [Express configuration](https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/) is in commercial Serverless Regions (Dec 2026). Idle endpoints are not charged. Iceberg [transactions, conflict resolution, time travel](https://aws.amazon.com/about-aws/whats-new/2026/11/redshift-time-travel-multi-statement/) (Nov 2026).

**Synapse and Fabric (Azure)** — Synapse SQL and Spark. Serverless SQL queries a lake and Power BI. Data Explorer ended 2025-10-07; migrate to Eventhouse. Fabric warehouse splits compute and storage; Delta.

[Fabric HorizonDB](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498) is public preview. [Fabric Apps](https://learn.microsoft.com/en-us/fabric/apps/overview) uses Rayfin SDK. Sources conflict: Nov 2026 Azure blog says GA; [What's New](https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new) marks Rayfin backend preview. [Copilot apps](https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/) are Frontier public preview (Nov 2026).

**Autonomous AI Lakehouse (OCI)** — ADW successor; auto-tuning, Iceberg. New instances use ECPU. [Snowflake AI Data Cloud](https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/) will be first-party on OCI (Oct 2026).

## Data lake vs. data warehouse vs. lakehouse

| Architecture | Characteristics | Suitable for |
| --- | --- | --- |
| **Data lake** | Stores raw data as-is (S3/ADLS/GCS). Schema-on-read | Storing large volumes of varied-format data, ML training data |
| **Data warehouse** | Stores refined data in a structured form. Schema-on-write | Structured data analytics, BI reporting, dashboards |
| **Lakehouse** | Adds warehouse capabilities on top of a lake (Delta Lake, Iceberg) | When you want to unify both |

Lakehouse approach by vendor:

| Vendor | Lakehouse approach |
| --- | --- |
| AWS | S3 + Glue Catalog + Redshift Spectrum + Athena (Apache Iceberg support). Redshift Iceberg features and Glue integrations with Snowflake and Databricks catalogs were announced in Nov 2026. Athena powered by DuckDB is in preview (Dec 2026, workgroup option). DuckDB for EMR and Redshift is planned. |
| Azure | ADLS Gen2 + Synapse + Delta Lake. New lakehouses use Microsoft Fabric OneLake. Azure Databricks [Private network gateway](https://learn.microsoft.com/en-us/azure/databricks/security/network/serverless-network-security/private-network-gateway) (GA, Premium) connects serverless compute to resources in the customer VNet |
| Google Cloud | GCS + BigQuery. External tables are BigLake tables (the BigLake product name is now Google Cloud Lakehouse). The BigQuery connector in [Managed Service for Apache Spark](https://docs.cloud.google.com/managed-spark/docs/release-notes#December_10_2026) serverless runtimes 1.2.93 and 2.2.93 removes full query pushdown. Workloads with explicit `datacatalog` or `kinesis` lineage transport settings must move to `gcplineage` |
| OCI | Object Storage + Autonomous AI Lakehouse + OCI Data Flow (Spark) |

- **AWS** — Redshift supports Iceberg multi-statement transactions and time travel (Nov 2026). Glue Data Catalog announced integrations with Snowflake Horizon Catalog and Databricks Unity Catalog (Nov 2026). Glue 6.1 and EMR 8.2 support [Iceberg materialized views](https://aws.amazon.com/about-aws/whats-new/2026/12/iceberg-materialized-views-for-data-pipelines/) for SQL pipeline stages, with incremental refresh for projections, filters, and inner joins.
- **AWS** — [Athena powered by DuckDB](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb/) is in preview as a workgroup option (Dec 2026). DuckDB support for EMR and Redshift is [planned](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/).

## BI visualization tools

Turning analysis results into something people can see requires a BI (Business Intelligence) tool.

| Vendor | BI tool | Characteristics |
| --- | --- | --- |
| AWS | [AWS Quick Sight](https://aws.amazon.com/quick/) | BI functionality under AWS Quick (formerly QuickSight). AI-agent-based natural language querying, dashboards, analytics. Also accessible via the Quick Desktop app |
| Azure | [Power BI](https://learn.microsoft.com/en-us/power-bi/fundamentals/power-bi-overview) | Excel connectivity, Copilot integration, the BI workload in Microsoft Fabric |
| Google Cloud | [Looker](https://cloud.google.com/looker) / [Data Studio](https://docs.cloud.google.com/data-studio/welcome) | LookML-based semantic layer. Data Studio (formerly Looker Studio) offers a no-cost version |
| OCI | [Oracle Analytics Cloud](https://docs.oracle.com/en/cloud/paas/analytics-cloud/) | Oracle-native. Interactive visualizations, reports, and dashboards |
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
| Oracle DB workload + auto-tuning | OCI Autonomous AI Lakehouse |
| Cost predictability (fixed capacity) | Redshift cluster / BigQuery reserved slots |
| Intermittent analytics (minimize cost) | BigQuery on-demand / Redshift Serverless / Synapse serverless |

## Common mistakes

- **Running analytical queries directly against the operational DB** — Without separating OLTP and OLAP, analytical queries degrade transaction processing performance. Always split off a dedicated analytics platform.
- **Overusing `SELECT *` under scan-based billing** — In scan-volume-based billing models like BigQuery, not specifying only the needed columns increases the amount scanned and raises cost.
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
- [Microsoft Fabric documentation](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview)

### Google Cloud

- [Google BigQuery documentation](https://cloud.google.com/bigquery/docs)

### OCI

- [Oracle Autonomous AI Lakehouse](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/about-autonomous-database-workloads.html)

### Standards and community

- [Apache Iceberg](https://iceberg.apache.org/)
- [Delta Lake](https://delta.io/)
