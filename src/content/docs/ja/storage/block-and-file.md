---
title: "ブロック・ファイルストレージ"
description: "ブロック/ファイルストレージの違い、ボリュームタイプ、AZ依存性、アンチパターンをベンダー別に比較します。"
---

> 文書基準: 2026年9月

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

**AWS** — EBSのボリュームタイプが最も細分化されており、Multi-AZ VolumesとAdaptive Volumes(使用量ベース課金)を提供します。FSxでWindows/Lustre/NetApp/OpenZFSの4種類のファイルシステムをマネージドで提供します。EFSはサーバーレスで容量管理が不要です。

**Azure** — Azure FilesがSMBとNFSの両方をサポートし、Windows/Linux混在環境に有利です。File Syncでオンプレミスのファイルサーバーをクラウドと同期できます。Managed Diskスナップショットには削除防止のための不変ポリシー(Public Preview、最大90日)を適用できます。

**Google Cloud** — Hyperdiskによりブロックストレージの性能をプロビジョニング後も動的に調整できます。FilestoreはEnterpriseティアでリージョン間複製をサポートします。

**OCI** — Block Volumesはオンラインでのサイズ変更と性能ティア変更をサポートし、File StorageはNFSv3ベースでスナップショットとクロスAD複製を提供します。

## 何を選ぶべきか

| こういう場合 | これを選択 |
| --- | --- |
| 高性能DB用の低遅延ブロックストレージが必要なとき | AWS EBS io2 Block ExpressまたはAzure Ultra Disk |
| ブロックストレージのIOPSを運用中に動的に変更したいとき | AWS EBS gp3またはGoogle Cloud Hyperdisk |
| AZ障害時でもブロックディスクが維持される必要があるとき | AWS EBS Multi-AZ Volumes(gp3/io2)、Azure ZRS DiskまたはGoogle Cloud Regional Persistent Disk |
| 複数サーバーが同時にファイルを共有する必要があるとき(NFS) | AWS EFSまたはGoogle Cloud Filestore |
| Windows SMB + Linux NFS混在環境のとき | Azure Files |
| オンプレミスのファイルサーバーをクラウドと同期するとき | Azure File Sync |
| HPC用の高性能ファイルシステムが必要なとき | AWS FSx for Lustre |

## 統合バックアップ管理

スナップショットは個別ボリューム単位ですが、複数のサービス(VM、ブロック、ファイル、DBなど)のバックアップを1つのポリシーで管理できる統合バックアップサービスも提供されています。

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | AWS Backup | EBS、EFS、RDS、DynamoDB、S3などを統合管理。クロスリージョン/クロスアカウントバックアップ |
| Azure | Azure Backup | VM、Disks、Files、SQL、Blobなどを統合。Recovery Services Vault |
| Google Cloud | Backup and DR Service | Compute Engine、GKE、Cloud SQLなどを統合 |
| OCI | OCI Backup | Block Volume、Boot Volume、DBバックアップを統合管理 |

:::note
バックアップ周期の設計、3-2-1ルール、ランサムウェア対策、DRとの関係などの詳細は[バックアップと復旧](../../storage/backup/)を参照してください。
:::

## よくある間違い

- **ファイルストレージをWebサーバーのデプロイ原本として使用** — オンプレミスのNASパターンをそのまま持ち込み、オブジェクトストレージ比で5～10倍のコストが発生
- **ボリュームサイズを過度に大きくプロビジョニング** — 縮小ができないため後から減らせない。必要な分だけ割り当て、オンライン拡張を活用する
- **ブロックストレージのAZ依存性を見落とす** — 別のAZのインスタンスにボリュームを接続できず、AZ障害時に復旧が遅延する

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

- [Persistent Diskドキュメント](https://cloud.google.com/compute/docs/disks)
- [Hyperdiskドキュメント](https://cloud.google.com/compute/docs/disks/hyperdisks)
- [Regional Persistent Disk](https://cloud.google.com/compute/docs/disks/regional-persistent-disk)
- [Filestoreドキュメント](https://cloud.google.com/filestore/docs)
- [Machine Image](https://cloud.google.com/compute/docs/machine-images)

### OCI

- [OCI Block Volumesドキュメント](https://docs.oracle.com/en-us/iaas/Content/Block/home.htm)
- [OCI Block Volume Replication](https://docs.oracle.com/iaas/Content/Block/Concepts/volumereplication.htm)
- [OCI File Storageドキュメント](https://docs.oracle.com/en-us/iaas/Content/File/home.htm)
