---
title: "Landing Zone"
description: "Explains the components of a landing zone — the foundational setup for a multi-account cloud environment — with vendor comparisons and an adoption sequence."
---

> Last reviewed: October 2026

## What Is a Landing Zone

A landing zone is the foundational setup for operating a multi-account cloud environment securely and consistently. It generally includes the following elements:

:::note
For the basic concepts of accounts/organizations, billing structure, and quota management, see [Accounts and Organizations](../../about-cloud/accounts-and-organizations/). This document is an **implementation guide** built on top of that.
:::

- **Network**: standardized VPC/VNet structure, hub-and-spoke topology, connectivity policies
- **Security**: security boundaries between accounts, encryption policies, threat detection
- **Logging**: centralized log collection, audit trails, compliance evidence
- **Guardrails**: preventive/detective policies applying consistent governance across the organization

A landing zone lets you provision new workload accounts quickly and safely, while automatically applying your organization's security and compliance requirements.

:::note
A landing zone is not a single product — it's an operational foundation that combines account structure, network, security, logging, and policy design.
:::

```mermaid
graph TB
    subgraph "Landing Zone Components"
        A[Organization Root] --> B[Security OU]
        A --> C[Shared Services OU]
        A --> D[Workload OU]
        B --> B1[Log Archive Account]
        B --> B2[Security Audit Account]
        C --> C1[Network Hub Account]
        C --> C2[Shared Services Account]
        D --> D1[Production Account]
        D --> D2[Development Account]
        D --> D3[Test Account]
    end
```

## Comparing Major CSP Landing Zones

