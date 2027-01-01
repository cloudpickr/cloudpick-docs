---
title: "Container Services"
description: "Compares managed Kubernetes, serverless containers, and container registries across vendors, and explains control/data plane concepts."
---

> Last reviewed: October 2026

## Overview

A VM runs an application alongside a guest OS. Each VM needs guest OS patching and image management.

**Containers** package an application and its dependencies into an image. They share the host kernel, so the same image can be deployed to compatible runtimes and platforms.

:::note
For those familiar with EKS: Azure has AKS, Google Cloud has GKE, and OCI has OKE.
:::

An orchestrator such as Kubernetes automates deployment and recovery across containers. In managed Kubernetes, the provider operates the control plane. Responsibility for node upgrades and patches depends on the node management model.

## Product comparison

### Managed Kubernetes

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | Amazon EKS (Elastic Kubernetes Service) | Paid control plane. EKS Auto Mode manages the node lifecycle. See [supported versions](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html). |
| Azure | AKS (Azure Kubernetes Service) | Free tier has no cluster management fee. Agent Grid (limited preview, access approval required), Agent Sandbox extension (preview, ACI quota required), Foundry hosted agents on your own AKS (preview, dedicated node pool required), Flex nodes (preview, user-managed external Linux hosts). |
| Google Cloud | GKE (Google Kubernetes Engine) | Autopilot manages nodes and bills general-purpose workloads per Pod. See [supported versions by channel](https://docs.cloud.google.com/kubernetes-engine/versioning). Agent Sandbox (GA), Agent Substrate (GA, Standard 1.37 or later), Agent Gateway (preview, Rapid channel). |
| OCI | OKE (Oracle Kubernetes Engine) | No cluster management fee for Basic. Virtual Nodes require Enhanced. |

### Serverless / simplified container execution

Services that run containers without you managing the server (node) directly. Examples include AWS Fargate, Azure Container Apps, Google Cloud Cloud Run, and OCI Container Instances. See [Serverless](../../compute/serverless/#serverless-containers) for a detailed comparison of each product.

| Vendor | Representative product |
| --- | --- |
| AWS | AWS Fargate · [Amazon ECS Express Mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) · [AWS App Runner](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html) (existing customers only) |
| Azure | Container Apps · Container Instances (ACI) |
| Google Cloud | Cloud Run |
| OCI | OCI Container Instances |

### Container registry

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | ECR (Elastic Container Registry) | [ECR Public premium content](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ecr-public-premium-content/) supports purchasing and pulling paid container images via AWS Marketplace (Amazon Inspector vulnerability findings on gallery, IAM pull control, pull through cache sync, and entitlement verification on every pull) |
| Azure | ACR (Azure Container Registry) | |
| Google Cloud | Artifact Registry | Also supports non-container packages |
| OCI | OCI Container Registry (OCIR) | |

## Key differences

- **AWS** — Offers ECS and EKS. ECS target tracking policies for CPU and memory support 20-second metrics. In AWS benchmarks, time to trigger scale-out fell from 363 to 86 seconds.
- **Azure** — Container Apps runs containers without requiring you to manage a Kubernetes cluster. Container Apps Express (GA) deploys from a container image and can scale to zero when idle.
- **Google Cloud** — Cloud Run supports deployment from a container image or supported source code.
- **OCI** — OKE Basic has no cluster management fee. Enhanced supports serverless Kubernetes through Virtual Nodes.

## Decision tree

```mermaid
flowchart TD
    A[Container workload] --> B{Team capable of operating K8s directly?}
    B -->|Yes| C{Need multi-cloud/on-premises portability?}
    B -->|No| D{Is serverless sufficient?}
    C -->|Yes| E[Managed K8s<br/>EKS/GKE/AKS/OKE]
    C -->|No| G[Vendor-specific container PaaS<br/>ECS/Container Apps]
    D -->|Yes| F[Serverless containers<br/>Fargate/Cloud Run/Container Apps]
    D -->|No| E
```

## What to choose when

| Situation | Recommendation |
| --- | --- |
| You want to run containers simply, without Kubernetes | AWS ECS or Azure Container Apps |
| You want to deploy a compatible container image serverlessly | Google Cloud Cloud Run |
| You want to avoid a Kubernetes cluster management fee | AKS Free or OKE Basic |
| You want billing based on workload requests without managing nodes | GKE Autopilot (general-purpose Pods) or AWS Fargate |
| You want serverless Kubernetes | OCI OKE Virtual Nodes |
| You want to deploy directly from source code | [Cloud Run source deployment](https://docs.cloud.google.com/run/docs/deploying-source-code) |

## Kubernetes control plane vs. data plane

Managed Kubernetes consists of two layers.

| Layer | Responsible for | Managed by |
| --- | --- | --- |
| **Control plane** | API server, etcd, scheduler, controller manager | Managed by the vendor |
| **Data plane** | Worker nodes, kubelet, container runtime | Responsibility depends on the node management mode |

### Control plane cost

| Vendor | Control plane cost | Notes |
| --- | --- | --- |
| AWS EKS | Paid (billed hourly per cluster) | [EKS pricing](https://aws.amazon.com/eks/pricing/) |
| Azure AKS | No management fee on Free tier | Standard and Premium are paid tiers with an uptime SLA |
| Google Cloud GKE Standard | Paid (per-cluster management fee) | Cluster management fee applies to all modes. A monthly credit can offset roughly one zonal/Autopilot cluster. [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing) |
| Google Cloud GKE Autopilot | Paid cluster management fee | General-purpose Pods are billed on requests. Workloads that select specific hardware are billed per node. The free-tier credit applies to the management fee. [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing) |
| OCI OKE | Basic is free, Enhanced is paid | Virtual Nodes are available on Enhanced |

## Node management strategy

Operational burden varies depending on how you manage the data plane's nodes.

| Strategy | Description | Pros | Cons |
| --- | --- | --- | --- |
| **Self-managed nodes** | User manages node images, patching, and scaling | Control of node configuration | Higher operational burden |
| **Managed node groups** | Providers offer provisioning and upgrades. AKS Automatic also provisions and scales node pools automatically. | Rolling updates and similar features | Users may still configure upgrades and capacity |
| **Serverless nodes (Fargate/Virtual Nodes/Autopilot)** | Provider manages node infrastructure | Less node operations work | Workload support and billing units vary by service |

### Node pool composition

Rather than a single workload type, multiple node pools are configured for varying requirements (GPU, Spot, storage type).

- **General-purpose node pool** — most applications
- **GPU node pool** — ML inference/training pods
- **Spot/Preemptible node pool** — batch jobs, CI
- **ARM node pool** — cost optimization (Graviton, Cobalt, Ampere, Axion)

:::note
Device plugins, GPU sharing (MIG/MPS/time-slicing), quotas, gang scheduling, and observability for GPU node pools are covered in detail in [GPU Infrastructure — GPU Kubernetes and Scheduling](../../ai/gpu-infra/kubernetes-and-scheduling/).
:::

## Container runtime transition

Kubernetes removed Dockershim in 1.24. Support for containerd 1.6 ended in August 2025. For nodes using containerd, check the provider’s support schedule and 2.x compatibility.

### Key changes in containerd 2.x

| Change | Impact | Response |
| --- | --- | --- |
| Docker Image Manifest Schema 1 disabled by default (2.0), removed (2.1) | Default settings prevent pulling Schema 1 images | Inspect manifests with `docker manifest inspect` and rebuild as Schema 2 or OCI images |
| CRI plugin configuration structure changed | containerd 2.0 automatically converts version 2 configuration to version 3 | Validate the resulting configuration before upgrading nodes |
| Sandbox service stabilized | The CRI plugin uses the sandbox controller by default | Validate custom runtime configuration |

### Runtime status by vendor

| Vendor | Default runtime | Notes |
| --- | --- | --- |
| AWS EKS | containerd | Check the runtime version for each EKS-optimized AMI release |
| Azure AKS | containerd | The AzureLinux OS SKU defaults to Azure Linux 3.0 on Kubernetes 1.32 and later. Azure Linux 2.0 support ended in November 2025. |
| Google Cloud GKE | containerd | Container-Optimized OS and Ubuntu node images available |
| OCI OKE | Depends on node image | Oracle Linux 8 platform images use CRI-O |

:::caution
**Docker Schema 1 images** should be rebuilt before upgrading. Signed Schema 1 manifests use the media type `application/vnd.docker.distribution.manifest.v1+prettyjws`.
:::

## Kubernetes production-readiness checklist

- [ ] Are nodes distributed across multiple AZs?
- [ ] Have you set resource requests and limits on pods?
- [ ] Have you configured liveness/readiness probes?
- [ ] Have you configured a Horizontal Pod Autoscaler?
- [ ] Have you restricted pod-to-pod communication with a Network Policy?
- [ ] Have you integrated with cloud IAM via Workload Identity (not using Service Account Keys)?
- [ ] Have you restricted image pulls to only a private registry?
- [ ] Have you configured log/metric/trace collection?
- [ ] Have you established an etcd/PV backup strategy (Velero, etc.)?
- [ ] Have you decided on a cluster upgrade strategy?
- [ ] Have you verified containerd 2.x compatibility (Docker Schema 1 images not supported)?

:::note
For Day-2 operations details, see [Kubernetes Operations](../../devops/kubernetes-operations/).
:::

## Common mistakes

- **Using K8s for what doesn't need it** — Introducing Kubernetes for a simple web app or small-scale service only adds operational complexity. First check whether ECS, Cloud Run, or Container Apps would suffice.
- **Omitting resource requests and limits** — Kubernetes schedules Pods based on resource requests. Set requests and limits to manage contention for node resources.
- **Using the `latest` tag** — The same tag can point to a different image over time. Pin deployments to an image digest.

## Checklist

- [ ] Have you set resource requests/limits on all pods?
- [ ] Have you pinned images to digests or version tags protected by an immutability policy?
- [ ] Have you configured liveness/readiness probes (health checks)?
- [ ] Have you separated namespaces by environment/team?

## Related documents

- [CI/CD](../../devops/cicd/)
- [IaC](../../devops/iac/)
- [Serverless](../../compute/serverless/)

## References

### AWS

- [Amazon EKS documentation](https://docs.aws.amazon.com/ko_kr/eks/)
- [Amazon ECS documentation](https://docs.aws.amazon.com/ko_kr/ecs/)
- [AWS Fargate documentation](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html)

### Azure

- [AKS documentation](https://learn.microsoft.com/ko-kr/azure/aks/)
- [Container Apps documentation](https://learn.microsoft.com/ko-kr/azure/container-apps/)
- [Container Instances documentation](https://learn.microsoft.com/ko-kr/azure/container-instances/)

### Google Cloud

- [Google Kubernetes Engine documentation](https://docs.cloud.google.com/kubernetes-engine/docs)
- [Google Cloud Run documentation](https://docs.cloud.google.com/run/docs)
- [Google Artifact Registry documentation](https://docs.cloud.google.com/artifact-registry/docs)

### OCI

- [OKE (Oracle Kubernetes Engine) documentation](https://docs.oracle.com/en-us/iaas/Content/ContEng/home.htm)
- [OCI Container Instances documentation](https://docs.oracle.com/en-us/iaas/Content/container-instances/home.htm)
- [OCI Container Registry documentation](https://docs.oracle.com/en-us/iaas/Content/Registry/home.htm)
