---
title: "Backup and Recovery"
description: "Compares integrated backup services, RPO/RTO trade-offs, the 3-2-1 rule, and ransomware preparedness across vendors."
---

> Last reviewed: September 2026

## Overview

On-premises teams can use backup software with tape libraries or separate storage to run backups and enforce retention policies.

An **integrated backup service** centrally manages backup schedules and retention for supported VMs, block storage, file systems, and databases. Restore locations and cross-region backup copy support vary by workload.

## Product Comparison

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | AWS Backup | EBS, EFS, RDS, DynamoDB, S3, and more. Cross-region and cross-account copies vary by resource. Hybrid backup uses Cohesity technology |
| Azure | Azure Backup | Recovery Services vault (VMs, Files, SQL Server on VMs), Backup vault (Disks, Blob, AKS, and others) |
| Google Cloud | Backup and DR Service | Compute Engine, Cloud SQL, AlloyDB, Filestore, and more. GKE uses the separate Backup for GKE service |
| OCI | Block Volume backups / Autonomous Recovery Service | Policy-based volume backups through Block Volume. Oracle databases use Recovery Service |

### Individual Service Backups

Beyond integrated services, individual services offer options such as snapshots, images, and automated backups. Object versioning and replication can support a backup design.

| Target | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **Block disk** | EBS snapshot | Managed Disk snapshot | Persistent Disk snapshot | Block Volume backup |
| **VM recovery** | AMI | VM Restore Point | Machine Image | Boot volume backup, with data volumes protected separately |
| **Managed DB** | RDS automated backup + snapshot | Azure SQL Database automated backup | Cloud SQL automated backup | Base Database Service automated backup |
| **Object storage** | S3 versioning + Replication | Blob versioning + Replication | Object Versioning | Source versioning, replication excludes older versions |

## Key Differences

**AWS Backup** — Copy recovery points for supported resources to a separate account. After the grace period, compliance-mode Vault Lock prevents deletion during retention. A Cohesity-based appliance protects supported on-premises and self-managed resources. Vault Lock applies to recovery points copied to a cloud vault.