| Item | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| Service name | [AWS Control Tower](https://aws.amazon.com/controltower/) | [Azure Landing Zone](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/) | [Google Cloud Enterprise Foundations Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations) | [OCI Core Landing Zone](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/oci-core-landing-zone.htm) |
| Account structure | AWS Organizations + OU | Management Group + Subscription. [Azure Service Groups](https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/azure-governance--management--microsoft-ignite-2026/4571751) group resources logically without changing the existing hierarchy. Group creation and hierarchy and membership management are GA. | Organization + Folder + Project | Tenancy + Compartment |
| Guardrails | Controls (preventive/detective/proactive) | Azure Policy | Organization Policy | CIS Benchmark-based policies |
| Example network design | VPC + Transit Gateway | Hub-Spoke VNet + Azure Firewall | Shared VPC + Cloud Interconnect | Hub-Spoke VCN + DRG |
| IaC support | Account Factory Customization (CloudFormation), [Account Factory for Terraform](https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html) (AFT) | [Azure Landing Zones IaC Accelerator](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/implementation-options) (Bicep / Terraform) | Terraform modules | Terraform modules |
| Logging and security monitoring | AWS CloudTrail + Config | Activity Log + Defender for Cloud | Cloud Audit Logs + Security Command Center | Audit + Cloud Guard |

- **guardrails** — Public previews include Azure Baseline Security Mode (initially for Azure Storage and Key Vault), Azure Policy Enrollments (for assignments in Enroll mode), IP filtering (based on the request's IP address or CIDR range), and Custom Policy Versioning (for custom policy definitions and initiatives).
- **guardrails** — The Azure Resource Manager MCP server is also in public preview, and Azure Policy applies to its requests.

## Design Checklist

When designing a landing zone, first work out the following items.

- **Organization structure** — decide the criteria for dividing accounts, subscriptions, projects, and compartments.
- **Environment separation** — separate production, development, test, security, and shared-services accounts.
- **Network boundaries** — decide the hub-and-spoke design, internet entry points, and on-premises connectivity method.
- **Identity integration** — standardize your in-house IdP, SSO, MFA, and how admin privileges are granted.
- **Logging and audit** — collect audit logs from all accounts into a central repository.
- **Guardrails** — automatically apply policies such as restricted regions, blocking public storage, and enforced encryption.

## Adoption Sequence

| Stage | Description |
| --- | --- |
| 1 | First build a minimal account structure and a central log repository. |
| 2 | Template network, security, and IAM standards as IaC. |
| 3 | Automate the procedure for creating new workload accounts. |
| 4 | Operate policy violation detection and an exception approval process. |

:::caution
Trying to build a landing zone perfectly all at once can delay adoption. It's more realistic to start with centralized logging, admin privilege control, and essential security guardrails, then expand iteratively.
:::

## Multi-Account VPC Separation Patterns

VPC design is a core element of a landing zone. Separate VPCs per workload to create security boundaries, and place shared services in a central VPC.

### Separation by Workload

| Separation Criteria | Example | Reason |
| --- | --- | --- |
| By environment | dev / staging / prod VPC | Production isolation, mistake prevention |
| By team/service | Team A VPC / Team B VPC | Security boundaries, independent operation |
| By regulation | PCI VPC / general VPC | Minimizing compliance scope |

### Shared Services VPC

A pattern where logging, security tools, DNS, proxies, and similar services are placed in a central VPC and accessed from other VPCs.

### Vendor Implementations

| Vendor | Account/project separation | VPC sharing | Hub connectivity |
| --- | --- | --- | --- |
| AWS | Organizations + OU | Subnet sharing via RAM | Transit Gateway |
| Azure | Separation by subscription | — | VNet peering or Virtual WAN |
| Google Cloud | Organization + Folder + Project | Subnet sharing from the host project | Network Connectivity Center (VPC spokes) |
| OCI | Compartment separation | Subnet access through IAM policies | DRG hub |

### CIDR Planning

Allocate CIDR blocks in advance to prevent IP range conflicts between accounts/projects.

- Inventory existing private ranges and planned connections, then allocate nonoverlapping CIDR blocks by account or environment
- AWS VPC peering rejects overlapping CIDRs. Transit Gateway does not propagate routes for a newly attached VPC with overlapping CIDRs.
- Allocate generously to account for future growth (adding subnets, creating new accounts)

For detailed network design, see [VPC and Subnets](../../networking/vpc-subnet/).

## Landing Zone Adoption Checklist

- [ ] Have you completed the organization structure design (OU/folder/compartment)?
- [ ] Have you decided on an environment separation strategy (production/staging/development/security/shared services)?
- [ ] Have you decided on a network topology (hub-and-spoke, centralized egress)?
- [ ] Have you defined guardrails (preventive/detective policies)?
- [ ] Have you configured a central logging account (CloudTrail/Activity Log aggregation)?
- [ ] Have you separated a security audit account?
- [ ] Have you integrated an identity provider (IdP) (SSO/SAML)?
- [ ] Have you defined a cost allocation tagging policy?
- [ ] Have you set up an automated pipeline for provisioning new accounts (IaC)?
- [ ] Have you documented a break-glass (emergency access) procedure?

## Common Mistakes

- **Creating VPCs without CIDR planning** — overlapping ranges can block peering or complicate hub connectivity.
- **Creating workload accounts before central logging is in place** — audit logs end up scattered across accounts, making integrated investigation impossible during a security incident
- **Deploying accounts without guardrails** — developers accidentally create public S3 buckets or provision resources in restricted regions

## Related Documents

- [IAM Practical Design and Security Operations](../../security/iam/)
- [VPC and Subnets](../../networking/vpc-subnet/)
- [FinOps](../../governance/finops/)

## 2025-2026 Landing Zone Evolution

### Modularization: The Controls-Only Model

[AWS Control Tower Landing Zone 4.0](https://docs.aws.amazon.com/controltower/latest/userguide/key-changes-lz-v4.html) was released in November 2025. Version 4.0 lets you manage your security OU structure and select service integrations.

| Before | After LZ 4.0 |
| --- | --- |
| Control Tower created the security OU | Manage your security OU. Integration accounts must share a parent OU. |
| Config and SecurityRoles integrations were implicitly enabled | Configure whether to enable the Config and SecurityRoles integrations |
| The landing zone API required a manifest | Omit the manifest to create a landing zone without service integrations |

Azure provides Azure Verified Modules for Bicep and Terraform. Google Cloud provides Terraform modules for the Enterprise Foundations Blueprint.

### Sovereign Landing Zone

As data sovereignty requirements intensify, landing zones have emerged that keep not just data storage but also **processing within the jurisdiction.**

| Vendor | Solution | Key Features | Timing |
| --- | --- | --- | --- |
| Microsoft | [Sovereign Public Cloud](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/public/overview-sovereign-public-cloud) | Data residency, confidential computing, Data Guardian | Data Guardian phased rollout |
| Google Cloud | [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview) | Data location, key management, personnel access controls | Folders GA (September 2020) |
| AWS | [AWS European Sovereign Cloud](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/) | EU infrastructure operated independently from existing AWS Regions | January 2026 GA |
| OCI | [EU Sovereign Cloud](https://docs.oracle.com/en/solutions/learn-about-eusc/index.html) | EU regions and operations isolated from other OCI realms | Existing |

:::note
Check the requirements for data location, processing, key management, and operator access for each workload. The European Supervisory Authorities’ [2026 DORA list of critical ICT third-party providers](https://www.eiopa.europa.eu/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation-2026-12-16_en) includes AWS EMEA, Microsoft Ireland, and Google Cloud EMEA. Oracle EMEA Holdings Limited is the designated Oracle group entity from 2027. The designation establishes ICT risk oversight. Check applicable law, contracts, and internal policies for location restrictions.
:::

### EU Regulatory Linkage

| Regulation | Impact on Landing Zone |
| --- | --- |
| **[DORA](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng)** (applies since January 17, 2025) | Financial entities must manage ICT third-party risk and prepare exit strategies for ICT services supporting critical or important functions |
| **[NIS2](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)** | Map applicable national cybersecurity risk-management measures for essential and important entities to landing zone controls and evidence |
| **[EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng)** (Article 50 transparency obligations apply from August 2, 2026) | Chapter III, Sections 1–3 apply to Annex III high-risk systems on December 2, 2027, and Annex I high-risk systems on August 2, 2028 (except Article 6(5)). Map applicable Article 10 data governance requirements to classification and access policies. |

## References

### AWS

- [AWS Control Tower documentation](https://docs.aws.amazon.com/controltower/)
- [AWS Organizations documentation](https://docs.aws.amazon.com/organizations/)

### Azure

- [Azure Landing Zone architecture](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/)
- [Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/)

### Google Cloud

- [Google Cloud Terraform blueprints](https://docs.cloud.google.com/docs/terraform/blueprints/terraform-blueprints)
- [Enterprise Foundations Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations)

### OCI

- [OCI Landing Zone documentation](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/oci-landing-zones-overview.htm)
- [CIS OCI Benchmark](https://docs.oracle.com/en/solutions/cis-oci-benchmark/)
