---
title: "Infrastructure as Code (IaC)"
description: "Covers IaC concepts, comparisons of vendor-native and multicloud tools, and Terraform state management and module design."
---

> Last reviewed: December 2026

## Overview

Direct console changes make it harder to reproduce an environment and track why it changed. To rerun a CLI script safely, design it to check the current state and handle repeated execution.

**IaC** (Infrastructure as Code) defines the desired state of infrastructure as code, enabling version control, code review, automated deployment, and change tracking. It replaces the documents that used to describe server configuration on-premises with executable code.

| Approach | Problem | Solved by IaC |
| --- | --- | --- |
| Console clicks | Hard to repeat manual steps and track why changes were made | Version-controlled executable configuration |
| CLI scripts | State checks and idempotency require explicit handling | Declarative tools plan changes between current and desired configurations |
| Manual documentation | Docs and deployed resources can diverge | Define the desired state in code |

### Imperative vs Declarative

- **Imperative** — "Create this, delete that" executed in order. CLI scripts.
- **Declarative** — Define the desired state. The tool compares it with the real state and plans the required changes.

## Product Comparison

### Vendor-native IaC

| Vendor | Product | Language/format | Notes |
| --- | --- | --- | --- |
| AWS | CloudFormation | YAML, JSON | AWS-only. Managed by stack |
| AWS | AWS CDK (Cloud Development Kit) | TypeScript, JavaScript, Python, Java, Go, C# | Generates CloudFormation templates from code |
| Azure | Bicep | Bicep DSL | A concise alternative to ARM Templates |
| Azure | ARM Templates | JSON | Declarative templates for Azure Resource Manager |
| Google Cloud | Infrastructure Manager / Config Connector | HCL (Terraform) / K8s YAML | Managed Terraform service (successor to the discontinued Deployment Manager) and K8s-based management |
| OCI | OCI Resource Manager | HCL (Terraform) | Terraform-based. OCI-native managed offering |

### Multicloud IaC

| Product | Language | Notes |
| --- | --- | --- |
| Terraform / OpenTofu | HCL (HashiCorp Configuration Language) | Manage multiple clouds through providers. Stable series: Terraform 1.17 / OpenTofu 1.13 |
| Pulumi | TypeScript, JavaScript, Python, Go, .NET, Java, YAML | Supports general-purpose languages and YAML. Pulumi Agents includes the built-in Neo agent |
| Crossplane | Kubernetes YAML | Extends the Kubernetes API to manage cloud resources and offer composed APIs |

### Unified Resource Management API

IaC tools read and change resources through vendor management APIs. A common interface can cover supported resource types.

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | Cloud Control API | Common CRUD-L operations for supported AWS and third-party resource types. Used by the Terraform AWSCC provider |
| Azure | Azure Resource Manager (ARM) REST API | Azure resource management layer. Called directly by the AzAPI Terraform provider |
| Google Cloud | Infrastructure Manager API / Kubernetes API | Managed Terraform runs or Kubernetes resource reconciliation through Config Connector |
| OCI | OCI Resource Manager API | Terraform state management + resource provisioning API |

When using the AWSCC provider with Terraform, check whether Cloud Control API supports the resource type.

## Key Differences

**AWS CloudFormation / CDK** — CDK uses language features such as conditionals, loops, and abstractions to generate CloudFormation templates. CDK Mixins became generally available in March 2026 and let you compose reusable configurations. CDK v2 ships the Construct Library and CLI as separate packages. A CloudFormation [stack alias](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html) (December 2026) gives an existing stack one new name without recreating the stack or its resources. The original name keeps working, but you can't use an alias for stack creation or StackSets operations.

**Azure Bicep** — Replaces the complex JSON of ARM Templates with a concise DSL. The VS Code extension provides autocomplete and validation.

**Terraform** — Uses providers to manage AWS, Azure, Google Cloud, and other resources in a single language (HCL). Terraform records the mapping between managed configuration and deployed resources in state.

**OpenTofu** — An MPL-2.0 open-source fork of Terraform and a CNCF Sandbox project. Supports state encryption and early variable evaluation. Check module and provider compatibility before migrating.

**OCI Resource Manager** — A Terraform-based managed IaC service that lets you operate state file management and resource provisioning together from the OCI console.

## Terraform State Management

Terraform stores state in the configured backend. The default local backend uses a file named `terraform.tfstate`. State serves the following roles.

- **Resource mapping** — Links resources in code to actual cloud resource IDs
- **Dependency metadata** — Helps determine deletion order after a resource is removed from configuration
- **Attribute cache** — Records resource attributes in state. A default `plan` refreshes them from the deployed resources

### Local vs Remote Backend

