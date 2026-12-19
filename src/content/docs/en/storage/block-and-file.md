---
title: "Block and File Storage"
description: "Compares block/file storage differences, volume types, AZ dependency, and anti-patterns across vendors."
---

> Last reviewed: September 2026

## Overview

Object storage fits unstructured data accessed through HTTP APIs. Consider block or file storage when the application needs a block device or a shared file system, respectively.

| Type | Access method | On-premises analogy | Typical use |
| --- | --- | --- | --- |
| **Block** | Device mount (disk) | SSD/HDD attached to a server | DB, OS boot disk |
| **File** | File system mount (NFS/SMB) | NAS (shared folder) | Shared data accessed concurrently by multiple servers |
| **Object** | HTTP API (key-value) | — | Images, backups, data lakes |

### Why Block/File Storage Is Needed

Choose storage based on the access interface the workload needs. Managed VM boot disks, database files, and shared files can have different requirements.

| Use case | Why block/file | Why object storage cannot replace it |
| --- | --- | --- |
| OS boot disk | Attach a bootable block disk to the VM | The object API does not expose a VM boot disk interface |
| DB data files | Provide the latency and disk or file interface the engine expects | Object APIs differ from conventional block updates and file system operations |
| Container Persistent Volume | Provide the block or file access mode the workload needs | An object API alone does not provide block device or file system semantics |
| Shared config/media (concurrent multi-server access) | Access shared files through NFS or SMB | Concurrent writes through object APIs differ from shared file locking |
| HPC scratch (large-scale parallel I/O) | Parallel file systems like Lustre | Consider file system semantics for shared access and parallel I/O |

:::note
On-premises, you can connect a SAN over FC or iSCSI or attach disks directly. In the cloud, you create and attach volumes through APIs. Managed file services either scale storage automatically or let you set the capacity, depending on the product.
:::

## Block Storage

Attach virtual disks to VMs. To use the same volume from multiple instances, check the volume type’s shared access modes and the file system’s support for concurrent access.

:::caution
Whether storage I/O shares network bandwidth with application traffic depends on the instance type. For high-performance databases, check the IOPS and throughput limits for both the volume and the instance.
:::

### Product Comparison

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | Amazon EBS (Elastic Block Store) | General-purpose and provisioned IOPS SSDs, Adaptive Volumes, HDDs |
| Azure | Managed Disks | Premium SSD v2, Ultra Disk |
| Google Cloud | Persistent Disk / Hyperdisk | Provisioned Hyperdisk performance can be adjusted by volume type |
| OCI | OCI Block Volume | Lower Cost / Balanced / Higher Performance / Ultra High Performance |

### Volume Types by Use Case

| Use case | AWS EBS | Azure Managed Disks | Google Cloud |
| --- | --- | --- | --- |
| General purpose (web servers, dev) | gp3 / gp3a | Premium SSD | Hyperdisk Balanced or pd-balanced |
| High-performance DB (low latency) | io2 Block Express / io2a | Premium SSD v2 / Ultra Disk | Hyperdisk Extreme |
| Big data, logs (sequential I/O) | st1 | Standard HDD | Hyperdisk Throughput or pd-standard |
| Infrequently accessed block data | sc1 | — | — |

Snapshot-based backup and recovery are covered in [Backup and Recovery](../../storage/backup/).

### Caution: AZ Dependency

Zonal block volumes normally attach to instances in the same availability zone (AZ). Supported zone-redundant options replicate data so the volume can be used in another zone.

| Vendor | Default behavior | AZ failure mitigation option |
| --- | --- | --- |
| AWS | Single-AZ EBS volumes attach within their AZ | Restore a snapshot in another AZ. EBS Multi-AZ (gp3/io2) replicates synchronously across two AZs with user-initiated failover |
| Azure | Zonal LRS disks attach within their zone | ZRS for Premium SSD and Standard SSD replicates synchronously across three AZs |
| Google Cloud | Zonal Persistent Disk attaches within its zone | Regional Persistent Disk or Hyperdisk Balanced High Availability replicates synchronously across two zones |
| OCI | Block Volume is bound to a single AD | Block Volume replication (cross-AD) asynchronously replicates to another AD in a commercial multi-AD region |

Design and test snapshot restores or replicated-volume failover against the target recovery time for a zone outage.

### Operational Notes

- **Volume resizing** — Supported configurations allow online expansion. To shrink capacity, create a smaller volume and migrate the data.
- **Snapshot recovery** — Restore a volume in another AZ or copy a snapshot to another region for recovery where supported.
- **Machine images** — Use an AWS AMI, Azure VM Image, or Google Cloud Machine Image to recreate a server. Check which disks and configuration the image captures for each service.
- **Performance changes** — AWS gp3 and supported Google Cloud Hyperdisk types let you adjust provisioned performance without detaching the volume.
- **EBS Adaptive Volumes and TRIM** — Adaptive Volumes (gp3a/io2a) charge for the data stored. TRIM is enabled by default for Adaptive Volumes and is unsupported for Multi-AZ volumes.

## File Storage

Managed file storage lets multiple servers access the same file system using protocols such as NFS or SMB. Before migrating, verify protocol, permissions, and file locking behavior.

### Product Comparison

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | EFS (Elastic File System) | NFS. Serverless — capacity scales automatically, mountable from Lambda/containers |
| AWS | FSx | Provides Windows (SMB), Lustre (HPC), NetApp, and OpenZFS as managed services |
| Azure | Azure Files | SMB or NFS shares. Azure File Sync synchronizes Windows file servers with SMB shares |
| Google Cloud | Filestore | NFS. Zonal, Regional, and Multishares for GKE (Enterprise) |
| OCI | OCI File Storage | NFSv3. Supports snapshots and replication |

