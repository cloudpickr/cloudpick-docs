---
title: "블록·파일 스토리지"
description: "블록/파일 스토리지 차이, 볼륨 타입, AZ 종속성, 안티패턴을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

객체 스토리지는 HTTP API로 비정형 데이터를 다루는 데 적합합니다. 애플리케이션에 블록 디바이스나 공유 파일 시스템이 필요하면 각각 블록 또는 파일 스토리지를 검토합니다.

| 유형 | 접근 방식 | 온프레미스 비유 | 대표 용도 |
| --- | --- | --- | --- |
| **블록** | 디바이스 마운트 (디스크) | 서버에 장착한 SSD/HDD | DB, OS 부팅 디스크 |
| **파일** | 파일 시스템 마운트 (NFS/SMB) | NAS (공유 폴더) | 여러 서버가 동시 접근하는 공유 데이터 |
| **객체** | HTTP API (키-값) | — | 이미지, 백업, 데이터 레이크 |

### 왜 블록/파일 스토리지가 필요한가

스토리지 유형은 워크로드가 요구하는 접근 방식에 맞춰 선택합니다. 관리형 VM의 부팅 디스크, DB 데이터 파일, 공유 파일은 서로 다른 인터페이스를 요구할 수 있습니다.

| 용도 | 왜 블록/파일인가 | 객체로 대체 불가한 이유 |
| --- | --- | --- |
| OS 부팅 디스크 | VM에 부팅용 블록 디스크 연결 | 객체 API는 VM 부팅 디스크 인터페이스를 제공하지 않음 |
| DB 데이터 파일 | 엔진이 요구하는 지연 시간과 디스크·파일 인터페이스 제공 | 객체 API는 일반적인 블록 단위 갱신이나 파일 시스템 동작과 다름 |
| 컨테이너 Persistent Volume | 워크로드에 필요한 블록·파일 액세스 모드 제공 | 객체 API만으로 블록 디바이스나 파일 시스템의 동작을 제공하지 않음 |
| 공유 설정/미디어 (다수 서버 동시 접근) | NFS/SMB로 공유 파일에 접근 | 객체 API의 동시 갱신 방식은 공유 파일 잠금과 다름 |
| HPC 스크래치 (대규모 병렬 I/O) | Lustre 등 병렬 파일 시스템 | 공유 파일 접근과 병렬 I/O에 필요한 파일 시스템 동작을 고려 |

:::note
온프레미스에서는 SAN을 FC/iSCSI로 연결하거나 서버에 직접 디스크를 장착합니다. 클라우드에서는 API로 볼륨을 생성하고 연결합니다. 관리형 파일 스토리지는 제품에 따라 용량을 자동 확장하거나 크기를 직접 지정합니다.
:::

## 블록 스토리지

클라우드에서는 VM에 가상 디스크를 연결합니다. 여러 인스턴스에서 동일 볼륨을 사용하려면 볼륨 유형의 공유 모드와 파일 시스템의 동시 접근 지원을 확인해야 합니다.

:::caution
스토리지 I/O와 앱 트래픽이 네트워크 대역폭을 공유하는지는 인스턴스 유형에 따라 다릅니다. 고성능 DB에서는 볼륨과 인스턴스 양쪽의 IOPS·처리량 한도를 확인하세요.
:::

### 제품 비교

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | Amazon EBS (Elastic Block Store) | 범용·프로비저닝 IOPS SSD, Adaptive Volumes, HDD |
| Azure | Managed Disks | Premium SSD v2, Ultra Disk |
| Google Cloud | Persistent Disk / Hyperdisk | Hyperdisk는 유형별로 프로비저닝 성능 조정 가능 |
| OCI | OCI Block Volume | Lower Cost / Balanced / Higher Performance / Ultra High Performance |

### 볼륨 타입별 사용 사례

| 용도 | AWS EBS | Azure Managed Disks | Google Cloud |
| --- | --- | --- | --- |
| 범용 (웹 서버, 개발) | gp3 / gp3a | Premium SSD | Hyperdisk Balanced 또는 pd-balanced |
| 고성능 DB (저지연 필수) | io2 Block Express / io2a | Premium SSD v2 / Ultra Disk | Hyperdisk Extreme |
| 빅데이터, 로그 (순차 I/O) | st1 | Standard HDD | Hyperdisk Throughput 또는 pd-standard |
| 드물게 접근하는 블록 데이터 | sc1 | — | — |

스냅샷을 통한 백업과 복구에 대해서는 [백업과 복구](../../storage/backup/)에서 다룹니다.

### 주의: 가용영역 종속

영역형 블록 볼륨은 보통 같은 가용영역(AZ)에 있는 인스턴스에 연결합니다. 지원되는 영역 중복 옵션은 볼륨을 다른 영역에서 사용할 수 있도록 복제합니다.

