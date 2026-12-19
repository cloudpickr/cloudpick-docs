---
title: "블록·파일 스토리지"
description: "블록/파일 스토리지 차이, 볼륨 타입, AZ 종속성, 안티패턴을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 9월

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

블록 스토리지 볼륨은 생성된 가용영역(AZ)에 종속됩니다. 다른 AZ의 인스턴스에는 연결할 수 없습니다. 이는 각 벤더 모두 동일합니다.

| 벤더 | 기본 동작 | AZ 장애 대응 옵션 |
| --- | --- | --- |
| AWS | EBS는 기본적으로 단일 AZ에 종속 | 스냅샷으로 다른 AZ에 복원. Multi-AZ Volumes(gp3/io2, 2개 AZ 동기 복제)로 AZ 장애에도 볼륨 유지 가능 |
| Azure | Managed Disk는 단일 Zone에 종속 | ZRS(Zone-Redundant Storage) 옵션으로 3개 AZ에 동기 복제. 디스크 스냅샷 불변 정책(Public Preview, 삭제 방지 최대 90일) |
| Google Cloud | Persistent Disk는 단일 Zone에 종속 | Regional Persistent Disk로 2개 Zone에 동기 복제 |
| OCI | Block Volume은 단일 AD에 종속 | Block Volume 복제(Cross-AD)로 다른 AD에 비동기 복제(다중 AD 상용 리전) |

멀티 AZ 고가용성이 필요한 경우, 스냅샷 기반 복구 또는 벤더별 복제 옵션을 활용해야 합니다.

### 운영 시 알아둘 점

- **확장은 되지만 축소는 안 됨** — 볼륨 크기를 늘리는 것은 온라인으로 가능하지만, 줄이는 것은 지원되지 않습니다. 축소가 필요하면 작은 볼륨을 새로 만들어 데이터를 복사해야 합니다.
- **스냅샷 = 백업 + 복제** — 스냅샷을 다른 AZ나 리전에 복사하여 DR용으로 활용할 수 있습니다.
- **머신 이미지** — OS + 디스크 전체를 이미지로 저장하여 동일한 서버를 빠르게 복제할 수 있습니다 (AWS AMI, Azure VM Image, Google Cloud Machine Image).
- **성능 변경** — AWS gp3와 Google Cloud Hyperdisk는 볼륨을 분리하지 않고도 IOPS/처리량을 동적으로 변경할 수 있습니다.
- **EBS Adaptive Volumes·TRIM** — Adaptive Volumes(gp3a/io2a)는 프로비저닝 크기가 아니라 실제 사용 저장량으로 과금하며, TRIM은 모든 EBS 볼륨 유형에서 지원합니다(Adaptive는 기본 활성, 그 외는 옵트인).

## 파일 스토리지

온프레미스의 NAS에 해당합니다. 여러 서버가 동시에 같은 파일 시스템에 접근할 수 있으며, NFS(Linux) 또는 SMB(Windows) 프로토콜로 마운트합니다. 기존 애플리케이션이 파일 경로(`/data/file.txt`)로 접근하는 방식을 그대로 사용할 수 있어, 코드 수정 없이 클라우드로 이전할 수 있습니다.

### 제품 비교

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | EFS (Elastic File System) | NFS. 서버리스 — 용량 자동 확장, Lambda/컨테이너에서도 마운트 가능 |
| AWS | FSx | Windows(SMB), Lustre(HPC), NetApp, OpenZFS를 관리형으로 제공 |
| Azure | Azure Files | SMB/NFS 모두 지원. Azure File Sync로 온프레미스 연동 |
| Google Cloud | Filestore | NFS 기반. Basic/Enterprise 티어 |
| OCI | OCI File Storage | NFSv3. 스냅샷, 복제 지원 |

### 안티패턴: 배포 원본으로 사용하지 마세요

:::caution
온프레미스에서 NAS를 웹 서버 배포 원본으로 쓰는 패턴을 클라우드에 그대로 가져오면, 파일 스토리지가 객체 스토리지보다 5–10배 비싸기 때문에 비용이 급증합니다. 클라우드에서는 컨테이너 이미지나 객체 스토리지 + CDN을 사용하고, 파일 스토리지는 여러 서버가 동시에 읽고 쓰는 공유 데이터에만 사용하세요.
:::

## 핵심 차이점