### Anti-pattern: Don't Use It as a Deployment Source

:::caution
Consider object storage with a CDN for static assets and container images for application deployments. When a deployment requires a shared file system, compare the cost of capacity, throughput, and requests.
:::

## Key Differences

**AWS** — EBS offers Multi-AZ and Adaptive Volumes. FSx supports Windows File Server, Lustre, NetApp ONTAP, and OpenZFS. EFS scales automatically.

**Azure** — VM restore point Instant Access (GA) starts Premium SSD v2 and Ultra Disk restores during background copy. Managed Disk snapshot immutability (Public Preview) supports up to 90 days. Azure Files offers SMB or NFS shares. Azure NetApp Files supports dual protocol.

**Google Cloud** — Filestore Zonal, Regional, and single-share Enterprise support async cross-region replication. NetApp Volumes supports SMB/NFS dual protocol.

**OCI** — Block Volumes support online resizing and performance tier changes, while File Storage is NFSv3-based and offers snapshots and cross-AD replication.

## When to Choose What

| When | Choose this |
| --- | --- |
| Low-latency storage for a high-performance DB | EBS io2a/io2, Azure Ultra Disk, Hyperdisk Extreme, or OCI Ultra High Performance |
| Adjust block storage IOPS while running | EBS gp3 or Hyperdisk Balanced |
| Retain block data during an AZ outage | EBS Multi-AZ, Azure ZRS, Hyperdisk Balanced High Availability, or Regional Persistent Disk |
| Multiple servers need to share files concurrently (NFS) | AWS EFS or Google Cloud Filestore |
| Share data over SMB and NFS | Dual-protocol volumes on Azure NetApp Files, FSx for NetApp ONTAP, or NetApp Volumes |
| Synchronizing an on-premises file server with the cloud | Azure File Sync |
| High-performance file system for HPC | FSx for Lustre, Azure Managed Lustre, Google Cloud Managed Lustre, or OCI File Storage with Lustre |

## Integrated Backup Management

Snapshots operate at the individual volume level, but integrated backup services are also available that manage backups for multiple services (VMs, block, files, DB, etc.) under a single policy.

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | AWS Backup | EBS, EFS, RDS, DynamoDB, S3, and more. Cross-region and cross-account copies vary by resource |
| Azure | Azure Backup | Recovery Services vault for VMs, Files, and SQL Server on VMs. Backup vault for Disks and Blob |
| Google Cloud | Backup and DR Service | Compute Engine, Cloud SQL, AlloyDB, Filestore, and more. GKE uses the separate Backup for GKE |
| OCI | Block Volume backups / Autonomous Recovery Service | Block and boot volumes in Block Volume. Oracle DBs in Recovery Service |

:::note
For details on backup frequency design, the 3-2-1 rule, ransomware preparedness, and the relationship to DR, see [Backup and Recovery](../../storage/backup/).
:::

## Common Mistakes

- **Serving static assets from file storage** — Consider object storage with a CDN.
- **Over-provisioning volume size** — Since shrinking isn't possible, you can't reduce it later. Allocate only what's needed and use online expansion
- **Overlooking zonal attachment limits** — Plan recovery in another AZ.

## Checklist

- [ ] Have you chosen a storage type (block/file/object) that matches the workload's characteristics (DB, shared files, HPC)?
- [ ] Have you configured snapshot-based recovery or regional replication to account for block volumes' AZ dependency?
- [ ] Do you use file storage only when concurrent access from multiple servers is needed, and object storage + CDN for static content?

## References

### AWS

- [Amazon EBS documentation](https://docs.aws.amazon.com/ko_kr/ebs/)
- [EBS volume types](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/ebs-volume-types.html)
- [EBS snapshots](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/EBSSnapshots.html)
- [Amazon EFS documentation](https://docs.aws.amazon.com/ko_kr/efs/)
- [Amazon FSx documentation](https://docs.aws.amazon.com/ko_kr/fsx/)
- [AMI (Amazon Machine Image)](https://docs.aws.amazon.com/ko_kr/AWSEC2/latest/UserGuide/AMIs.html)

### Azure

- [Azure Managed Disks documentation](https://learn.microsoft.com/ko-kr/azure/virtual-machines/managed-disks-overview)
- [Disk type comparison](https://learn.microsoft.com/ko-kr/azure/virtual-machines/disks-types)
- [ZRS (Zone-Redundant Storage) disks](https://learn.microsoft.com/ko-kr/azure/virtual-machines/disks-redundancy#zone-redundant-storage-for-managed-disks)
- [Azure Files documentation](https://learn.microsoft.com/ko-kr/azure/storage/files/)
- [Azure File Sync](https://learn.microsoft.com/ko-kr/azure/storage/file-sync/)

### Google Cloud

- [Persistent Disk documentation](https://docs.cloud.google.com/compute/docs/disks)
- [Hyperdisk documentation](https://docs.cloud.google.com/compute/docs/disks/hyperdisks)
- [Regional Persistent Disk](https://docs.cloud.google.com/compute/docs/disks/regional-persistent-disk)
- [Filestore documentation](https://docs.cloud.google.com/filestore/docs)
- [Machine Image](https://docs.cloud.google.com/compute/docs/machine-images)

### OCI

- [OCI Block Volumes documentation](https://docs.oracle.com/en-us/iaas/Content/Block/home.htm)
- [OCI Block Volume Replication](https://docs.oracle.com/iaas/Content/Block/Concepts/volumereplication.htm)
- [OCI File Storage documentation](https://docs.oracle.com/en-us/iaas/Content/File/home.htm)
