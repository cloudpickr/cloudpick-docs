---
title: "Field Deployment"
description: "Summarizes the role of Forward Deployed Engineers (FDE), the skills they need, and practical knowledge for multicloud environments."
---

> Last reviewed: September 2026

A Forward Deployed Engineer (FDE) is embedded directly in a customer's environment to land the product in production. Rather than design or advisory work, they write and own real production code.

This document summarizes the core knowledge an FDE needs in multicloud environments. It curates CloudPick's existing documentation from an FDE perspective and adds FDE-specific context.

:::note
The title "FDE" varies across organizations (Deployment Engineer, Field Engineer, Implementation Engineer, etc.). This document is based on the **role** — an engineer who owns production code and delivers the product on-site at the customer — rather than the title.
:::

---

## The Role and Its Spread

Palantir describes the focus of a Forward Deployed Software Engineer (Delta) as "one customer, many capabilities." A Delta's work includes building the solution that fits the partner mission, designing AI systems that work in practice, and expanding the core platform as new problems are discovered.

In 2026, OpenAI and AWS officially announced organizations that embed FDEs inside customer organizations to deploy production AI systems.

### Major Events in 2026

| Time | Event | Scale |
| --- | --- | --- |
| May 4, 2026 | Anthropic announced an AI services company with Blackstone, Hellman & Friedman, and Goldman Sachs. The official name Ode with Anthropic was published on July 15 | No investment amount in the official announcement |
| May 11, 2026 | OpenAI Deployment Company launched. The partnership is led by TPG | More than $4 billion of initial investment |
| June 30, 2026 | AWS announced the Forward Deployed Engineering organization | $1 billion investment |
| November 17, 2026 | AWS FDE expanded to 15 countries | Commercial and public sector customers |

---

## FDE vs. Solutions Architect

FDEs and SAs (Solutions Architects) both connect customers with technology, but the key difference lies in **code ownership** and **depth of embedding**.

| Criterion | Solutions Architect (SA) | Forward Deployed Engineer (FDE) |
| --- | --- | --- |
| **Primary activity timing** | Pre-sale – initial implementation | Post-sale – production operations |
| **Core work** | Architecture design, technical validation, PoC | Writing production code, integration, live operations |
| **Code ownership** | Low (PoC/demo level) | High (directly owns production code) |
| **Customer relationship** | Advisory | Embedded |
| **Deliverables** | Architecture diagrams, proposals, integration guides | Production code, custom integrations, deployment scripts |
| **Success metrics** | Sales conversion rate, platform adoption rate | Deployment success rate, system stability, TTV (Time-to-Value) |

### Who Gets Hired, and When

- **SA**: When product-market fit is clear and technical objections are blocking deal closure
- **FDE**: When the product is powerful but making it work in the customer's environment requires custom code
- **SI**: When a large-scale system build must be completed on schedule with headcount
- **Both**: For large enterprise deals — the SA designs the architecture, the FDE executes it

### FDE vs. SI (System Integrator)

FDEs and SIs (System Integrators) both write code on-site at the customer, but they differ in **purpose and ownership structure**.

