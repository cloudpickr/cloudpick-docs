---
title: "Data Pipeline and ETL"
description: "Compares the concept of data pipelines (ETL/ELT), vendor services, and choosing between batch and streaming."
---

> Last reviewed: September 2026

## Overview

:::note[Prerequisites and related documents]
The data stores that feed a pipeline are covered in [Managed RDB](../../database/managed-rdb/) and [NoSQL](../../database/nosql/); the event-streaming ingestion layer in [Messaging](../../database/messaging/); and the analytics platforms that are the final load target in [Analytics](../../database/analytics/). This document focuses on the ETL/ELT pipelines that move and transform data.
:::

To use raw data in an [analytics platform](../../database/analytics/) or an ML pipeline, you need an **Extract → Transform → Load** process.

| Aspect | ETL | ELT |
| --- | --- | --- |
| **Where transformation happens** | Midway through the pipeline (a separate engine) | In the target system, after loading |
| **Suitable for** | Complex data cleaning, limited load capacity on the target system | Target has ample compute, like BigQuery/Redshift |
| **Trend** | Traditional approach | Becoming mainstream by leveraging cloud DW compute power |

## Comparison of vendor services

| Vendor | Batch ETL/ELT | Streaming | Orchestration |
| --- | --- | --- | --- |
| AWS | [Glue](https://docs.aws.amazon.com/glue/) (serverless Spark). Glue 6.1 and Glue Data Catalog third-party discovery are generally available (Nov 2026); AWS Context is generally available (Dec 2026; ontologies and some connectors in preview). | [Kinesis Data Streams](https://docs.aws.amazon.com/kinesis/), [Managed Service for Apache Flink](https://docs.aws.amazon.com/managed-flink/) | [Step Functions](https://docs.aws.amazon.com/step-functions/), [MWAA](https://docs.aws.amazon.com/mwaa/) (Airflow) |
| Azure | [Data Factory](https://learn.microsoft.com/azure/data-factory/). [Mapping Data Flow transforms in Fabric Dataflow Gen2](https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new#generally-available-features) are generally available for Spark-based transformations and migration of eligible Data Factory and Synapse pipelines (Nov 2026). | [Stream Analytics](https://learn.microsoft.com/azure/stream-analytics/) | Data Factory pipelines, [Synapse Pipelines](https://learn.microsoft.com/azure/synapse-analytics/) |
| Google Cloud | [Dataflow](https://cloud.google.com/dataflow/docs) (Apache Beam) | Dataflow (unified) | [Managed Service for Apache Airflow](https://cloud.google.com/composer/docs) (formerly Cloud Composer), [Workflows](https://cloud.google.com/workflows/docs) |
| OCI | [OCI Data Integration](https://docs.oracle.com/en-us/iaas/data-integration/home.htm) | [OCI Streaming](https://docs.oracle.com/en-us/iaas/Content/Streaming/home.htm) + [Data Flow](https://docs.oracle.com/en-us/iaas/data-flow/using/home.htm) (Spark) | OCI Data Integration pipelines |

- **AWS** — [Glue 6.1](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-61-lower-costs-lineage-iceberg/) is generally available with built-in data lineage, system tables for usage tracking, and improved incremental refresh for Apache Iceberg materialized views (Nov 2026).
- **AWS** — [Glue Data Catalog](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/) discovery of datasets in Snowflake Horizon Catalog and Databricks Unity Catalog is generally available (Nov 2026).
- **AWS** — [AWS Context](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/) is generally available and maps data relationships, business terms, and policies into a graph. There is no additional charge to create or store graphs for eligible AWS data and analytics services. Ontologies and some connectors are in preview (Dec 2026).

## Batch vs. streaming

| Item | Batch | Streaming |
| --- | --- | --- |
| **Latency** | Minutes to hours | Seconds to minutes |
| **Cost** | Billed only for execution time (serverless) | Runs continuously (or event-driven) |
| **Complexity** | Low | High (ordering, deduplication, handling delays) |
| **Suitable for** | Daily/weekly reports, large-scale migration | Real-time dashboards, anomaly detection, recommendations |

## Zero-ETL

An approach that automatically replicates/synchronizes data from an operational DB to an analytics platform **without a pipeline**. The goal is to eliminate the burden of building and maintaining ETL pipelines.

### The ETL → ELT → Zero-ETL progression

| Generation | Approach | Burden |
| --- | --- | --- |
| ETL | Transform in a separate engine, then load | Build, operate, and monitor the pipeline |
| ELT | Load first, then transform in the DW | Pipeline is simplified, but transformation logic is still needed |
| Zero-ETL | Automatic source-to-target replication, no pipeline needed | Just configure it (in theory) |

### Zero-ETL status by vendor

| Vendor | Service | Source → target |
| --- | --- | --- |
| AWS | Aurora Zero-ETL | Aurora MySQL/PostgreSQL → Redshift / SageMaker (S3 Tables in Preview) |
| AWS | AWS Glue Zero-ETL | DynamoDB, Oracle Database@AWS, Salesforce/SAP/Zendesk → Redshift / SageMaker |
| Azure | Fabric Mirroring | Azure SQL, Cosmos DB, Google BigQuery, Snowflake, etc. → Microsoft Fabric OneLake |
| Google Cloud | Datastream / Change Streams | MySQL, PostgreSQL, Oracle, Spanner/Bigtable → BigQuery (BigQuery continuous queries also support reverse output) |
| OCI | GoldenGate + Autonomous DB | Operational DB → Autonomous Database |

### Remaining limitations

| Limitation | Description |
| --- | --- |
| **Vendor lock-in** | Tied to the target analytics platform (Redshift, Fabric, BigQuery, etc.). External DB, cross-cloud, and SaaS integrations have expanded, but supported coverage remains limited |
| **No transformation logic** | It only replicates data "as-is" — business transformations (cleansing, aggregation, joining) still require a separate process |
| **Handling schema changes** | If the source schema changes, synchronization breaks or requires manual intervention |
| **Limited source support** | Not every DB is supported. Only certain engines/versions are available |

:::note
Zero-ETL is suitable for **simple replication**, and complex transformation, multi-source joins, or cross-vendor integration still requires an ETL/ELT pipeline. Realistically, a combination of Zero-ETL + lightweight ELT is likely.
:::

## What to choose when

| Requirement | Recommendation |
| --- | --- |
| Simple replication (supported sources, no transformation needed) | Zero-ETL |
| Serverless batch ETL (Spark) | Glue 6.1 (generally available), Managed Service for Apache Spark (formerly Dataproc), OCI Data Flow |
| Code-free ETL (GUI-based) | Data Factory, OCI Data Integration |
| Unified batch+streaming (Apache Beam) | Google Cloud Dataflow |
| Workflow orchestration (DAG) | Airflow (MWAA, Managed Service for Apache Airflow), Step Functions |
| Real-time streaming analytics | Managed Service for Apache Flink (formerly Kinesis Data Analytics), Stream Analytics, Dataflow |

## Common mistakes

- **Adopting streaming for a workload where batch would suffice** — Choosing streaming when real-time processing isn't needed only adds complexity and cost. Daily/weekly reports are fine with batch.
- **Expecting Zero-ETL to be a cure-all** — Zero-ETL only supports simple replication. If business transformation (cleansing, aggregation, joining) is needed, an ETL/ELT pipeline is still required.
- **Operating without pipeline monitoring** — If you can't detect data delays, schema changes, or failed jobs, analytical results end up based on stale data.

## Checklist

- [ ] Have you defined the workload's acceptable latency (minutes/hours/days) and chosen batch vs. streaming accordingly?
- [ ] Are alerting and retry policies set up for pipeline failures?
- [ ] Is there a schema evolution strategy so the pipeline doesn't break when the source schema changes?

## References

### AWS

- [AWS Glue documentation](https://docs.aws.amazon.com/glue/)
- [Amazon Kinesis documentation](https://docs.aws.amazon.com/kinesis/)

### Azure

- [Azure Data Factory documentation](https://learn.microsoft.com/azure/data-factory/)
- [Azure Stream Analytics documentation](https://learn.microsoft.com/azure/stream-analytics/)

### Google Cloud

- [Dataflow documentation](https://cloud.google.com/dataflow/docs)
- [Managed Service for Apache Airflow (formerly Cloud Composer) documentation](https://cloud.google.com/composer/docs)

### OCI

- [OCI Data Integration documentation](https://docs.oracle.com/en-us/iaas/data-integration/home.htm)
- [OCI Data Flow documentation](https://docs.oracle.com/en-us/iaas/data-flow/using/home.htm)