| 벤더 | 기본 동작 | AZ 장애 대응 옵션 |
| --- | --- | --- |
| AWS | 단일 AZ EBS 볼륨은 해당 AZ에 연결 | 스냅샷으로 다른 AZ에 복원. EBS Multi-AZ(gp3/io2)는 두 AZ에 동기 복제하며 사용자가 장애 조치를 시작 |
| Azure | 영역형 LRS 디스크는 해당 영역에 연결 | Premium SSD 및 Standard SSD의 ZRS는 3개 AZ에 동기 복제 |
| Google Cloud | 영역형 Persistent Disk는 해당 영역에 연결 | Regional Persistent Disk 또는 Hyperdisk Balanced High Availability로 두 영역에 동기 복제 |
| OCI | Block Volume은 단일 AD에 종속 | Block Volume 복제(Cross-AD)로 다른 AD에 비동기 복제(다중 AD 상용 리전) |

가용영역 장애 시 목표 복구 시간에 맞춰 스냅샷 복원 또는 복제 볼륨 장애 조치를 설계하고 테스트하세요.

### 운영 시 알아둘 점

- **볼륨 크기 변경** — 지원되는 구성에서는 온라인 확장이 가능합니다. 볼륨 자체를 축소하는 대신 작은 볼륨을 만들어 데이터를 옮깁니다.
- **스냅샷 복구** — 다른 AZ에서 볼륨을 복원하거나 지원되는 경우 스냅샷을 다른 리전으로 복사해 복구에 사용할 수 있습니다.
- **머신 이미지** — AWS AMI, Azure VM Image, Google Cloud Machine Image를 활용해 서버를 재구성할 수 있습니다. 이미지에 포함되는 디스크와 설정은 서비스별로 확인하세요.
- **성능 변경** — AWS gp3 및 지원되는 Google Cloud Hyperdisk 유형은 볼륨을 분리하지 않고 프로비저닝 성능을 조정할 수 있습니다.
- **EBS Adaptive Volumes·TRIM** — Adaptive Volumes(gp3a/io2a)의 저장 용량 요금은 실제 저장 데이터 기준입니다. TRIM은 Adaptive Volumes에서 기본 활성화되며 Multi-AZ 볼륨에서는 지원되지 않습니다.

## 파일 스토리지

관리형 파일 스토리지에서는 여러 서버가 NFS 또는 SMB 등으로 같은 파일 시스템에 접근할 수 있습니다. 이전 시 클라이언트의 프로토콜, 권한과 파일 잠금 동작이 맞는지 확인하세요.

### 제품 비교

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | EFS (Elastic File System) | NFS. 서버리스 — 용량 자동 확장, Lambda/컨테이너에서도 마운트 가능 |
| AWS | FSx | Windows(SMB), Lustre(HPC), NetApp, OpenZFS를 관리형으로 제공 |
| Azure | Azure Files | SMB/NFS 공유. Azure File Sync는 Windows 파일 서버와 SMB 공유를 동기화 |
| Google Cloud | Filestore | NFS. Zonal, Regional, Multishares for GKE (Enterprise) |
| OCI | OCI File Storage | NFSv3. 스냅샷, 복제 지원 |

### 안티패턴: 배포 원본으로 사용하지 마세요

:::caution
정적 콘텐츠 배포는 객체 스토리지와 CDN을, 애플리케이션 배포는 컨테이너 이미지를 우선 검토하세요. 공유 파일 시스템이 필요하면 용량, 처리량, 요청량을 기준으로 비용을 비교합니다.
:::

## 핵심 차이점

**AWS** — EBS는 Multi-AZ Volumes와 Adaptive Volumes를 제공합니다. FSx는 Windows File Server, Lustre, NetApp ONTAP, OpenZFS를 지원하며 EFS는 용량을 자동 확장합니다.

**Azure** — Premium SSD v2와 Ultra Disk는 VM 복원 지점의 Instant Access(GA)로 백그라운드 복사 중에도 복원을 시작할 수 있습니다. Managed Disk 스냅샷의 불변 정책은 Public Preview이며 보존 기간은 최대 90일입니다. Azure Files는 SMB 또는 NFS 공유를 제공하며 Azure NetApp Files는 이중 프로토콜 볼륨을 지원합니다.

**Google Cloud** — Filestore의 Zonal, Regional, 단일 공유 Enterprise는 리전 간 비동기 복제를 지원합니다. NetApp Volumes는 SMB와 NFS의 이중 프로토콜 볼륨을 지원합니다.

**OCI** — Block Volumes는 온라인 크기 변경과 성능 티어 변경을 지원하며, File Storage는 NFSv3 기반으로 스냅샷과 크로스 AD 복제를 제공합니다.

## 언제 무엇을 선택할 것인가