**AWS** — EBS 볼륨 타입이 가장 세분화되어 있고, Multi-AZ Volumes와 Adaptive Volumes(사용량 기반 과금)를 제공합니다. FSx로 Windows/Lustre/NetApp/OpenZFS 4종의 파일 시스템을 관리형으로 제공합니다. EFS는 서버리스로 용량 관리가 불필요합니다.

**Azure** — Azure Files가 SMB와 NFS를 모두 지원하여 Windows/Linux 혼합 환경에 유리합니다. File Sync로 온프레미스 파일 서버를 클라우드와 동기화할 수 있습니다. Managed Disk 스냅샷에는 삭제 방지를 위한 불변 정책(Public Preview, 최대 90일)을 적용할 수 있습니다.

**Google Cloud** — Hyperdisk로 블록 스토리지 성능을 프로비저닝 후에도 동적으로 조절할 수 있습니다. Filestore는 Enterprise 티어에서 리전 간 복제를 지원합니다.

**OCI** — Block Volumes는 온라인 크기 변경과 성능 티어 변경을 지원하며, File Storage는 NFSv3 기반으로 스냅샷과 크로스 AD 복제를 제공합니다.

## 언제 무엇을 선택할 것인가

| 이럴 때 | 이것을 선택 |
| --- | --- |
| 고성능 DB용 저지연 블록 스토리지가 필요할 때 | AWS EBS io2 Block Express 또는 Azure Ultra Disk |
| 블록 스토리지 IOPS를 운영 중 동적으로 변경하고 싶을 때 | AWS EBS gp3 또는 Google Cloud Hyperdisk |
| AZ 장애에도 블록 디스크가 유지되어야 할 때 | AWS EBS Multi-AZ Volumes(gp3/io2), Azure ZRS Disk 또는 Google Cloud Regional Persistent Disk |
| 여러 서버가 동시에 파일을 공유해야 할 때 (NFS) | AWS EFS 또는 Google Cloud Filestore |
| Windows SMB + Linux NFS 혼합 환경일 때 | Azure Files |
| 온프레미스 파일 서버를 클라우드와 동기화할 때 | Azure File Sync |
| HPC용 고성능 파일 시스템이 필요할 때 | AWS FSx for Lustre |

## 통합 백업 관리

스냅샷은 개별 볼륨 단위이지만, 여러 서비스(VM, 블록, 파일, DB 등)의 백업을 하나의 정책으로 관리할 수 있는 통합 백업 서비스도 제공됩니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | AWS Backup | EBS, EFS, RDS, DynamoDB, S3 등 통합 관리. 크로스 리전/크로스 계정 백업 |
| Azure | Azure Backup | VM, Disks, Files, SQL, Blob 등 통합. Recovery Services Vault |
| Google Cloud | Backup and DR Service | Compute Engine, GKE, Cloud SQL 등 통합 |
| OCI | OCI Backup | Block Volume, Boot Volume, DB 백업 통합 관리 |

:::note
백업 주기 설계, 3-2-1 규칙, 랜섬웨어 대비, DR과의 관계 등 상세는 [백업과 복구](../../storage/backup/)를 참고하세요.
:::

## 자주 하는 실수

- **파일 스토리지를 웹 서버 배포 원본으로 사용** — 온프레미스 NAS 패턴을 그대로 가져와 객체 스토리지 대비 5–10배 비용 발생
- **볼륨 크기를 과도하게 크게 프로비저닝** — 축소가 불가능하므로 나중에 줄일 수 없음. 필요한 만큼만 할당하고 온라인 확장 활용
- **블록 스토리지의 AZ 종속성을 간과** — 다른 AZ의 인스턴스에 볼륨을 연결할 수 없어 AZ 장애 시 복구가 지연됨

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

- [Persistent Disk 문서](https://cloud.google.com/compute/docs/disks)
- [Hyperdisk 문서](https://cloud.google.com/compute/docs/disks/hyperdisks)
- [Regional Persistent Disk](https://cloud.google.com/compute/docs/disks/regional-persistent-disk)
- [Filestore 문서](https://cloud.google.com/filestore/docs)
- [Machine Image](https://cloud.google.com/compute/docs/machine-images)

### OCI

- [OCI Block Volumes 문서](https://docs.oracle.com/en-us/iaas/Content/Block/home.htm)
- [OCI Block Volume Replication](https://docs.oracle.com/iaas/Content/Block/Concepts/volumereplication.htm)
- [OCI File Storage 문서](https://docs.oracle.com/en-us/iaas/Content/File/home.htm)
