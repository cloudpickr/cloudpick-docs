---
title: "백업과 복구"
description: "통합 백업 서비스, RPO/RTO 트레이드오프, 3-2-1 규칙, 랜섬웨어 대비를 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

온프레미스에서는 백업 소프트웨어와 테이프 라이브러리 또는 별도 스토리지로 백업과 보존 정책을 운영할 수 있습니다.

클라우드의 **통합 백업 서비스** 는 지원되는 VM, 블록 스토리지, 파일, 데이터베이스의 스케줄과 보존 기간을 중앙에서 관리합니다. 복구 위치와 리전 간 백업 복사 지원 여부는 워크로드마다 다릅니다.

## 제품 비교

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | AWS Backup | EBS, EFS, RDS, DynamoDB, S3 등. 리소스별 리전 간·계정 간 백업 복사. Cohesity 기술 기반 하이브리드 백업 |
| Azure | Azure Backup | Recovery Services vault(VM, Files, VM의 SQL Server), Backup vault(Disks, Blob, AKS 등) |
| Google Cloud | Backup and DR Service | Compute Engine, Cloud SQL, AlloyDB, Filestore 등. GKE는 별도 서비스인 Backup for GKE 사용 |
| OCI | Block Volume 백업 / Autonomous Recovery Service | 볼륨은 Block Volume에서 정책 기반으로 보호. Oracle DB는 Recovery Service로 보호 |

### 개별 서비스 백업

통합 서비스 외에도 개별 서비스의 스냅샷, 이미지, 자동 백업 등을 활용할 수 있습니다. 객체 버전 관리와 복제는 백업 설계에 활용할 수 있는 별도 기능입니다.

