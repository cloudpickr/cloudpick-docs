---
title: "스토리지 마이그레이션"
description: "대용량 데이터를 클라우드로 이전하는 온라인/오프라인 전송 방법과 도구를 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

온프레미스나 다른 클라우드에 있는 대용량 데이터를 클라우드로 이전하는 작업입니다. 단순히 `aws s3 cp`로 올리면 될 것 같지만, 수 TB–수 PB 규모에서는 네트워크 대역폭, 비용, 시간 모두가 큰 제약이 됩니다.

### 마이그레이션 유형

| 유형 | 설명 | 대상 |
| --- | --- | --- |
| **온라인 전송** | 네트워크를 통해 데이터 전송 | 수 GB–수 TB, 빠른 네트워크 환경 |
| **오프라인 전송** | 물리 장치에 데이터를 담아 배송 | 수십 TB–수 PB, 제한적 네트워크 환경 |
| **하이브리드 복제** | 초기 오프라인 + 이후 온라인 증분 | 대용량 + 지속 업데이트 필요 |
| **파일 게이트웨이** | 온프레미스 캐시 + 클라우드 저장소 | 점진적 전환, 접근 지연 허용 |

## 전송 방법 선택 기준

전송 시간의 이론값은 데이터 크기(십진 단위)를 링크 속도로 나누어 계산합니다.

| 데이터 크기 | 1Gbps 네트워크 | 10Gbps 네트워크 | 권장 방법 |
| --- | --- | --- | --- |
| 100GB | 약 13분 | 약 1.3분 | 온라인 (일반 전송) |
| 1TB | 약 2.2시간 | 약 13분 | 온라인 (DataSync, Storage Transfer Service) |
| 10TB | 약 22시간 | 약 2.2시간 | 온라인 + 전용 연결 (Direct Connect, ExpressRoute) |
| 100TB | 약 9.3일 | 약 22시간 | 온라인과 장치 운송 (예: Data Box) 비교 |
| 1PB | 약 93일 | 약 9.3일 | 복수 장치 운송 또는 고속 전용 연결 검토 |

> 위 시간은 링크를 최대 속도로 계속 사용하는 경우의 계산값입니다.

:::caution
실측 처리량으로 전송 시간을 추정하고 재시도와 검증에 필요한 시간을 따로 반영하세요.
:::

## 비용 고려사항

스토리지 마이그레이션은 전송 방법 선택이 비용에 큰 영향을 줍니다.

| 항목 | 온라인 전송 | 오프라인 전송 |
| --- | --- | --- |
| **이그레스 비용 (반출 시)** | 출발지의 전송 요금 확인 | 반출 서비스 요금 및 운송비 확인 |
| **수집 비용** | 전송 서비스와 쓰기 요청 요금 확인 | 가져오기 서비스와 쓰기 요청 요금 확인 |
| **저장 비용** | 대상 스토리지 요금 확인 | 대상 스토리지 요금 확인 |
| **장비 임대비** | 전송 에이전트와 전용 회선 비용 확인 | 장비 임대 및 추가 사용료 확인 |
| **전송 시간** | 실측 네트워크 처리량으로 산정 | 배송·반송·데이터 적재 시간 포함 |
| **인력 비용** | 자동화 가능 | 장비 수령/반송 처리 필요 |

> 최신 요금은 각 벤더의 공식 가격표를 확인하세요.

:::note
일회성 이전은 실측 처리량 기준 온라인 전송 시간과 장치 운송 일정을 비교하세요. 지속적인 동기화에는 온라인 전송을 검토하세요.
:::

## 온라인 전송 서비스