:::caution
The `terraform.tfstate` file contains resource IDs, IPs, etc., and secrets can be **stored in plaintext**. Don't store it locally — always **use a remote backend**, and minimize access permissions to the state file.
:::

| Approach | Advantages | Disadvantages |
| --- | --- | --- |
| **Local state** | Simple to configure | Sharing and recovery require separate handling. Secrets can be stored in plaintext |
| **Remote backend** | Shared state. Locking, encryption, and versioning depend on the backend and its configuration | Requires initial setup |

### Remote Backend Options

| Backend | Use case |
| --- | --- |
| **Amazon S3** | State storage and locking with `use_lockfile`. DynamoDB-based locking is deprecated |
| **Azure Storage** | Azure environment. Blob Storage + Lease-based locking |
| **GCS** | Google Cloud environment. Object versioning tracks history |
| **OCI Resource Manager** | Managed service for Terraform state and job execution in OCI |
| **HCP Terraform** | Multicloud. Integrated UI, policy, and team management |

## Module Design Best Practices

A Terraform module is a reusable unit of infrastructure.

### Hierarchical Structure

```text
environments/
├── dev/
│   └── main.tf       # module calls
├── staging/
│   └── main.tf
└── prod/
    └── main.tf

modules/
├── vpc/              # general-purpose VPC module
├── eks-cluster/      # EKS cluster module
└── rds-instance/     # RDS module
```

### Best Practices

- **Break things down small** — If one module manages too many resources, reuse becomes difficult
- **Use input variables for flexibility** — Avoid hardcoding; expose values through `variables.tf`
- **Declare dependencies via outputs** — So other modules can reference them
- **Pin versions** — Pin to a Git tag or a Terraform Registry version
- **Be careful with defaults** — Avoid defaults unsuitable for production (e.g., `deletion_protection = false`)

## Drift Management

If a resource is changed manually outside of IaC, the code and the actual state fall out of sync (drift).

| Vendor | Drift detection tool |
| --- | --- |
| AWS | CloudFormation Drift Detection and drift-aware change sets, AWS Config Rules |
| Azure | Compliance evaluation with Azure Policy |
| Google Cloud | Config Connector (reconciles supported resources with their declarations) |
| OCI | Resource Manager Drift Detection |
| Terraform | `terraform plan` (compares current state against code) |

Make the IaC pipeline the default change path and use IAM permissions and organization policies to limit direct changes. For security checks on IaC code itself (Checkov, tfsec, and similar tools), see [DevSecOps](../../devops/devsecops/).

## Common Mistakes

- **Modifying directly in the console and leaving drift unaddressed** — Manually changing a resource in the console causes the code and actual state to diverge (drift). Leaving this unaddressed causes unexpected changes at the next `apply`.
- **Storing state locally** — Use a remote backend to share and recover state when working as a team.
- **Copy-pasting instead of modularizing** — Copying the same code across multiple environments means every location must be manually updated on a change, causing inconsistency.
- **Running Azure IaC with a user account** — User identities are subject to MFA requirements in management tools such as Azure CLI. For unattended CI/CD, use a managed identity or a service principal configured for workload identity federation. See [IAM — Azure MFA enforcement](../../security/iam/).

## Checklist

- [ ] Do you use a remote state store such as Amazon S3, Azure Storage, or GCS?
- [ ] Do you perform drift detection regularly (`terraform plan`, Config Rules, etc.)?
- [ ] Is common infrastructure separated into reusable modules?
- [ ] Is there a process to review `plan` results during code review?

## Related Documents

- [CI/CD](../../devops/cicd/)
- [Cloud Management Tools (Console, CLI, SDK)](../../about-cloud/console-cli-sdk/)

## References

### AWS

- [AWS CloudFormation Documentation](https://docs.aws.amazon.com/ko_kr/cloudformation/)
- [AWS CDK Documentation](https://docs.aws.amazon.com/ko_kr/cdk/)

### Azure

- [Bicep Documentation](https://learn.microsoft.com/ko-kr/azure/azure-resource-manager/bicep/)
- [ARM Templates Documentation](https://learn.microsoft.com/ko-kr/azure/azure-resource-manager/templates/)

### Google Cloud

- [Config Connector Documentation](https://docs.cloud.google.com/config-connector/docs)

### OCI

- [OCI Resource Manager Documentation](https://docs.oracle.com/en-us/iaas/Content/ResourceManager/home.htm)
- [OCI Terraform Provider](https://registry.terraform.io/providers/oracle/oci/latest/docs)

### Multicloud

- [Terraform Documentation](https://developer.hashicorp.com/terraform/docs)
- [OpenTofu Documentation](https://opentofu.org/docs/)
- [Pulumi Documentation](https://www.pulumi.com/docs/)