| 대상 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **블록 디스크** | EBS 스냅샷 | Managed Disk 스냅샷 | Persistent Disk 스냅샷 | Block Volume 백업 |
| **VM 복구** | AMI | VM Restore Point. [Instant Access](https://learn.microsoft.com/azure/virtual-machines/virtual-machines-create-restore-points#instant-access)(GA)로 애플리케이션 일관성 복원 지점에서 Premium SSD v2·Ultra Disk 데이터 디스크의 복원을 백그라운드 복사 완료 전에 시작 가능 | Machine Image | 부트 볼륨 백업, 데이터 볼륨은 별도 보호 |
| **관리형 DB** | RDS 자동 백업 + 스냅샷 | Azure SQL Database 자동 백업 | Cloud SQL 자동 백업 | Base Database Service 자동 백업 |
| **객체 스토리지** | S3 버전 관리 + Replication | Blob 버전 관리 + Replication | Object Versioning | 원본 버전 관리, 복제는 이전 버전 미포함 |

## 핵심 차이점

**AWS Backup** — 지원되는 리소스의 복구 지점을 별도 계정에 복사할 수 있습니다. Backup Vault Lock의 Compliance 모드는 유예 기간이 지나 잠기면 보존 기간 중 삭제를 방지합니다. Cohesity 기반 어플라이언스로 지원되는 온프레미스·자체 관리 리소스를 보호할 수 있으며, Vault Lock은 클라우드 자격 증명 모음에 복사한 복구 지점에 적용됩니다.

**Azure Backup** — 워크로드에 따라 Recovery Services vault 또는 Backup vault를 사용합니다. Azure Site Recovery는 별도로 복제와 장애 조치를 담당합니다. Azure VM은 같은 테넌트와 리전의 다른 구독에 있는 Recovery Services vault에도 백업할 수 있습니다(GA). Confidential VM은 이 구독 간 백업에서 제외됩니다. [지원 범위](https://learn.microsoft.com/azure/backup/backup-support-matrix-iaas) 기존 백업 데이터는 자격 증명 모음 간에 이동할 수 없습니다. [Azure Backup 지원 매트릭스](https://learn.microsoft.com/azure/backup/backup-support-matrix)

**Google Cloud Backup and DR** — 지원되는 워크로드는 백업 계획으로 관리합니다. 중앙 관리 프로젝트의 백업 계획을 여러 서비스 프로젝트의 리소스에 적용할 수 있습니다.

**OCI** — Block Volume에서 블록·부트 볼륨을 정책 기반으로 백업하고 백업을 다른 리전으로 복사할 수 있습니다. Base Database Service는 관리형 자동 백업의 대상으로 Autonomous Recovery Service를 사용할 수 있습니다.

## 백업 주기와 비용

백업 간격은 목표 복구 시점과 데이터 변경량을 고려해 정합니다. 저장 용량, 전송량, 복원 요청 등 비용 요인도 확인합니다.

| 전략 | 주기 | 주요 비용 요인 | 적합한 워크로드 예시 |
| --- | --- | --- | --- |
| 일 1회 스냅샷 | 24시간 | 저장량·보존 기간 | 개발/테스트 환경 |
| 시간별 스냅샷 | 1시간 | 변경 블록 저장량·보존 기간 | 일반 업무 시스템 |
| 동기 복제 (백업 보완) | 연속 | 복제 대상 인프라·전송량 | 낮은 RPO가 필요한 시스템 |
| 아카이브 백업 | 보존 정책에 따라 결정 | 장기 저장·복원 비용 | 장기 보관 데이터 |

:::note
백업 주기는 목표 복구 시점(RPO)으로부터 도출됩니다. RPO/RTO와 비즈니스 얼라인먼트에 대해서는 [재해복구](../../governance/dr/)에서 자세히 다룹니다.
:::

## 백업 유형

데이터 양과 복원 시간의 트레이드오프에 따라 백업 방식을 선택합니다.

| 유형 | 설명 | 장점 | 단점 |
| --- | --- | --- | --- |
| **Full Backup** | 전체 데이터를 매번 복사 | 단일 백업으로 완전 복원 가능 | 저장 공간과 시간 많이 소요 |
| **Incremental Backup** | 마지막 백업 이후 변경분만 저장 | 저장 공간/시간 절약 | 복원 시 Full + 모든 Incremental 필요 |
| **Differential Backup** | 마지막 Full 이후 변경분 저장 | 복원 시 Full + 최근 Differential 1개만 필요 | Incremental보다 공간 더 사용 |
| **Snapshot** | 특정 시점의 디스크 상태 기록 | 블록 단위 증분 저장 가능 | 저장 위치와 복원 옵션은 서비스별로 다름 |

예를 들어 EBS 스냅샷은 첫 스냅샷에 볼륨에 기록된 블록을 저장하고, 이후에는 변경된 블록을 증분 저장합니다. EBS는 각 스냅샷에서 해당 시점의 볼륨을 복원하는 데 필요한 블록을 관리합니다.

:::note
스냅샷을 같은 계정과 리전에만 두면 계정 침해나 리전 장애 때 복구에 필요한 사본에 접근하지 못할 수 있습니다. 관리 권한 분리와 다른 리전의 사본은 각각 다른 위험을 줄입니다.
:::

## 3-2-1 백업 규칙

복구 사본의 저장 매체와 위치를 분산하는 백업 원칙입니다.

- **3** 복사본: 원본 + 2개의 백업
- **2** 종류의 미디어: 서로 다른 저장 매체 또는 서비스
- **1**개는 오프사이트: 운영 환경과 지리적으로 분리된 위치에 보관 (예: 다른 리전)

클라우드 워크로드에 3-2-1을 적용하는 예:
- 원본: 프로덕션 계정의 EBS 볼륨에 저장한 데이터베이스
- 복사본 1: 같은 리전의 EBS 스냅샷
- 복사본 2: 데이터베이스 내보내기 파일을 오프라인 테이프에 기록하여 별도 시설에 보관

## 랜섬웨어 대비

백업도 랜섬웨어의 공격 대상이 될 수 있으므로 불변 사본과 관리 권한 분리를 고려합니다.

| 기능 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **불변 백업** | AWS Backup Vault Lock(Compliance), Logically air-gapped vault | 잠긴 Immutable vault | 최소 보존 기간을 강제하는 Backup vault | Block Volume Retention Lock(Compliance) |
| **중요 작업 보호** | Logically air-gapped vault의 복원 접근에 다자간 승인 | Resource Guard를 통한 다중 사용자 권한 부여 | 프로젝트 삭제 방지용 lien 해제에 PAM 다자간 승인 | Block Volume 삭제 방지(Governance) |
| **격리·복구 경계** | 별도 백업 계정으로 복사 | VM 구독 간 백업(동일 테넌트), 테넌트 간 복원(Preview, 자격 증명 모음에 저장된 복구 지점만) | 중앙 백업 프로젝트에서 서비스 프로젝트 보호 | Oracle이 관리하는 별도 테넌시의 Autonomous Recovery Service |

## DR과의 관계

백업은 DR(재해복구)의 **재료**이지 DR **자체**가 아닙니다.

### 스냅샷 증분 백업이 DR로 부족한 이유

| 한계 | 설명 |
| --- | --- |
| **RPO 갭** | 스냅샷 이후 변경분은 해당 스냅샷으로 복구할 수 없음 |
| **RTO 지연** | 볼륨 복원, 인스턴스 연결, 서비스 기동에 걸리는 시간을 모두 포함해야 함 |
| **인프라 미포함** | 스냅샷은 디스크 데이터만. 네트워크, LB, DNS, IAM 등 인프라 전체를 복구해야 서비스가 뜸 |
| **의존성 정합성** | DB + 앱 + 캐시를 각각 다른 시점에 스냅샷하면 데이터 불일치 발생 가능 |
| **테스트 부재** | 스냅샷이 있어도 복구 절차를 테스트하지 않으면 실제 장애 시 실패할 수 있음 |

### 백업 vs DR 비교

| 구분 | 백업 (스냅샷) | DR (재해복구) |
| --- | --- | --- |
| 목적 | 시점 사본에서 데이터 복구 | 장애 후 서비스 복구 및 연속성 확보 |
| 복구 대상 | 개별 파일/볼륨/DB | 서비스 전체 (인프라 + 데이터 + 설정) |
| RPO | 복구에 사용할 수 있는 최신 스냅샷 시점에 좌우 | 백업 주기 또는 복제 지연 등 전략에 좌우 |
| RTO | 데이터 복원 시간에 좌우 | 인프라 기동·장애 조치·검증 시간 등을 포함 |
| 방식 | 스냅샷 + 필요 시 리전 간 복사 | 백업·복원 / Pilot Light / Warm Standby / Active-Active |
| 비용 | 백업 관리·저장·복원 비용 | 전략에 따라 복제·대기 인프라 등의 비용 추가 |

:::note
실제 DR 전략과 구현 방법은 [재해복구](../../governance/dr/)를 참고하세요.
:::

## 지속적으로 해야 할 것

- **복구 테스트 정기 수행** — 백업이 있어도 복구가 안 되면 무의미합니다. 분기 1회 이상 실제 복구 테스트를 수행하세요.
- **보존 정책 검토** — 규정 요구사항 변경이나 데이터 증가에 따라 보존 기간과 스토리지 클래스를 재검토합니다.

## 자주 하는 실수

- **스냅샷을 같은 계정과 리전에만 보관** — 계정 침해와 리전 장애에 대비해 별도 권한으로 관리하는 오프사이트 사본을 마련하세요.
- **백업을 만들어 놓고 복구 테스트를 하지 않음** — 실제 장애 시 복구 절차가 동작하지 않거나 데이터가 손상된 것을 뒤늦게 발견
- **불변 백업을 설정하지 않음** — 랜섬웨어가 백업을 삭제하거나 암호화할 수 있으므로 보존 기간에 맞는 불변 사본을 구성하세요.

## 체크리스트

- [ ] 3-2-1 원칙에 따라 다른 리전 등 오프사이트에 백업 사본을 보관하는가
- [ ] 분기 1회 이상 실제 복구 테스트를 수행하고 결과를 문서화하는가
- [ ] Backup Vault Lock / Immutability 설정으로 백업 삭제를 방지하는가

## 참고하기

### AWS

- [AWS Backup 문서](https://docs.aws.amazon.com/ko_kr/aws-backup/)
- [EBS 스냅샷 문서](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/EBSSnapshots.html)

### Azure

- [Azure Backup 문서](https://learn.microsoft.com/ko-kr/azure/backup/)
- [Azure Site Recovery 문서](https://learn.microsoft.com/ko-kr/azure/site-recovery/)

### Google Cloud

- [Backup and DR Service 문서](https://docs.cloud.google.com/backup-disaster-recovery/docs)
- [Persistent Disk 스냅샷](https://docs.cloud.google.com/compute/docs/disks/create-snapshots)

### OCI

- [OCI Block Volume 백업](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)
- [OCI Boot Volume 백업](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm)