| Criterion | FDE | SI (System Integrator) |
| --- | --- | --- |
| **Affiliation** | Product company (model company, SaaS vendor) | Separate consulting/SI firm |
| **Purpose** | Land the company's own product in the customer's environment and feed product feedback back to headquarters | Build and deliver a system within the SOW (statement of work) scope on schedule |
| **Code ownership** | Can contribute to the product core; reusable patterns feed back into the product | Owned by the customer; transitions to a maintenance contract after project completion |
| **Duration** | Recurring until the product lands | Ends when the SOW period ends |
| **Success metrics** | Product adoption rate, TTV, contribution to product improvement | Meeting deadlines, passing acceptance tests, sign-off |
| **Staffing model** | Small team | Larger staffing |
| **Playbook** | None (works where a playbook doesn't yet exist) | Exists (methodology, deliverable templates) |
| **Product feedback** | Core role — reflects field problems into the product roadmap | Limited — separate organization from the vendor |

:::note
In large public-sector and financial projects, a local SI commonly builds the overall system while the FDE handles only that company's AI/SaaS integration — a **collaborative** structure. For country-specific SI and procurement landscapes, see the [Korea](../../korea/), [United States](../../us/), [EU](../../eu/), [Japan](../../japan/), and [Singapore](../../singapore/) guides.
:::

:::caution
A title alone does not distinguish an FDE from an SE (Sales Engineer) or PS (Professional Services) role. Check production code ownership, operational responsibility, and whether a sales quota applies.
:::

---

## Core Knowledge FDEs Need

### Week 1: Entering the Customer Environment

The realities you encounter when first entering a customer environment. This is an FDE-specific challenge that SAs or typical SWEs don't experience.

| Challenge | Description | Related documentation |
| --- | --- | --- |
| Working in someone else's account | Operating with least privilege in the customer's AWS/Azure/Google Cloud/OCI account | [Account and Organization Structure](../../about-cloud/accounts-and-organizations/) |
| Negotiated IAM | Restricted access permissions coordinated with the customer's security team | [IAM Overview](../../about-cloud/iam-overview/) |
| Air-gapped environments | Air gaps, proxy-only access, restricted internet access | [Network Isolation](../../security/network-isolation/) |
| Remote access constraints | Customer-specific VPNs, bastion hosts, zero-trust access | [Remote Access Management](../../devops/remote-access/) |
| Compliance | Industry-specific regulations of the customer (finance: PCI-DSS, healthcare: HIPAA, public sector: FedRAMP) | [Compliance](../../governance/compliance/) |

### Infrastructure and Cloud

An FDE must be able to work with whichever cloud the customer environment uses.

- [Getting Started with Cloud](../../about-cloud/getting-started/) — basic concepts
- [Comparing Vendors](../../about-cloud/compare-clouds/) — vendor differences for equivalent functionality
- [Regions and Availability Zones](../../about-cloud/regions-and-zones/) — data sovereignty, latency
- [Shared Responsibility Model](../../about-cloud/shared-responsibility/) — the boundary of responsibility in a customer environment

### Security and Governance

The customer's security team is a primary stakeholder an FDE must coordinate with.

- [IAM in Depth](../../security/iam/) — cross-account access, temporary credentials
- [Secrets Management](../../security/secrets/) — accessing secrets in a customer environment
- [Data Protection](../../security/data-protection/) — handling customer data
- [Zero Trust](../../security/zero-trust/) — modern enterprise access model
- [Landing Zone](../../governance/landing-zone/) — understanding the customer's cloud foundation

### Building and Operating

If an FDE owns production code, they also need to understand operations.

- [Getting Started with DevOps](../../devops/getting-started/) — CI/CD, automation
- [Monitoring](../../devops/monitoring/) → [Observability](../../devops/observability/) — debugging in the customer environment
- [SLI/SLO](../../devops/slo/) — defining success metrics
- [Disaster Recovery](../../governance/dr/) — responding to failures in the customer environment
- [Security Incident Response](../../security/incident-response/) — collaborating with the customer during an incident

### Data and Integration

Understanding and connecting the customer's data is at the core of FDE work.

- [Database Operations](../../database/operations/) — accessing and integrating with the customer's DB
- [Database Migration](../../database/migration/) — migrating data

### AI/Agent Deployment

Official 2026 announcements describe FDEs as engineers embedded in customer environments to deploy AI systems to production.

- [Getting Started with AI](../../ai/getting-started/) — understanding AI products
- [Advanced RAG Patterns](../../ai/rag-patterns/) — building RAG on customer data
- [AI Agents](../../ai/agents/) — deploying agentic workflows
- [LLMOps](../../ai/llmops/) — evaluation, cost, operations, **agent observability**
- [AI Security](../../security/ai-security/) — guardrails, prompt injection defense

---

## The FDE Tech Stack

Every customer environment differs, but these are the tools FDEs commonly work with.

| Category | Tools |
| --- | --- |
| Languages | Python, TypeScript, SQL, Go/Java, Bash |
| Backend | FastAPI, NestJS, Spring Boot |
| Frontend | React, Next.js (ops dashboards, customer portals) |
| Data | PostgreSQL, Spark, dbt, Airflow, Kafka |
| Cloud | AWS, Azure, Google Cloud, OCI |
| Containers | Docker, Kubernetes, Helm |
| IaC | Terraform, Pulumi, CloudFormation |
| CI/CD | GitHub Actions, GitLab CI, Argo CD |
| Observability | Datadog, Grafana, Prometheus, Sentry |
| AI/agents | LangGraph, CrewAI, Semantic Kernel, vector DBs |

---

## Agentic Delivery

On June 30, 2026, AWS announced that AWS FDE uses agentic deployment technology and the AI-Driven Development Lifecycle. AI-DLC pairs AI-powered execution with human oversight: AI creates a plan and defers critical decisions to humans.

For agent architecture patterns and the specific deployment/operations considerations (tool permissions, guardrails, human-in-the-loop), see [AI Agents](../../ai/agents/) for more detail.

**What doesn't change**: Resolving ambiguity in the customer environment, persuading stakeholders, and production ownership — these are not automated.

---

## Career Perspective

| Path | Description |
| --- | --- |
| IC track | FDE → Senior → Staff/Principal FDE |
| Product transition | Field feedback → PM/TPM |
| GTM leadership | Leading a technical sales/deployment organization |
| Founding a company | Understanding field problems → founding a product or service company |

---

## References

- [Palantir Careers: Delta role](https://www.palantir.com/careers/)
- [Palantir: Software Engineer and Forward Deployed Software Engineer](https://www.palantir.com/careers/students-and-early-talent/)
- [OpenAI Deployment Company announcement](https://openai.com/index/openai-launches-the-deployment-company/)
- [Anthropic enterprise AI services company announcement](https://www.anthropic.com/news/enterprise-ai-services-company)
- [Ode with Anthropic official announcement](https://www.ode.com/press/anthropic-blackstone-and-hellman-friedman-introduce-ode-with-anthropic-an-enterprise-ai-services-firm)
- [AWS Forward Deployed Engineering announcement](https://www.aboutamazon.com/news/aws/aws-1-billion-forward-deployed-ai-engineers)
- [AWS AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
