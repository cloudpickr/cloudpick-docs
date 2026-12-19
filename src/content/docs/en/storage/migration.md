---
title: "Storage Migration"
description: "Compares online/offline transfer methods and tools for moving large-scale data to the cloud across vendors."
---

> Last reviewed: September 2026

## Overview

Migration refers to moving large volumes of data from on-premises or another cloud into the cloud. It might seem as simple as running `aws s3 cp`, but at a scale of several TB to several PB, network bandwidth, cost, and time all become major constraints.

### Migration Types

| Type | Description | Target |
| --- | --- | --- |
| **Online transfer** | Transfers data over the network | A few GB to a few TB, fast network environments |
| **Offline transfer** | Ships data on a physical device | Tens of TB to several PB, limited network environments |
| **Hybrid replication** | Initial offline transfer followed by ongoing online increments | Large data volumes requiring continuous updates |
| **File gateway** | On-premises cache + cloud storage backend | Gradual transition, tolerant of access latency |

## Choosing a Transfer Method

The theoretical transfer time is the data size in decimal units divided by the link rate.

| Data size | 1Gbps network | 10Gbps network | Recommended method |
| --- | --- | --- | --- |
| 100GB | About 13 minutes | About 1.3 minutes | Online (standard transfer) |
| 1TB | About 2.2 hours | About 13 minutes | Online (DataSync, Storage Transfer Service) |
| 10TB | About 22 hours | About 2.2 hours | Online + dedicated connection (Direct Connect, ExpressRoute) |
| 100TB | About 9.3 days | About 22 hours | Compare online transfer and device shipping (e.g., Data Box) |
| 1PB | About 93 days | About 9.3 days | Consider shipping multiple devices or using a high-speed dedicated connection |

> These times assume continuous use at the full link rate.

:::caution
Estimate transfer time using measured throughput and budget separately for retries and verification.
:::

## Cost Considerations

For storage migration, the choice of transfer method has a major impact on cost.

| Item | Online transfer | Offline transfer |
| --- | --- | --- |
| **Egress cost (on export)** | Check source transfer charges | Check export service and shipping fees |
| **Ingestion cost** | Check transfer service and write request charges | Check import service and write request charges |
| **Storage cost** | Check destination storage charges | Check destination storage charges |
| **Device rental fee** | Check transfer agent and dedicated link costs | Check device rental and extended-use fees |
| **Transfer time** | Estimate from measured network throughput | Include shipping, return, and ingestion time |
| **Labor cost** | Can be automated | Requires handling device pickup/return |

> Check each vendor's official pricing page for current rates.

:::note
For one-time migrations, compare online transfer time at measured throughput with device shipping schedules. Consider online transfer for ongoing synchronization.
:::

## Online Transfer Services