**Azure Backup** — Use a Recovery Services vault or Backup vault depending on the workload. Azure Site Recovery separately handles replication and failover. Azure VMs can also be backed up to a Recovery Services vault in another subscription within the same tenant and region (GA). Confidential VMs are excluded from cross-subscription backup. [Support matrix](https://learn.microsoft.com/azure/backup/backup-support-matrix-iaas) Existing backup data cannot be moved between vaults. [Azure Backup support matrix](https://learn.microsoft.com/azure/backup/backup-support-matrix)

**Google Cloud Backup and DR** — Backup plans manage supported workloads. A backup plan in a central administration project can protect resources across service projects.

**OCI** — Block Volume offers policy-based block and boot volume backups and cross-region backup copies. Base Database Service can use Autonomous Recovery Service for managed automated backups.

## Backup Frequency and Cost

Set backup intervals based on the recovery point objective and the amount of changed data. Check cost drivers such as storage, transfers, and restore requests.

| Strategy | Frequency | Main cost drivers | Example workloads |
| --- | --- | --- | --- |
| Daily snapshot | 24 hours | Stored data and retention | Dev/test environments |
| Hourly snapshot | 1 hour | Stored changed blocks and retention | General business systems |
| Synchronous replication (supplements backup) | Continuous | Replica infrastructure and transfers | Systems that require a low RPO |
| Archive backup | Set by retention policy | Long-term storage and retrieval | Data kept for long-term retention |

:::note
Backup frequency is derived from the Recovery Point Objective (RPO). For details on aligning RPO/RTO with business needs, see [Disaster Recovery](../../governance/dr/).
:::

## Backup Types

Choose a backup method based on the trade-off between data volume and restore time.

| Type | Description | Advantages | Disadvantages |
| --- | --- | --- | --- |
| **Full Backup** | Copies all data every time | Complete restore from a single backup | Requires significant storage space and time |
| **Incremental Backup** | Stores only changes since the last backup | Saves storage space/time | Restore requires the full backup plus all incrementals |
| **Differential Backup** | Stores changes since the last full backup | Restore requires only the full backup plus the most recent differential | Uses more space than incremental |
| **Snapshot** | Records disk state at a point in time | Can store changes at block level | Storage location and restore options vary by service |

For example, the first EBS snapshot stores the blocks written to the volume. Later snapshots store changed blocks incrementally. EBS manages the blocks needed to restore the point-in-time volume from each snapshot.

:::note
Keeping snapshots only in the same account and region can make the recovery copy inaccessible during an account compromise or regional outage. Separate administrative permissions and a copy in another region address different risks.
:::

## The 3-2-1 Backup Rule

This backup rule spreads recovery copies across media and locations.

- **3** copies: the original plus 2 backups
- **2** types of media: different storage media or services
- **1** copy offsite: keep it in a location geographically separate from production, such as another region

Example of applying 3-2-1 to a cloud workload:
- Original: a database on an EBS volume in the production account
- Copy 1: an EBS snapshot in the same region
- Copy 2: a database export written to offline tape and kept at a separate facility

## Ransomware Preparedness

Backups themselves can become a ransomware target. Immutable backups are essential.

| Feature | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **Immutable backup** | Backup Vault Lock (WORM) | Recovery Services Vault Immutability | Backup Vault Immutability | Immutable Backup |
| **MFA delete protection** | Backup Vault Lock | Soft Delete + MFA | Bucket Lock | Resource Lock |
| **Cross-account isolation** | Separate Backup Account + Vault replication | Cross-tenant Backup | Cross-Project Backup | Cross-Tenancy Backup |

## Relationship to DR

Backup is the **material** for DR (disaster recovery), not DR **itself**.

### Why Snapshot-Based Incremental Backup Falls Short of DR

| Limitation | Description |
| --- | --- |
| **RPO gap** | Snapshots are periodic (hourly/daily). Changes since the last snapshot are lost |
| **RTO delay** | Restoring a volume from a snapshot, attaching the instance, and starting the service can take tens of minutes to hours |
| **Infrastructure not included** | Snapshots cover disk data only. The entire infrastructure — network, LB, DNS, IAM, etc. — must be restored for the service to come up |
| **Dependency consistency** | Taking snapshots of DB + app + cache at different points in time can cause data inconsistency |
| **Lack of testing** | Even with snapshots, recovery may fail during an actual incident if the recovery procedure is never tested |

### Backup vs. DR Comparison

| Aspect | Backup (Snapshot) | DR (Disaster Recovery) |
| --- | --- | --- |
| Purpose | Prevent data loss | Ensure service continuity |
| Recovery target | Individual files/volumes/DB | Entire service (infrastructure + data + configuration) |
| RPO | Hours to days | Seconds to minutes (real-time replication) |
| RTO | Tens of minutes to hours | Seconds to minutes (automatic failover) |
| Method | Snapshot + cross-region copy | Pilot Light / Warm Standby / Active-Active |
| Cost | Low (storage cost only) | Incurs standby infrastructure cost |

:::note
See [Disaster Recovery](../../governance/dr/) for actual DR strategies and implementation methods.
:::

## Ongoing Practices

- **Perform regular recovery tests** — A backup is meaningless if it cannot be restored. Perform an actual recovery test at least once per quarter.
- **Review retention policies** — Revisit retention periods and storage classes as compliance requirements change or data grows.

## Common Mistakes

- **Keeping snapshots only in the same account/region** — Backups are lost together with the account/region in the event of account compromise or a regional outage. Replicate to a separate account/region per the 3-2-1 rule
- **Creating backups without recovery testing** — Discovering too late, during an actual incident, that the recovery procedure doesn't work or that data is corrupted
- **Not configuring immutable backups** — Ransomware can encrypt or delete backups too, making recovery impossible

## Checklist

- [ ] Does the 3-2-1 rule apply, keeping at least one backup in a separate account or different region?
- [ ] Is an actual recovery test performed at least once per quarter, with results documented?
- [ ] Is Backup Vault Lock / Immutability configured to prevent backup deletion?

## References

### AWS

- [AWS Backup documentation](https://docs.aws.amazon.com/ko_kr/aws-backup/)
- [EBS Snapshots documentation](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/EBSSnapshots.html)

### Azure

- [Azure Backup documentation](https://learn.microsoft.com/ko-kr/azure/backup/)
- [Azure Site Recovery documentation](https://learn.microsoft.com/ko-kr/azure/site-recovery/)

### Google Cloud

- [Backup and DR Service documentation](https://cloud.google.com/backup-disaster-recovery/docs)
- [Persistent Disk snapshots](https://cloud.google.com/compute/docs/disks/create-snapshots)

### OCI

- [OCI Block Volume backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)
- [OCI Boot Volume backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm)
