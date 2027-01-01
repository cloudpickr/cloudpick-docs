---
title: "Unified Observability Architecture"
description: "Explains observability architecture patterns for unifying logs, metrics, and traces in a multicloud environment."
---

> Last reviewed: October 2026

:::note
For single-cloud monitoring fundamentals, see [Monitoring](../../devops/monitoring/). SLI/SLO/SLA concepts are covered in [SLI/SLO and Error Budgets](../../devops/slo/). This document focuses on **how to unify observability across a multicloud environment**.
:::

## Why Unification Is a Challenge

In a multicloud environment, each vendor provides its own observability tools.

| Vendor | Logs | Metrics | Traces |
| --- | --- | --- | --- |
| AWS | CloudWatch Logs | CloudWatch Metrics | X-Ray (SDKs and daemon in maintenance mode. AWS recommends OpenTelemetry for instrumentation.) |
| Azure | Azure Monitor Logs | Azure Monitor Metrics | Application Insights |
| Google Cloud | Cloud Logging | Cloud Monitoring | Cloud Trace |
| OCI | OCI Logging | OCI Monitoring | OCI APM |

Operating these tools separately causes:

- **Silos** — When a single request crosses multiple clouds, tracking the full flow is difficult
- **Duplicate cost** — Licensing, storage, and training costs for each platform
- **Lack of consistency** — Dashboards and alerts are scattered, confusing the operations team
- **Vendor lock-in** — Deep reliance on a specific tool increases switching cost

## The OpenTelemetry Standard