### Large File Transfer

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | [DataSync](https://aws.amazon.com/datasync/) | Online transfer between NFS/SMB/S3. Supports incremental transfer |
| AWS | [Storage Gateway](https://aws.amazon.com/storagegateway/) | On-premises cache + S3 backend |
| Azure | [AzCopy](https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10) | CLI-based high-performance Blob transfer |
| Azure | [Azure File Sync](https://learn.microsoft.com/azure/storage/file-sync/) | Synchronizes an on-premises Windows file server with Azure Files |
| Google Cloud | [Storage Transfer Service](https://cloud.google.com/storage-transfer-service) | Transfers from S3/Azure Blob/HTTP into Cloud Storage |
| Google Cloud | [gcloud storage](https://docs.cloud.google.com/storage/docs/gsutil-transition-to-gcloud) | Recommended CLI for Cloud Storage transfers |
| OCI | [OCI CLI Object Storage sync](https://docs.oracle.com/en-us/iaas/tools/oci-cli/latest/oci_cli_docs/cmdref/os/object/sync.html) | Synchronizes a local file system with Object Storage |
| OCI | [rclone](https://docs.oracle.com/en-us/iaas/Content/Object/data-migration.htm) | Migrates data to Object Storage |

### Object Storage-to-Object Storage Replication

For disaster recovery, consider bucket-to-bucket replication within a cloud or built-in redundancy in a multi-region bucket.

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | S3 Cross-Region Replication (CRR) | Supports both same-account and cross-account |
| AWS | S3 Replication Time Control (RTC) | SLA of 99.9% replicated within 15 minutes per region pair per month |
| Azure | Blob Object Replication | Asynchronous replication across accounts |
| Google Cloud | Cloud Storage Dual-region / Multi-region | Automatic replication across regions based on the bucket location type |
| OCI | Object Storage Replication | Asynchronous replication to a region and bucket specified by policy |

## Offline Transfer Services

Used when network transfer is impractical due to data size, or when the network environment is limited.

| Vendor | Product | Capacity | Feature |
| --- | --- | --- | --- |
| AWS | Snowball Edge | ~80 TB | Not available to new customers as of Nov 7, 2025 (existing customers only). New customers should use Data Transfer Terminal or [DataSync](https://aws.amazon.com/datasync/) |
| AWS | Snowcone / Snowmobile | — | Discontinued (Snowcone HDD/SSD retired Nov 2024; Snowmobile service ended) |
| Azure | [Data Box Disk](https://azure.microsoft.com/products/databox/) | ~35 TB | SSD-based, small capacity |
| Azure | [Data Box](https://azure.microsoft.com/products/databox/) | ~100 TB | Standard device |
| Azure | Data Box Heavy | ~1 PB | Large-capacity device |
| Google Cloud | [Transfer Appliance](https://cloud.google.com/transfer-appliance/docs) | TA40: ~40 TB, TA300: ~300 TB | Standard/large-capacity |
| OCI | [Data Transfer Appliance](https://docs.oracle.com/en-us/iaas/Content/DataTransfer/home.htm) | ~150 TB | Transfer via a rented device |
| OCI | Data Transfer Disk | ~32 TB | Customer purchases the disk and ships it |

> The figures above are illustrative and vary by region/time. Check each vendor's official pricing page for current rates.

### Offline Transfer Steps

1. Order the device through the vendor's console/API
2. The vendor ships the device
3. Copy data onto the device on-premises
4. Ship the device back to the vendor
5. The vendor uploads the data from its data center to cloud storage
6. After verification, the data on the device is securely erased

The process typically takes 2–3 weeks and can significantly reduce network egress costs.

## Hybrid Cache/Gateway

An approach that lets on-premises applications use cloud storage without any changes.

| Vendor | Product | Delivery form |
| --- | --- | --- |
| AWS | [Storage Gateway](https://aws.amazon.com/storagegateway/) | File/Volume/Tape Gateway |
| Azure | [Azure File Sync](https://learn.microsoft.com/azure/storage/file-sync/) | File server extension |
| Google Cloud | [Cloud Storage FUSE](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview) | Mounted like a file system |
| OCI | [Storage Gateway](https://docs.oracle.com/en-us/iaas/Content/StorageGateway/home.htm) | NFS v4 interface |

## Verification and Integrity

Integrity verification is essential after large-scale data transfer.

- **Checksum verification** — Compare the MD5/SHA256 hash of each file
- **File count/size comparison** — Confirm metadata matches between source and destination
- **Sampling test** — Download random files to confirm they can actually be opened
- **Permission preservation check** — Verify owner, read/write permissions, and ACLs are preserved

Vendor tools mostly perform automatic verification, but it's safer to also perform manual verification for critical data.

## Common Mistakes

- **Underestimating network transfer time** — Calculating based on theoretical bandwidth, when actual transfers take 1.5–2x as long. Retries, verification, and network efficiency must be factored in
- **Skipping integrity verification after transfer** — Confirming only file counts without checksum comparison, discovering corrupted files too late
- **Not estimating egress cost in advance** — For tens of TB of online transfer, egress cost can exceed the rental fee for an offline device

## Checklist

- [ ] Have you chosen an online/offline transfer method based on data size and network speed?
- [ ] Do you perform checksum (MD5/SHA256)-based integrity verification after the transfer completes?
- [ ] Have you compared egress cost against device rental fee to choose the most cost-effective method?

## References

### AWS

- [AWS Cloud Data Migration](https://aws.amazon.com/cloud-data-migration/)
- [AWS DataSync documentation](https://docs.aws.amazon.com/datasync/)
- [AWS Snow Family documentation](https://docs.aws.amazon.com/snowball/)
- [AWS Storage Gateway documentation](https://docs.aws.amazon.com/storagegateway/)

### Azure

- [Azure Storage migration overview](https://learn.microsoft.com/azure/storage/common/storage-migration-overview)
- [AzCopy documentation](https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10)
- [Azure Data Box documentation](https://learn.microsoft.com/azure/databox/)
- [Azure File Sync documentation](https://learn.microsoft.com/azure/storage/file-sync/)

### Google Cloud

- [Storage Transfer Service documentation](https://cloud.google.com/storage-transfer/docs)
- [Transfer Appliance documentation](https://cloud.google.com/transfer-appliance/docs)
- [Cloud Storage FUSE documentation](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview)

### OCI

- [OCI Data Transfer documentation](https://docs.oracle.com/en-us/iaas/Content/DataTransfer/home.htm)
- [OCI Storage Gateway documentation](https://docs.oracle.com/en-us/iaas/Content/StorageGateway/home.htm)
- [OCI Object Storage Replication](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingreplication.htm)