### 대용량 파일 전송

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | [DataSync](https://aws.amazon.com/datasync/) | NFS/SMB/S3 간 온라인 전송. 증분 전송 지원 |
| AWS | [Storage Gateway](https://aws.amazon.com/storagegateway/) | 온프레미스 캐시 + S3 백엔드 |
| Azure | [AzCopy](https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10) | CLI 기반 고성능 Blob 전송 |
| Azure | [Azure File Sync](https://learn.microsoft.com/azure/storage/file-sync/) | 온프레미스 Windows 파일 서버와 Azure Files 동기화 |
| Google Cloud | [Storage Transfer Service](https://cloud.google.com/storage-transfer-service) | S3/Azure Blob/HTTP에서 Cloud Storage로 전송 |
| Google Cloud | [gcloud storage](https://docs.cloud.google.com/storage/docs/gsutil-transition-to-gcloud) | Cloud Storage 전송에 권장되는 CLI |
| OCI | [OCI CLI Object Storage sync](https://docs.oracle.com/en-us/iaas/tools/oci-cli/latest/oci_cli_docs/cmdref/os/object/sync.html) | 로컬 파일 시스템과 Object Storage 간 동기화 |
| OCI | [rclone](https://docs.oracle.com/en-us/iaas/Content/Object/data-migration.htm) | Object Storage로 데이터 이전 |

### 객체 스토리지 간 복제

재해 복구를 위해 동일한 클라우드의 버킷 간 복제 또는 다중 리전 버킷의 자동 이중화를 사용할 수 있습니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | S3 Cross-Region Replication (CRR) | 같은 계정/다른 계정 모두 지원 |
| AWS | S3 Replication Time Control (RTC) | 리전 쌍별 월간 99.9%를 15분 이내 복제하는 SLA |
| Azure | Blob Object Replication | 계정 간 비동기 복제 |
| Google Cloud | Cloud Storage Dual-region / Multi-region | 버킷 위치 유형에 따라 여러 리전에 자동 복제 |
| OCI | Object Storage Replication | 정책으로 대상 리전과 버킷을 지정하는 비동기 복제 |

## 오프라인 전송 서비스

네트워크로 전송이 비현실적일 만큼 데이터가 크거나, 네트워크 환경이 제한적일 때 사용합니다.

| 벤더 | 제품 | 용량 | 특징 |
| --- | --- | --- | --- |
| AWS | Snowball Edge | 모델별 상이 | 기존 고객만 이용 가능 |
| AWS | [Data Transfer Terminal](https://aws.amazon.com/data-transfer-terminal/) | 고객 장치에 따라 상이 | 시설에 장치를 지참해 고속 회선으로 업로드 |
| Azure | [Data Box Disk](https://azure.microsoft.com/products/databox/) | 약 35 TB | SSD 기반 소용량 |
| Azure | [Data Box Next-gen](https://learn.microsoft.com/azure/databox/data-box-overview) | 120 TB 또는 525 TB (가용) | 차세대 장비 |
| Azure | Data Box Heavy | — | 서비스 종료로 신규 주문 불가 |
| Google Cloud | [Transfer Appliance](https://docs.cloud.google.com/transfer-appliance/docs/4.0/overview) | TA40: 약 40 TB, TA300 V2: 약 300 TB | 배송형 장비 |
| OCI | [Data Transfer Appliance](https://docs.oracle.com/en-us/iaas/releasenotes/datatransfer/eol.htm) | — | 기존 고객만 이용 가능 |
| OCI | Data Transfer Disk | — | 기존 고객만 이용 가능 |

> 위 수치는 예시이며 리전/시점에 따라 달라집니다. 최신 가격은 각 벤더 공식 가격표를 확인하세요.

### 오프라인 전송 단계

1. 배송형 서비스의 콘솔에서 장치를 주문
2. 벤더가 장치를 배송
3. 온프레미스에서 데이터를 장치에 복사
4. 장치를 벤더에게 반송
5. 벤더가 데이터센터에서 클라우드 스토리지로 업로드
6. 검증 후 장치의 데이터는 안전하게 삭제

배송형 장비를 사용할 때는 장비 수급, 배송·반송, 데이터 적재 일정을 함께 확인하세요.

## 하이브리드 캐시/게이트웨이

온프레미스 애플리케이션에 클라우드 스토리지 접근을 제공하는 방식입니다. 필요한 파일 프로토콜과 동작이 지원되는지 확인하세요.

| 벤더 | 제품 | 제공 형태 |
| --- | --- | --- |
| AWS | [Storage Gateway](https://aws.amazon.com/storagegateway/) | File/Volume/Tape Gateway |
| Azure | [Azure File Sync](https://learn.microsoft.com/azure/storage/file-sync/) | 파일 서버 확장 |
| Google Cloud | [Cloud Storage FUSE](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview) | 파일 시스템처럼 마운트 |
| OCI | [Storage Gateway](https://docs.oracle.com/en-us/iaas/releasenotes/changes/d67506ea-eb9b-4eeb-8c2b-e05e2dea70a4/index.htm) | 기존 고객만 이용 가능 |

## 검증과 무결성

대용량 데이터 전송 후에는 무결성 검증이 필수입니다.

- **체크섬 검증** — 각 파일의 MD5/SHA256 해시를 비교
- **파일 수/크기 비교** — 원본과 대상의 메타데이터 일치 확인
- **샘플링 테스트** — 무작위 파일을 다운로드하여 실제 열람 가능 확인
- **권한 유지 확인** — 소유자, 읽기/쓰기 권한, ACL 보존 여부

전송 도구가 자동으로 검증하는 범위를 확인하고, 중요 데이터는 별도로 검증하세요.

## 자주 하는 실수

- **네트워크 전송 시간을 과소 추정** — 실측 처리량으로 산정하고 재시도 및 검증 시간을 반영하세요.
- **전송 후 무결성 검증을 생략** — 체크섬 비교 없이 파일 수만 확인하여 손상된 파일을 뒤늦게 발견
- **이그레스 비용을 사전에 산정하지 않음** — 수십 TB 온라인 전송 시 이그레스 비용이 오프라인 장비 임대비보다 비쌀 수 있음

## 체크리스트

- [ ] 데이터 크기와 네트워크 속도를 기반으로 온라인/오프라인 전송 방법을 선택했는가
- [ ] 전송 완료 후 체크섬(MD5/SHA256) 기반 무결성 검증을 수행하는가
- [ ] 이그레스 비용과 장비 임대비를 비교하여 비용 최적 방법을 선택했는가

## 참고하기

### AWS

- [AWS Cloud Data Migration](https://aws.amazon.com/cloud-data-migration/)
- [AWS DataSync 문서](https://docs.aws.amazon.com/datasync/)
- [AWS Snow Family 문서](https://docs.aws.amazon.com/snowball/)
- [AWS Storage Gateway 문서](https://docs.aws.amazon.com/storagegateway/)

### Azure

- [Azure Storage migration overview](https://learn.microsoft.com/azure/storage/common/storage-migration-overview)
- [AzCopy 문서](https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10)
- [Azure Data Box 문서](https://learn.microsoft.com/azure/databox/)
- [Azure File Sync 문서](https://learn.microsoft.com/azure/storage/file-sync/)

### Google Cloud

- [Storage Transfer Service 문서](https://cloud.google.com/storage-transfer/docs)
- [Transfer Appliance 문서](https://cloud.google.com/transfer-appliance/docs)
- [Cloud Storage FUSE 문서](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview)

### OCI

- [OCI Data Transfer 서비스 종료 공지](https://docs.oracle.com/en-us/iaas/releasenotes/datatransfer/eol.htm)
- [OCI Storage Gateway 서비스 종료 공지](https://docs.oracle.com/en-us/iaas/releasenotes/changes/d67506ea-eb9b-4eeb-8c2b-e05e2dea70a4/index.htm)
- [OCI Object Storage Replication](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingreplication.htm)
