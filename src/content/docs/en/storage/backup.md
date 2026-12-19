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
| **VM recovery** | AMI | VM Restore Point. [Instant Access](https://learn.microsoft.com/azure/virtual-machines/virtual-machines-create-restore-points#instant-access) (GA) lets you start restoring Premium SSD v2 or Ultra Disk data disks from application-consistent restore points before the background copy completes | Machine Image | Boot volume backup, with data volumes protected separately |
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

Backups can also be targeted by ransomware. Consider immutable copies and separate administrative privileges.

| Feature | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **Immutable backup** | AWS Backup Vault Lock (compliance), logically air-gapped vault | Locked immutable vault | Backup vault with enforced retention | Block Volume Retention Lock (Compliance) |
| **Protection for critical operations** | Multi-party approval for restore access to a logically air-gapped vault | Multiuser authorization through Resource Guard | PAM multi-party approval to remove the project deletion lien | Block Volume deletion prevention (Governance) |
| **Isolation and recovery boundary** | Copy to a separate backup account | Cross-subscription VM backup (same tenant), cross-tenant restore (Preview, vaulted recovery points only) | Protect service projects from a central backup project | Autonomous Recovery Service in an Oracle-managed tenancy |

## Relationship to DR

Backup is the **material** for DR (disaster recovery), not DR **itself**.

### Why Snapshot-Based Incremental Backup Falls Short of DR

| Limitation | Description |
| --- | --- |
| **RPO gap** | A snapshot cannot recover changes made after it was taken |
| **RTO delay** | Account for the time to restore volumes, attach them to instances, and start services |
| **Infrastructure not included** | Snapshots cover disk data only. The entire infrastructure — network, LB, DNS, IAM, etc. — must be restored for the service to come up |
| **Dependency consistency** | Taking snapshots of DB + app + cache at different points in time can cause data inconsistency |
| **Lack of testing** | Even with snapshots, recovery may fail during an actual incident if the recovery procedure is never tested |

### Backup vs. DR Comparison

| Aspect | Backup (Snapshot) | DR (Disaster Recovery) |
| --- | --- | --- |
| Purpose | Recover data from a point-in-time copy | Restore service and maintain continuity after a disruption |
| Recovery target | Individual files/volumes/DB | Entire service (infrastructure + data + configuration) |
| RPO | Depends on the latest usable snapshot | Depends on the strategy, including backup frequency or replication lag |
| RTO | Depends on how long data recovery takes | Includes time for infrastructure startup, failover, and validation |
| Method | Snapshots with cross-region copies as needed | Backup and restore / Pilot Light / Warm Standby / Active-Active |
| Cost | Backup management, storage, and restore charges | May add replication and standby infrastructure costs, depending on the strategy |

:::note
See [Disaster Recovery](../../governance/dr/) for actual DR strategies and implementation methods.
:::

## Ongoing Practices

- **Perform regular recovery tests** — A backup is meaningless if it cannot be restored. Perform an actual recovery test at least once per quarter.
- **Review retention policies** — Revisit retention periods and storage classes as compliance requirements change or data grows.

## Common Mistakes

- **Keeping snapshots only in the same account and region** — Maintain an offsite copy with separate permissions to prepare for account compromise and regional outages.
- **Creating backups without recovery testing** — Discovering too late, during an actual incident, that the recovery procedure doesn't work or that data is corrupted
- **Skipping immutable backups** — Ransomware can delete or encrypt backups. Configure immutable copies that meet retention requirements.

## Checklist

- [ ] Do you keep a backup copy offsite, such as in another region, in line with the 3-2-1 rule?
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

- [Backup and DR Service documentation](https://docs.cloud.google.com/backup-disaster-recovery/docs)
- [Persistent Disk snapshots](https://docs.cloud.google.com/compute/docs/disks/create-snapshots)

### OCI

- [OCI Block Volume backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)
- [OCI Boot Volume backups](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm)