| 이럴 때 | 이것을 선택 |
| --- | --- |
| 고성능 DB용 저지연 블록 스토리지가 필요할 때 | EBS io2a/io2, Azure Ultra Disk, Hyperdisk Extreme 또는 OCI Ultra High Performance |
| 블록 스토리지 IOPS를 운영 중 동적으로 변경하고 싶을 때 | AWS EBS gp3 또는 Google Cloud Hyperdisk Balanced |
| AZ 장애에도 블록 디스크 데이터가 유지되어야 할 때 | EBS Multi-AZ, Azure ZRS, Hyperdisk Balanced High Availability 또는 Regional Persistent Disk |
| 여러 서버가 동시에 파일을 공유해야 할 때 (NFS) | AWS EFS 또는 Google Cloud Filestore |
| 같은 데이터를 SMB와 NFS로 공유할 때 | Azure NetApp Files, FSx for NetApp ONTAP 또는 Google Cloud NetApp Volumes의 이중 프로토콜 볼륨 |
| 온프레미스 파일 서버를 클라우드와 동기화할 때 | Azure File Sync |
| HPC용 고성능 파일 시스템이 필요할 때 | FSx for Lustre, Azure Managed Lustre, Google Cloud Managed Lustre 또는 OCI File Storage with Lustre |

## 통합 백업 관리

스냅샷은 개별 볼륨 단위이지만, 여러 서비스(VM, 블록, 파일, DB 등)의 백업을 하나의 정책으로 관리할 수 있는 통합 백업 서비스도 제공됩니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | AWS Backup | EBS, EFS, RDS, DynamoDB, S3 등. 리소스별 리전 간·계정 간 백업 복사 |
| Azure | Azure Backup | VM, Files, VM의 SQL Server는 Recovery Services vault. Disks, Blob은 Backup vault에서 관리 |
| Google Cloud | Backup and DR Service | Compute Engine, Cloud SQL, AlloyDB, Filestore 등. GKE는 별도 Backup for GKE |
| OCI | Block Volume 백업 / Autonomous Recovery Service | 블록·부트 볼륨은 Block Volume, Oracle DB는 Recovery Service에서 보호 |

:::note
백업 주기 설계, 3-2-1 규칙, 랜섬웨어 대비, DR과의 관계 등 상세는 [백업과 복구](../../storage/backup/)를 참고하세요.
:::

## 자주 하는 실수

- **정적 웹 콘텐츠에 파일 스토리지 사용** — 객체 스토리지와 CDN을 검토하세요.
- **볼륨 크기를 과도하게 크게 프로비저닝** — 축소가 불가능하므로 나중에 줄일 수 없음. 필요한 만큼만 할당하고 온라인 확장 활용
- **영역형 블록 스토리지의 AZ 제약을 간과** — 볼륨 연결 범위와 다른 영역에서 복원하거나 장애 조치하는 절차를 확인하세요.

## 체크리스트

- [ ] 워크로드 특성(DB, 공유 파일, HPC)에 맞는 스토리지 유형(블록/파일/객체)을 선택했는가
- [ ] 블록 볼륨의 AZ 종속성을 고려하여 스냅샷 기반 복구 또는 리전 복제를 구성했는가
- [ ] 파일 스토리지는 여러 서버의 동시 접근이 필요한 경우에만 사용하고, 정적 콘텐츠는 객체 스토리지 + CDN을 사용하는가

## 참고하기

### AWS

- [Amazon EBS 문서](https://docs.aws.amazon.com/ko_kr/ebs/)
- [EBS 볼륨 타입](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/ebs-volume-types.html)
- [EBS 스냅샷](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/EBSSnapshots.html)
- [Amazon EFS 문서](https://docs.aws.amazon.com/ko_kr/efs/)
- [Amazon FSx 문서](https://docs.aws.amazon.com/ko_kr/fsx/)
- [AMI(Amazon Machine Image)](https://docs.aws.amazon.com/ko_kr/AWSEC2/latest/UserGuide/AMIs.html)

### Azure

- [Azure Managed Disks 문서](https://learn.microsoft.com/ko-kr/azure/virtual-machines/managed-disks-overview)
- [디스크 유형 비교](https://learn.microsoft.com/ko-kr/azure/virtual-machines/disks-types)
- [ZRS(영역 중복 스토리지) 디스크](https://learn.microsoft.com/ko-kr/azure/virtual-machines/disks-redundancy#zone-redundant-storage-for-managed-disks)
- [Azure Files 문서](https://learn.microsoft.com/ko-kr/azure/storage/files/)
- [Azure File Sync](https://learn.microsoft.com/ko-kr/azure/storage/file-sync/)

### Google Cloud

- [Persistent Disk 문서](https://docs.cloud.google.com/compute/docs/disks)
- [Hyperdisk 문서](https://docs.cloud.google.com/compute/docs/disks/hyperdisks)
- [Regional Persistent Disk](https://docs.cloud.google.com/compute/docs/disks/regional-persistent-disk)
- [Filestore 문서](https://docs.cloud.google.com/filestore/docs)
- [Machine Image](https://docs.cloud.google.com/compute/docs/machine-images)

### OCI

- [OCI Block Volumes 문서](https://docs.oracle.com/en-us/iaas/Content/Block/home.htm)
- [OCI Block Volume Replication](https://docs.oracle.com/iaas/Content/Block/Concepts/volumereplication.htm)
- [OCI File Storage 문서](https://docs.oracle.com/en-us/iaas/Content/File/home.htm)
