---
title: "ブロック・ファイルストレージ"
description: "ブロック/ファイルストレージの違い、ボリュームタイプ、AZ依存性、アンチパターンをベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

オブジェクトストレージはHTTP APIで扱う非構造化データに適しています。アプリケーションにブロックデバイスや共有ファイルシステムが必要な場合は、それぞれブロックまたはファイルストレージを検討します。

| 種類 | アクセス方式 | オンプレミスの類似物 | 代表的な用途 |
| --- | --- | --- | --- |
| **ブロック** | デバイスマウント(ディスク) | サーバーに搭載したSSD/HDD | DB、OSブートディスク |
| **ファイル** | ファイルシステムマウント(NFS/SMB) | NAS(共有フォルダ) | 複数サーバーが同時にアクセスする共有データ |
| **オブジェクト** | HTTP API(キーバリュー) | — | 画像、バックアップ、データレイク |

### なぜブロック/ファイルストレージが必要なのか

ワークロードが必要とするアクセス方式に合わせてストレージを選びます。マネージドVMのブートディスク、DBのデータファイル、共有ファイルでは、必要なインターフェイスが異なる場合があります。

| 用途 | なぜブロック/ファイルなのか | オブジェクトで代替できない理由 |
| --- | --- | --- |
| OSブートディスク | VMにブート可能なブロックディスクを接続 | オブジェクトAPIはVMのブートディスク用インターフェイスを提供しない |
| DBデータファイル | エンジンが要求するレイテンシとディスクまたはファイルのインターフェイスを提供 | オブジェクトAPIの動作は一般的なブロック単位の更新やファイルシステムと異なる |
| コンテナのPersistent Volume | ワークロードが必要とするブロック・ファイルアクセスモードを提供 | オブジェクトAPIだけではブロックデバイスやファイルシステムの動作を提供できない |
| 共有設定/メディア(複数サーバーが同時アクセス) | NFS/SMBで共有ファイルにアクセス | オブジェクトAPIの同時更新は共有ファイルのロックと動作が異なる |
| HPCスクラッチ(大規模並列I/O) | Lustreなどの並列ファイルシステム | 共有アクセスと並列I/Oに必要なファイルシステムの動作を考慮 |

:::note
オンプレミスではSANにFC/iSCSIで接続したり、サーバーにディスクを直接取り付けたりします。クラウドではAPIでボリュームを作成・接続します。マネージドファイルストレージでは、製品に応じて容量が自動拡張されるか、容量を指定します。
:::

## ブロックストレージ

クラウドではVMに仮想ディスクを接続します。同じボリュームを複数インスタンスで利用する場合は、ボリュームタイプの共有モードとファイルシステムの同時アクセス対応を確認してください。

:::caution
ストレージI/Oとアプリケーショントラフィックがネットワーク帯域幅を共有するかどうかは、インスタンスタイプによって異なります。高性能DBではボリュームとインスタンスの両方のIOPS・スループット上限を確認してください。
:::

### 製品比較

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | Amazon EBS(Elastic Block Store) | 汎用・プロビジョンドIOPS SSD、Adaptive Volumes、HDD |
| Azure | Managed Disks | Premium SSD v2、Ultra Disk |
| Google Cloud | Persistent Disk / Hyperdisk | Hyperdiskはタイプに応じてプロビジョニング性能を調整可能 |
| OCI | OCI Block Volume | Lower Cost / Balanced / Higher Performance / Ultra High Performance |

### ボリュームタイプ別ユースケース

| 用途 | AWS EBS | Azure Managed Disks | Google Cloud |
| --- | --- | --- | --- |
| 汎用(ウェブサーバー、開発) | gp3 / gp3a | Premium SSD | Hyperdisk Balancedまたはpd-balanced |
| 高性能DB(低レイテンシ) | io2 Block Express / io2a | Premium SSD v2 / Ultra Disk | Hyperdisk Extreme |
| ビッグデータ、ログ(シーケンシャルI/O) | st1 | Standard HDD | Hyperdisk Throughputまたはpd-standard |
| アクセス頻度の低いブロックデータ | sc1 | — | — |

スナップショットによるバックアップと復旧については[バックアップと復旧](../../storage/backup/)で扱います。

### 注意: 可用性ゾーン依存性

ゾーン型ブロックボリュームは通常、同じ可用性ゾーン(AZ)のインスタンスに接続します。対応するゾーン冗長オプションは、別ゾーンでボリュームを利用できるようデータを複製します。

