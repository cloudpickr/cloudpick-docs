---
title: "IAM Practical Design and Security Operations"
description: "Compares IAM practical design, authentication methods, permission models, least-privilege tools, and long-term credential risks across vendors."
---

> Last reviewed: September 2026

## Overview

This document focuses on the **practical operation** of IAM — choosing credentials, applying them by identity type, practicing least privilege, and security checks.

:::note
For a vendor product comparison, authentication methods, and an overview of permission models, see [IAM Overview](../../about-cloud/iam-overview/).
:::

## Types of Credentials

There are broadly three ways to authenticate in the cloud. **Which credential you use for which identity** is the core of security.

| Method | Characteristics | Suitable for |
| --- | --- | --- |
| **Long-term credentials** (Access Key, API Key) | Extended exposure if leaked | ❌ Avoid when possible |
| **Role-based temporary credentials** (IAM Role, Managed Identity) | Automatically issued/expired. No secrets needed in code | ✅ Devices/services (workloads) |
| **Federation** (OIDC, SAML, Workload Identity) | Exchanges an external IdP token for cloud permissions | ✅ People (SSO), third parties, CI/CD |

:::caution
**Principle:** people should use SSO + MFA + federation, services should use role-based temporary credentials, and third parties should use federation + time limits. Long-term keys are a last resort.
:::

:::danger
**Why long-term keys are dangerous:** if exposed in a Git repository, log, or environment variable, they can be exploited immediately. If a departed employee's key isn't revoked, external access can continue indefinitely. Without automated rotation, the same key may remain in use for years.
:::

:::tip
**Advantages of role-based authentication:** tokens are automatically issued and expired, limiting the damage from a leak. There's no need to embed secrets in code, and rotation happens automatically, removing the management burden.
:::

## Applying Identity Types

There are broadly three types of identity managed under IAM. Each has a different method for creation, granting permissions, and revocation.

### People (employees/contractors)

| Lifecycle stage | What to do | Vendor-specific method |
| --- | --- | --- |
| **Onboarding** | Create the account + assign to a group + enforce MFA | AWS: create a user in Identity Center or integrate an external IdP (Okta, Microsoft Entra ID). Azure: create an Entra ID user. Google Cloud: Cloud Identity or Workspace. OCI: create an Identity Domain user |
| **Department transfer** | Remove existing groups + assign new groups | If permissions are group-based, only the group needs to change. If individual policies were attached, manual cleanup is required |
| **Offboarding** | Disable → revoke sessions → delete after retention | Preserve audit records first |
| **Periodic review** | Detect unused accounts/excessive permissions | AWS: Access Analyzer, Azure: Access Reviews, Google Cloud: IAM Recommender |

**Practical principles:**
- Don't attach policies directly to individual users → manage permissions on a **group basis**
- Console access must require **SSO + MFA**
- Include "disable cloud account" in the HR offboarding checklist

### Devices/Services (Workloads)

How to grant permissions to **non-human workloads** such as EC2, Lambda, containers, and CI/CD pipelines.

| Vendor | Recommended method | Description |
| --- | --- | --- |
| AWS | **IAM Role** (Instance Profile, Task Role, Execution Role) | Attaching a role to EC2/ECS/Lambda automatically injects temporary credentials. Also offers IAM for agents (Preview, December 1, 2026; supports Amazon EKS and Bedrock AgentCore Runtime/Gateway), which provides SPIFFE-compliant verifiable identities for AI agents and workloads on top of existing IAM roles |
| Azure | **Managed Identity** (System-assigned / User-assigned) | Tokens for VMs, App Service, and Azure Functions. Microsoft Entra Agent ID (GA) for agents |
| Google Cloud | **Attached service account** / Workload Identity Federation for GKE | Keyless GKE authentication. Agent Identity (GA) authenticates agents to external services and Cloud Run or GKE workloads. Agent Identity for GKE (GA) |
| OCI | **Instance Principal / Resource Principal** | Grant permissions to Compute/Function via dynamic group matching |