[OpenTelemetry](https://opentelemetry.io/) is a CNCF project that provides a **vendor-neutral observability standard**. It collects logs/metrics/traces in a unified way.

```mermaid
graph LR
    A1[AWS workload] --> O[OpenTelemetry<br/>Collector]
    A2[Azure workload] --> O
    A3[Google Cloud workload] --> O
    A4[OCI workload] --> O
    O --> B[Central observability<br/>platform]
```

- **Language SDK** — Instrumentation libraries for major languages (Java, Python, Go, JavaScript, .NET, etc.)
- **Collector** — An agent that collects, processes, and forwards data
- **Semantic Conventions** — Define attribute names and meanings (for example, `http.request.method` and `service.name`)

Official vendor support:

- [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/)
- [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview#getting-started)
- [Google Cloud OpenTelemetry](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/application-developers) — [Managed OpenTelemetry for GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/managed-otel-gke) (GA) collects OTLP logs, metrics, and traces in the cluster.
- [OCI OpenTelemetry Support](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/doc/configure-open-source-tracing-systems.html)

## Integration Patterns

### 1. Fan-in (Central Aggregation)

Send data from each cloud's workloads to a single central platform.

```mermaid
graph LR
    A[AWS] --> C[Central platform]
    B[Azure] --> C
    G[Google Cloud] --> C
    O[OCI] --> C
```

- **Advantages** — A single dashboard, cross-cloud correlation analysis
- **Disadvantages** — The central platform is a single point of failure; data movement cost
- **Use** — Common in general multicloud operating organizations

### 2. Fan-out (Query Federation)

Keep data in each cloud, and query multiple sources simultaneously at query time.

```mermaid
graph LR
    U[Operator·query] --> F[Query federation layer]
    F --> A[AWS logs]
    F --> B[Azure logs]
    F --> G[Google Cloud logs]
```

- **Advantages** — Can avoid continuous replication of source data
- **Disadvantages** — Query latency, requires a federation engine
- **Use** — Consider it when source data must stay in each cloud. Verify where query results travel, including when querying through Grafana data sources.

### 3. Hybrid

Only critical metrics are centrally aggregated; detailed logs stay in place.

## 3rd-Party Platform Comparison

A third-party platform can bring observability data from multiple clouds into one interface.

| Platform | Characteristics | Notes |
| --- | --- | --- |
| [Datadog](https://www.datadoghq.com/) | Dashboards, cloud integrations, and APM | SaaS |
| [New Relic](https://newrelic.com/) | Full-stack APM, priced by data ingestion plus users or compute | SaaS |
| [Dynatrace](https://www.dynatrace.com/) | Anomaly detection and root cause analysis with Dynatrace Intelligence | Enterprise |
| [Splunk](https://www.splunk.com/) | Observability Cloud APM and Splunk Platform log integration | Enterprise |
| [Elastic Observability](https://www.elastic.co/observability) | Log, metric, and trace analysis | Self-hosting available |
| [Grafana Cloud](https://grafana.com/products/cloud/) | Managed Prometheus metrics, Loki logs, and Tempo traces | Supports OpenTelemetry ingestion |

## Self-Built Stack

If cloud portability and cost control matter, you can build an open-source stack yourself.

| Area | Open source |
| --- | --- |
| Metrics | [Prometheus](https://prometheus.io/), [Thanos](https://thanos.io/), [VictoriaMetrics](https://victoriametrics.com/) |
| Logs | [Elasticsearch](https://www.elastic.co/docs/reference/elasticsearch/), [OpenSearch](https://opensearch.org/), [Loki](https://grafana.com/oss/loki/) |
| Traces | [Jaeger](https://www.jaegertracing.io/), [Tempo](https://grafana.com/oss/tempo/) |
| Dashboards | [Grafana](https://grafana.com/) |
| Collectors | [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/), [Fluent Bit](https://fluentbit.io/) |

CNCF's [Cloud Native Landscape — Observability](https://landscape.cncf.io/guide#observability-and-analysis) organizes the entire ecosystem.

## Cost Considerations

When estimating observability costs, check ingestion, retention, and query charges separately for each platform. Include egress costs for cross-cloud transfers.

### Key Cost Drivers

- **Log ingestion** — Measure volume by environment, since log levels influence which events are stored
- **Metric cardinality** — Each unique label combination adds a time series (for example, metrics labeled by user ID)
- **Trace sampling** — Test a policy that reduces storage while retaining the error and latency cases you need
- **Cross-cloud egress** — Check transfer volume and egress rates for each cloud in a fan-in design

### Cost Reduction Strategies

- **Sampling** — Keep only representative traces
- **Compression/tiering** — Move older logs to cheaper storage
- **Filtering** — Remove unnecessary logs at the collection stage
- **Aggregation** — Send only aggregated metrics centrally, instead of raw logs
- **In-region processing** — Aggregate within a region and forward only the metrics when possible

## Multicloud Unified Monitoring (Single Pane of Glass)

Looking at AWS CloudWatch, Azure Monitor, and Google Cloud Cloud Monitoring separately is inefficient. In a multicloud environment, you need a **unified dashboard that shows the state of every cloud from one place**.

| Approach | Description | Tools |
| --- | --- | --- |
| **OpenTelemetry standardization** | Vendor-neutral instrumentation → collected into a single backend | OTel Collector + Grafana/Datadog |
| **Third-party integration platform** | View metrics and logs from connected sources in one SaaS platform | Datadog, New Relic, Dynatrace, Splunk |
| Native cloud integration | AWS telemetry alongside Azure platform logs, metrics, and Application Insights traces | [Amazon CloudWatch Omni](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-omni-microsoft-azure/) |
| **Open-source stack** | Self-managed backend and dashboards | Prometheus + Grafana + Loki + Tempo |

**Considerations when building unified monitoring:**

- Convert each vendor's native metrics to OTel or Prometheus format
- Route alerts to a shared tool such as PagerDuty or Jira Service Management
- Standardize tags/labels so the dashboard can filter by vendor
- Cost: Check each platform’s billing units and manage log volume

## Implementation Checklist

Items to check when adopting multicloud observability:

- [ ] Use the OpenTelemetry standard to avoid vendor-locked instrumentation
- [ ] Define common attribute conventions such as `service.name` and `deployment.environment.name`
- [ ] Set a trace sampling policy (head sampling / tail sampling)
- [ ] Establish collection/retention policy by log level (e.g., ERROR 90 days, INFO 7 days)
- [ ] Keep cloud-native metrics (CPU, network) in the vendor tool
- [ ] Consolidate application metrics/traces into the central platform
- [ ] Define SLOs and build an error budget dashboard (see [SLI/SLO and Error Budgets](../../devops/slo/))
- [ ] Standardize alert routing (for example, PagerDuty or Jira Service Management)
- [ ] Monitor cost (the cost of the observability platform itself)

## What to Keep Doing

- **Regular dashboard/alert reviews** — Check quarterly whether dashboards reflect the current architecture.
- **Remove alert noise** — Remove ignored alerts or adjust thresholds. Alert fatigue causes real incidents to be missed.
- **SLO-based alert tuning** — Switching to alerts based on error budget burn rate reduces noise.

## Common Mistakes

- **Sending all logs to the central platform at DEBUG level** — Collection cost explodes. Establish a log-level policy per environment (WARN and above in production).
- **Using high-cardinality metric labels** — Values such as user IDs and request IDs increase the number of time series. Check whether logs or traces can serve detailed analysis.
- **Storing every trace without a sampling policy** — To reduce storage, configure tail sampling to retain cases such as errors and high latency. Measure Collector capacity and the actual retention rate.

## Related Documents

- [Monitoring](../../devops/monitoring/)
- [SLI/SLO](../../devops/slo/)
- [Platform Engineering](../../devops/platform-engineering/)
- [Security Posture Management](../../security/security-posture/)

## References

### Standards and Open Source

- [OpenTelemetry Official Documentation](https://opentelemetry.io/docs/)
- [CNCF Observability TAG](https://github.com/cncf/tag-observability)
- [Cloud Native Observability Landscape](https://landscape.cncf.io/guide#observability-and-analysis)

### AWS

- [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/)
- [CloudWatch Documentation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/)
- [AWS X-Ray Documentation](https://docs.aws.amazon.com/xray/)

### Azure

- [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview#getting-started)
- [Application Insights Documentation](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor Documentation](https://learn.microsoft.com/azure/azure-monitor/)

### Google Cloud

- [Google Cloud OpenTelemetry](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/application-developers)
- [Cloud Logging Documentation](https://docs.cloud.google.com/logging/docs)
- [Cloud Monitoring Documentation](https://docs.cloud.google.com/monitoring/docs)
- [Cloud Trace Documentation](https://docs.cloud.google.com/trace/docs)

### OCI

- [OCI APM OpenTelemetry](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/doc/configure-open-source-tracing-systems.html)
- [OCI Logging Documentation](https://docs.oracle.com/en-us/iaas/Content/Logging/home.htm)
- [OCI Monitoring Documentation](https://docs.oracle.com/en-us/iaas/Content/Monitoring/home.htm)