| ベンダー | デフォルトの動作 | AZ障害への対応オプション |
| --- | --- | --- |
| AWS | 単一AZのEBSボリュームは同じAZで接続 | スナップショットから別AZに復元。EBS Multi-AZ(gp3/io2)は2つのAZに同期複製し、利用者がフェールオーバーを開始 |
| Azure | ゾーン型LRSディスクは同じゾーンで接続 | Premium SSDとStandard SSDのZRSは3つのAZに同期複製 |
| Google Cloud | ゾーン型Persistent Diskは同じゾーンで接続 | Regional Persistent DiskまたはHyperdisk Balanced High Availabilityで2つのゾーンに同期複製 |
| OCI | Block Volumeは単一ADに依存 | Block Volume複製(Cross-AD)で別のADに非同期複製(複数ADの商用リージョン) |

ゾーン障害時の目標復旧時間に合わせて、スナップショットの復元や複製ボリュームのフェールオーバーを設計・テストしてください。

### 運用時に知っておくべきこと

- **ボリュームサイズの変更** — 対応構成ではオンライン拡張が可能です。容量を縮小するには、小さいボリュームを作成してデータを移行します。
- **スナップショットからの復旧** — 対応する場合は、別AZでボリュームを復元したり、別リージョンにスナップショットをコピーして復旧に利用したりできます。
- **マシンイメージ** — AWS AMI、Azure VM Image、Google Cloud Machine Imageを使ってサーバーを再構成できます。イメージに含まれるディスクと設定はサービスごとに確認してください。
- **性能変更** — AWS gp3と対応するGoogle Cloud Hyperdiskタイプでは、ボリュームを取り外さずにプロビジョニング性能を調整できます。
- **EBS Adaptive Volumes・TRIM** — Adaptive Volumes(gp3a/io2a)の保存容量は実際に保存したデータ量に基づいて課金されます。TRIMはAdaptive Volumesではデフォルトで有効で、Multi-AZボリュームでは非対応です。

## ファイルストレージ

マネージドファイルストレージでは、複数のサーバーがNFSやSMBなどで同じファイルシステムにアクセスできます。移行前に、クライアントのプロトコル、権限、ファイルロックの動作を確認してください。

### 製品比較

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | EFS(Elastic File System) | NFS。サーバーレス — 容量自動拡張、Lambda/コンテナからもマウント可能 |
| AWS | FSx | Windows(SMB)、Lustre(HPC)、NetApp、OpenZFSをマネージドで提供 |
| Azure | Azure Files | SMB/NFS共有。Azure File SyncはWindowsファイルサーバーとSMB共有を同期 |
| Google Cloud | Filestore | NFS。Zonal、Regional、Multishares for GKE (Enterprise) |
| OCI | OCI File Storage | NFSv3。スナップショット、複製に対応 |

### アンチパターン: デプロイの原本として使用しない

:::caution
静的コンテンツの配信にはオブジェクトストレージとCDN、アプリケーションのデプロイにはコンテナイメージをまず検討します。共有ファイルシステムが必要な場合は、容量、スループット、リクエスト数に応じてコストを比較してください。
:::

## 主な違い

**AWS** — EBSはMulti-AZ VolumesとAdaptive Volumesを提供します。FSxはWindows File Server、Lustre、NetApp ONTAP、OpenZFSに対応し、EFSは容量を自動拡張します。

**Azure** — VM復元ポイントのInstant Access(GA)では、バックグラウンドコピー中にPremium SSD v2とUltra Diskの復元を開始できます。Managed Diskのスナップショット不変ポリシーはPublic Previewで、保管期間は最大90日です。Azure FilesはSMBまたはNFS共有を提供し、Azure NetApp Filesはデュアルプロトコルボリュームに対応します。

**Google Cloud** — FilestoreのZonal、Regional、単一共有のEnterpriseはリージョン間の非同期レプリケーションに対応します。NetApp VolumesはSMBとNFSのデュアルプロトコルボリュームに対応します。

**OCI** — Block Volumesはオンラインでのサイズ変更と性能ティア変更をサポートし、File StorageはNFSv3ベースでスナップショットとクロスAD複製を提供します。

## 何を選ぶべきか

| こういう場合 | これを選択 |
| --- | --- |
| 高性能DB向けに低レイテンシのブロックストレージが必要 | EBS io2a/io2、Azure Ultra Disk、Hyperdisk Extreme、OCI Ultra High Performance |
| ブロックストレージのIOPSを運用中に調整したい | EBS gp3またはHyperdisk Balanced |
| AZ障害時もブロックディスクのデータを維持したい | EBS Multi-AZ、Azure ZRS、Hyperdisk Balanced High Availability、Regional Persistent Disk |
| 複数サーバーが同時にファイルを共有する必要があるとき(NFS) | AWS EFSまたはGoogle Cloud Filestore |
| SMBとNFSで同じデータを共有したい | Azure NetApp Files、FSx for NetApp ONTAP、Google Cloud NetApp Volumesのデュアルプロトコルボリューム |
| オンプレミスのファイルサーバーをクラウドと同期するとき | Azure File Sync |
| HPC向けに高性能ファイルシステムが必要 | FSx for Lustre、Azure Managed Lustre、Google Cloud Managed Lustre、OCI File Storage with Lustre |