**Never do this:**
- Hardcode an Access Key/Service Account Key in an environment variable or code
- Share a single service account across multiple workloads (prevents permission separation)

**Do this instead:**
- Create a separate role/identity per workload (enables least privilege)
- Issue temporary credentials for CI/CD pipelines via OIDC Federation (e.g., GitHub Actions → AWS Role)

:::danger
**Azure phase 2 MFA** — rollout began October 1, 2025, for user accounts creating, updating, or deleting Azure resources. Reads are exempt. Use workload identities for automation. [Microsoft guidance](https://learn.microsoft.com/entra/identity/authentication/concept-mandatory-multifactor-authentication)
:::

### Third Parties (external partners/SaaS/vendors)

For when an external organization or SaaS service needs access to your cloud resources.

| Scenario | Recommended method | Caution |
| --- | --- | --- |
| **External SaaS accessing your S3/Blob** | Cross-account Role (AWS), Service Principal + RBAC (Azure), Workload Identity Federation (Google Cloud) | Specify the external account ID explicitly in the trust policy. No wildcards (`*`) |
| **Partner engineer accessing the console** | Create a dedicated role + time limit + enforce MFA | No standing access. Activate only when needed via a JIT approach |
| **Auditing/consulting firms** | Read-only role + limited to specific resources | Don't grant full-account read access. Only the necessary services |
| **External CI/CD services (e.g., GitHub Actions)** | OIDC Federation (keyless token exchange) | Use OIDC instead of long-term keys. Restrict by repository/branch conditions |

**Vendor-specific external access mechanisms:**

| Vendor | Cross-account/tenant | External IdP integration |
| --- | --- | --- |
| AWS | Cross-account IAM Role (external account ID specified in trust policy). [IAM Cross Organization Delegation and Access (CODA)](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-crossorgdelegationaccess/) delegates cross-organization access for a customer-approved period. Requires opt-in through AWS Support | OIDC/SAML Federation, IAM Identity Center, IAM Credential Broker (Public Preview, November 29, 2026; for external SaaS and other cloud access) |
| Azure | B2B Collaboration (Entra ID guests), Lighthouse (for MSPs) | Entra External ID, Workload Identity Federation |
| Google Cloud | Cross-project IAM binding, Workload Identity Pool | Workforce Identity Federation, Workload Identity Federation |
| OCI | Cross-tenancy Policy (`define tenancy`), Identity Domain Federation | SAML/OIDC Federation |

:::caution
**Core principle for third-party access:** never share long-term keys. Use role-based temporary access + least privilege + time limits + audit logging. Remove the trust relationship immediately when the contract ends.
:::

## Least-Privilege Enforcement Tools

To uphold the principle of least privilege, you need to continuously monitor actual permission usage and remove unnecessary permissions. IAM anomaly detection (abnormal API calls, etc.) integrates with the threat detection services covered in [Security Posture Management](../../security/security-posture/).

| Vendor | Product | Function |
| --- | --- | --- |
| AWS | IAM Access Analyzer | Finds unused access and drafts policies from CloudTrail activity. [Accounts that disable role manager receive a no-cost unused access analyzer for 120 days, once per account](https://aws.amazon.com/about-aws/whats-new/2026/12/iam-extends-no-cost-analyzer/) |
| AWS | CloudTrail | Event history shows management events. Data events require separate configuration |
| Azure | Entra ID Governance (Access Reviews) | Schedules access reviews and applies decisions |
| Google Cloud | IAM Recommender | Detects unused permissions + recommends reductions |
| Google Cloud | Policy Analyzer | Analyzes who can access which resources |

### Practical Guidance

- Start with least privilege. Review usage and remove unused access.
- Review unused roles and permissions regularly (quarterly).
- Use roles/managed identities for service-to-service access instead of long-term credentials (Access Keys).

## Multi-Cloud Unified Identity (Identity Federation)

Creating separate accounts with each vendor when using multiple clouds leads to fragmented management. **Configuring SSO (Single Sign-On) to all clouds from a single IdP (Identity Provider)** is the starting point for multi-cloud IAM.

| Approach | Description | Tools |
| --- | --- | --- |
| **Central IdP + federation** | Authenticate once with a single IdP, then federate to each cloud via SAML/OIDC | Microsoft Entra ID, Okta, Google Workspace |
| **AWS Identity Center** | AWS-native SSO. [Up to three external SAML 2.0 IdPs per instance](https://aws.amazon.com/about-aws/whats-new/2026/12/iam-identity-center-multiple-idps/), with SCIM provisioning required | AWS IAM Identity Center |
| **Cross-cloud workload identity** | Handles service-to-service authentication without long-term keys | OIDC Federation, Workload Identity |
| **External SaaS and cross-cloud credential brokering** | Brokers credentials so applications and agents can access Snowflake, Databricks, Salesforce, and services in Azure and GCP without rebuilding OAuth and credential handling in every app (Public Preview, November 29, 2026) | AWS IAM Credential Broker (Public Preview) |

:::note
Review permissions and audit logs in each cloud.
:::

## IAM Security Checklist

- [ ] Is MFA configured on the root/global admin account?
- [ ] Is the root account avoided for day-to-day work?
- [ ] Are there no services still using long-term credentials (Access Keys)? (Convert to role-based)
- [ ] Have accounts/roles unused for 90+ days been disabled?
- [ ] Are there no users with excessive permissions (e.g., AdministratorAccess)?
- [ ] Does service-to-service access use roles/Managed Identity/Instance Principal?
- [ ] Are time limits and conditions set for external (third-party) access?
- [ ] Is CloudTrail/Activity Log/Audit Log enabled?
- [ ] Are periodic (quarterly) permission reviews performed?
- [ ] Is disabling departed employees' accounts included in the HR process?
- [ ] When using multiple clouds, is SSO configured through a central IdP?

## Common Mistakes

- **Attaching policies directly to individual users** — without group-based management, permission cleanup gets missed during offboarding/transfers, and excessive permissions accumulate
- **Using long-term Access Keys in CI/CD** — storing long-term keys as secrets instead of using OIDC Federation makes them immediately exploitable if leaked
- **Deleting accounts before record retention** — disable accounts and retain audit records before deletion.

## References

### AWS

- [AWS IAM Documentation](https://docs.aws.amazon.com/ko_kr/iam/)
- [IAM Identity Center Documentation](https://docs.aws.amazon.com/ko_kr/singlesignon/)
- [IAM Access Analyzer](https://docs.aws.amazon.com/ko_kr/IAM/latest/UserGuide/what-is-access-analyzer.html)
- [IAM Best Practices](https://docs.aws.amazon.com/ko_kr/IAM/latest/UserGuide/best-practices.html)
- [Well-Architected — Continuous Reduction of Permissions](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_permissions_continuous_reduction.html)

### Azure

- [Microsoft Entra ID Documentation](https://learn.microsoft.com/ko-kr/entra/identity/)
- [Azure RBAC Documentation](https://learn.microsoft.com/ko-kr/azure/role-based-access-control/)
- [Entra ID Governance](https://learn.microsoft.com/ko-kr/entra/id-governance/)
- [Conditional Access](https://learn.microsoft.com/ko-kr/entra/identity/conditional-access/)

### Google Cloud

- [Cloud IAM Documentation](https://cloud.google.com/iam/docs)
- [IAM role recommendations](https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview)
- [Policy Analyzer](https://cloud.google.com/policy-intelligence/docs/analyze-iam-policies)
- [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation)

### OCI

- [OCI IAM Documentation](https://docs.oracle.com/en-us/iaas/Content/Identity/home.htm)
- [OCI Identity Domains](https://docs.oracle.com/en-us/iaas/Content/Identity/domains/overview.htm)
- [OCI Policy Syntax](https://docs.oracle.com/iaas/Content/Identity/policyreference/policyreference.htm)
