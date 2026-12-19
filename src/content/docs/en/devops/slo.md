---
title: "SLI/SLO and Error Budgets"
description: "Explains the concepts of SLI, SLO, SLA, and error budgets, and how to set them."
---

> Last reviewed: September 2026

## Overview

:::note[Prerequisites and related documents]
For the basic DevOps flow, see [Getting Started with DevOps](../../devops/getting-started/); for metric collection and monitoring, see [Monitoring](../../devops/monitoring/) and [Observability](../../devops/observability/) first. This document focuses on SLI/SLO/SLA, which define service reliability as quantitative targets.
:::

In DevOps/SRE, SLI/SLO/SLA is the framework for systematically defining "is the service reliable enough?"

| Term | Definition | Example |
| --- | --- | --- |
| **SLI** (Service Level Indicator) | A metric that measures service quality | Request success rate, p99 response time, uptime percentage |
| **SLO** (Service Level Objective) | A target value or range for an SLI | "Monthly request success rate of 99.9% or higher" |
| **SLA** (Service Level Agreement) | A customer contract that specifies a service commitment and what happens if it is missed | "Service credits if monthly availability falls below 99.95%" |

Relationship: **SLI** (measurement) → **SLO** (target) → **SLA** (contract)

```mermaid
flowchart LR
    SLI["📊 SLI\nService quality metric\ne.g., success rate, p99 response time"]
    SLO["🎯 SLO\nService level target\ne.g., success rate ≥ 99.9%"]
    SLA["📋 SLA\nCustomer contract\ne.g., service credits if missed"]
    EB["⏱️ Error Budget\n99.9% success SLO allows a 0.1% failure rate"]

    SLI -->|Set target| SLO -->|May include target in contract| SLA
    SLO -->|Calculate permitted failures| EB
```

## Error Budget

For a success-rate or availability SLO expressed as a percentage, the **error budget** is `100% − SLO`. A 99.9% request success SLO allows 0.1% of requests to fail. For time-based availability, multiply the percentage by the measurement window to calculate allowed downtime. The table uses 30 and 365 days, rounded to the nearest minute.

| SLO | Allowed monthly downtime | Allowed annual downtime |
| --- | --- | --- |
| 99% | 7h 12m | 3d 15h 36m |
| 99.9% | 43m | 8h 46m |
| 99.95% | 22m | 4h 23m |
| 99.99% | 4m | 53m |

Why the error budget matters:

- **Balancing deployment speed and stability** — When the error budget has room left, you can ship new features; once it's exhausted, focus shifts to stabilization.
- **Resolving inter-team conflict** — Resolves the "let's deploy faster" vs. "let's operate more reliably" conflict with data.
- **A basis for investment decisions** — Weigh the engineering investment required for a higher target against the benefit to users.

## 5 Steps to Setting an SLO

1. **Select an SLI** — Choose a metric that directly affects user experience (e.g., API response time p99, error rate, availability).
2. **Measure the current level** — Measure the actual SLI over the past 30 days.
3. **Set the SLO** — Use current measurements as a starting point and consider user needs and operating cost when setting the initial target.
4. **Monitor the error budget** — Display the error budget burn rate on a dashboard, and send an alert if the burn rate is fast.
5. **Establish an error budget policy** — Agree in advance on policies such as a deployment freeze or stabilization sprint when the budget is exhausted.

:::note
**Reference:** Google’s [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) covers SLIs, SLOs, and error budgets.
:::

## CSP SLA ≠ Your Service's SLA

"The CSP gives a 99.99% SLA, so my service must be 99.99% too" is a common misconception.

| Distinction | CSP SLA | Your service's SLA |
| --- | --- | --- |
| **Target** | An individual component (EC2, RDS, S3, etc.) | The entire service experienced by the end user |
| **Scope** | "This component won't go down" | "The user will get a normal response" |
| **Calculation** | Guaranteed by the vendor | Achieved by your own architecture |
| **Compensation** | Credit refund if the SLA is missed | Customer churn, contract breach |

### Multiplying Availability in a Series

If a service passes through LB → App → DB → Cache:

> 99.99% × 99.95% × 99.9% × 99.99% = **about 99.83%** (roughly 15 hours of downtime annually)

Even if the CSP guarantees 99.9%+ on each, chaining them together brings the overall number down.

### How to Increase Availability

| Pattern | Effect | Example |
| --- | --- | --- |
| Parallel redundancy (Active-Active) | 1 - (1-A)² | Multi-AZ, regional redundancy |
| Circuit breaker / fallback | Isolates dependency failures | Direct DB lookup when the cache fails |
| Asynchronous processing | Removes synchronous dependencies | Decouple with a message queue |
| Graceful degradation | Only a subset of functionality stops | Show a default list when recommendations fail |

### SLO > SLA (Using the Error Budget)

- SLA promised to the customer: 99.9% (8.7 hours/year)
- Internal SLO target: 99.95% (4.4 hours/year)
- The difference = the error budget → used for deployment, experimentation, and maintenance
- If the SLO equals the SLA, the error budget is zero → nothing can be done

## Common Mistakes

- **Setting the SLO equal to the SLA** — The error budget becomes zero, leaving no room for deployment or experimentation. Set the SLO higher than the SLA to secure margin.
- **Using server metrics (CPU, memory) as the SLI** — These don't directly connect to user experience. Choose user-facing metrics such as request success rate or p99 response time.
- **Targeting 99.99% from the start** — The cost of achieving it grows exponentially. Measure the current level first, then improve gradually.

## Checklist

- [ ] Is the SLI defined using a metric (success rate, latency) that directly affects user experience?
- [ ] Can the error budget burn rate be checked on a real-time dashboard?
- [ ] Is there a team-wide, pre-agreed policy (e.g., deployment freeze) for when the error budget is exhausted?

## References

- [Google SRE Book — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [DORA Metrics](https://dora.dev/)
- [OpenSLO Specification](https://openslo.com/)