## 統合バックアップ管理

スナップショットは個別ボリューム単位ですが、複数のサービス(VM、ブロック、ファイル、DBなど)のバックアップを1つのポリシーで管理できる統合バックアップサービスも提供されています。

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | AWS Backup | EBS、EFS、RDS、DynamoDB、S3など。リソースに応じてリージョン間・アカウント間コピーに対応 |
| Azure | Azure Backup | VM、Files、VM上のSQL ServerにはRecovery Services vault。Disks、BlobはBackup vaultで管理 |
| Google Cloud | Backup and DR Service | Compute Engine、Cloud SQL、AlloyDB、Filestoreなど。GKEには別サービスのBackup for GKEを使用 |
| OCI | Block Volumeバックアップ / Autonomous Recovery Service | ブロック・ブートボリュームはBlock Volume、Oracle DBはRecovery Serviceで保護 |

:::note
バックアップ周期の設計、3-2-1ルール、ランサムウェア対策、DRとの関係などの詳細は[バックアップと復旧](../../storage/backup/)を参照してください。
:::

## よくある間違い

- **静的ウェブコンテンツにファイルストレージを使用** — オブジェクトストレージとCDNを検討してください。
- **ボリュームサイズを過度に大きくプロビジョニング** — 縮小ができないため後から減らせない。必要な分だけ割り当て、オンライン拡張を活用する
- **ゾーン型ブロックストレージのAZ制約を見落とす** — ボリュームの接続範囲と、別のゾーンでの復元やフェールオーバーの手順を確認してください。

## チェックリスト

- [ ] ワークロードの特性(DB、共有ファイル、HPC)に合ったストレージ種類(ブロック/ファイル/オブジェクト)を選択したか
- [ ] ブロックボリュームのAZ依存性を考慮し、スナップショットベースの復旧またはリージョン複製を構成したか
- [ ] ファイルストレージは複数サーバーの同時アクセスが必要な場合にのみ使用し、静的コンテンツはオブジェクトストレージ + CDNを使用しているか

## 参考資料

### AWS

- [Amazon EBSドキュメント](https://docs.aws.amazon.com/ko_kr/ebs/)
- [EBSボリュームタイプ](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/ebs-volume-types.html)
- [EBSスナップショット](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/EBSSnapshots.html)
- [Amazon EFSドキュメント](https://docs.aws.amazon.com/ko_kr/efs/)
- [Amazon FSxドキュメント](https://docs.aws.amazon.com/ko_kr/fsx/)
- [AMI(Amazon Machine Image)](https://docs.aws.amazon.com/ko_kr/AWSEC2/latest/UserGuide/AMIs.html)

### Azure

- [Azure Managed Disksドキュメント](https://learn.microsoft.com/ko-kr/azure/virtual-machines/managed-disks-overview)
- [ディスクタイプの比較](https://learn.microsoft.com/ko-kr/azure/virtual-machines/disks-types)
- [ZRS(ゾーン冗長ストレージ)ディスク](https://learn.microsoft.com/ko-kr/azure/virtual-machines/disks-redundancy#zone-redundant-storage-for-managed-disks)
- [Azure Filesドキュメント](https://learn.microsoft.com/ko-kr/azure/storage/files/)
- [Azure File Sync](https://learn.microsoft.com/ko-kr/azure/storage/file-sync/)

### Google Cloud

- [Persistent Diskドキュメント](https://docs.cloud.google.com/compute/docs/disks)
- [Hyperdiskドキュメント](https://docs.cloud.google.com/compute/docs/disks/hyperdisks)
- [Regional Persistent Disk](https://docs.cloud.google.com/compute/docs/disks/regional-persistent-disk)
- [Filestoreドキュメント](https://docs.cloud.google.com/filestore/docs)
- [Machine Image](https://docs.cloud.google.com/compute/docs/machine-images)

### OCI

- [OCI Block Volumesドキュメント](https://docs.oracle.com/en-us/iaas/Content/Block/home.htm)
- [OCI Block Volume Replication](https://docs.oracle.com/iaas/Content/Block/Concepts/volumereplication.htm)
- [OCI File Storageドキュメント](https://docs.oracle.com/en-us/iaas/Content/File/home.htm)
