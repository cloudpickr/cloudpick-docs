---
title: "ストレージ移行"
description: "大容量データをクラウドへ移行するオンライン/オフライン転送方法とツールをベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

オンプレミスや他のクラウドにある大容量データをクラウドへ移行する作業です。単純に`aws s3 cp`でアップロードすれば済みそうに思えますが、数TB～数PB規模ではネットワーク帯域幅、コスト、時間のすべてが大きな制約になります。

### 移行の種類

| 種類 | 説明 | 対象 |
| --- | --- | --- |
| **オンライン転送** | ネットワークを通じたデータ転送 | 数GB～数TB、高速なネットワーク環境 |
| **オフライン転送** | 物理デバイスにデータを格納して配送 | 数十TB～数PB、限られたネットワーク環境 |
| **ハイブリッド複製** | 初期オフライン + その後オンライン増分 | 大容量 + 継続的な更新が必要 |
| **ファイルゲートウェイ** | オンプレミスキャッシュ + クラウドストレージ | 段階的な移行、アクセス遅延を許容 |

## 転送方法の選定基準

理論上の転送時間は、10進単位のデータサイズをリンク速度で割って求めます。

| データサイズ | 1Gbpsネットワーク | 10Gbpsネットワーク | 推奨方法 |
| --- | --- | --- | --- |
| 100GB | 約13分 | 約1.3分 | オンライン（通常転送） |
| 1TB | 約2.2時間 | 約13分 | オンライン（DataSync、Storage Transfer Service） |
| 10TB | 約22時間 | 約2.2時間 | オンライン + 専用接続（Direct Connect、ExpressRoute） |
| 100TB | 約9.3日 | 約22時間 | オンライン転送とデバイス輸送（例: Data Box）を比較 |
| 1PB | 約93日 | 約9.3日 | 複数デバイスの輸送または高速専用接続を検討 |

> 上記はリンクの最大速度を維持できる場合の計算値です。

:::caution
実測したスループットで転送時間を見積もり、再試行と検証の時間を別途加えてください。
:::

## コストに関する考慮事項

ストレージ移行では、転送方法の選択がコストに大きな影響を与えます。

| 項目 | オンライン転送 | オフライン転送 |
| --- | --- | --- |
| **イグレスコスト（搬出時）** | 転送元の転送料を確認 | 搬出サービス料金と配送費を確認 |
| **取り込みコスト** | 転送サービスと書き込みリクエストの料金を確認 | インポートサービスと書き込みリクエストの料金を確認 |
| **保存コスト** | 転送先のストレージ料金を確認 | 転送先のストレージ料金を確認 |
| **機器のレンタル料** | 転送エージェントと専用回線の費用を確認 | 機器レンタル料と延長利用料を確認 |
| **転送時間** | 実測ネットワークスループットから算出 | 配送・返送・データ取り込み時間を含める |
| **人件費** | 自動化可能 | 機器の受け取り/返送対応が必要 |

> 最新の料金は各ベンダーの公式価格表を確認してください。

:::note
一度限りの移行では、実測スループットに基づくオンライン転送時間とデバイスの輸送日程を比較してください。継続的な同期にはオンライン転送を検討してください。
:::

## オンライン転送サービス

### 大容量ファイル転送

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | [DataSync](https://aws.amazon.com/datasync/) | NFS/SMB/S3間のオンライン転送。増分転送に対応 |
| AWS | [Storage Gateway](https://aws.amazon.com/storagegateway/) | オンプレミスキャッシュ + S3バックエンド |
| Azure | [AzCopy](https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10) | CLIベースの高性能Blob転送 |
| Azure | [Azure File Sync](https://learn.microsoft.com/azure/storage/file-sync/) | オンプレミスのWindowsファイルサーバーとAzure Filesの同期 |
| Google Cloud | [Storage Transfer Service](https://cloud.google.com/storage-transfer-service) | S3/Azure Blob/HTTPからCloud Storageへの転送 |
| Google Cloud | [gcloud storage](https://docs.cloud.google.com/storage/docs/gsutil-transition-to-gcloud) | Cloud Storageの転送に推奨されるCLI |
| OCI | [OCI CLI Object Storage sync](https://docs.oracle.com/en-us/iaas/tools/oci-cli/latest/oci_cli_docs/cmdref/os/object/sync.html) | ローカルファイルシステムとObject Storageを同期 |
| OCI | [rclone](https://docs.oracle.com/en-us/iaas/Content/Object/data-migration.htm) | Object Storageへのデータ移行 |

### オブジェクトストレージ間の複製

災害復旧には、同一クラウド内のバケット間複製やマルチリージョンバケットの自動冗長化を利用できます。

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | S3 Cross-Region Replication (CRR) | 同一アカウント/異なるアカウントの両方に対応 |
| AWS | S3 Replication Time Control (RTC) | リージョンペアごとに月間99.9%を15分以内に複製するSLA |
| Azure | Blob Object Replication | アカウント間の非同期複製 |
| Google Cloud | Cloud Storage Dual-region / Multi-region | バケットのロケーションタイプに基づき複数リージョンに自動複製 |
| OCI | Object Storage Replication | ポリシーで転送先リージョンとバケットを指定する非同期複製 |

## オフライン転送サービス

ネットワークでの転送が非現実的なほどデータが大きい場合や、ネットワーク環境が限られている場合に使用します。

| ベンダー | 製品 | 容量 | 特徴 |
| --- | --- | --- | --- |
| AWS | Snowball Edge | モデルによる | 既存ユーザーのみ利用可能 |
| AWS | [Data Transfer Terminal](https://aws.amazon.com/data-transfer-terminal/) | 持参するデバイスによる | 施設にデバイスを持ち込み、高速回線でアップロード |
| Azure | [Data Box Disk](https://azure.microsoft.com/products/databox/) | ~35 TB | SSDベースの小容量 |
| Azure | [Data Box Next-gen](https://learn.microsoft.com/azure/databox/data-box-overview) | 120 TBまたは525 TB（使用可能容量） | 次世代デバイス |
| Azure | Data Box Heavy | — | 提供終了。新規注文不可 |
| Google Cloud | [Transfer Appliance](https://docs.cloud.google.com/transfer-appliance/docs/4.0/overview) | TA40: 約40 TB、TA300 V2: 約300 TB | 配送型デバイス |
| OCI | [Data Transfer Appliance](https://docs.oracle.com/en-us/iaas/releasenotes/datatransfer/eol.htm) | — | 既存ユーザーのみ利用可能 |
| OCI | Data Transfer Disk | — | 既存ユーザーのみ利用可能 |

> 上記の数値は例であり、リージョン/時期によって異なります。最新価格は各ベンダーの公式価格表を確認してください。

### オフライン転送の手順

1. 配送型サービスのポータルでデバイスを注文
2. ベンダーが機器を配送
3. オンプレミスでデータを機器にコピー
4. 機器をベンダーへ返送
5. ベンダーがデータセンターからクラウドストレージへアップロード
6. 検証後、機器のデータを安全に削除

配送型デバイスを使う場合は、在庫、配送・返送日程、データ取り込み時間を確認してください。

## ハイブリッドキャッシュ/ゲートウェイ

オンプレミスのアプリケーションからクラウドストレージへのアクセスを提供する方式です。必要なファイルプロトコルや動作に対応しているか確認してください。

| ベンダー | 製品 | 提供形態 |
| --- | --- | --- |
| AWS | [Storage Gateway](https://aws.amazon.com/storagegateway/) | File/Volume/Tape Gateway |
| Azure | [Azure File Sync](https://learn.microsoft.com/azure/storage/file-sync/) | ファイルサーバーの拡張 |
| Google Cloud | [Cloud Storage FUSE](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview) | ファイルシステムのようにマウント |
| OCI | [Storage Gateway](https://docs.oracle.com/en-us/iaas/releasenotes/changes/d67506ea-eb9b-4eeb-8c2b-e05e2dea70a4/index.htm) | 既存ユーザーのみ利用可能 |

## 検証と整合性

大容量データ転送後には整合性検証が必須です。

- **チェックサム検証** — 各ファイルのMD5/SHA256ハッシュを比較
- **ファイル数/サイズの比較** — 原本と対象のメタデータの一致を確認
- **サンプリングテスト** — ランダムなファイルをダウンロードして実際に閲覧可能か確認
- **権限維持の確認** — 所有者、読み書き権限、ACLの保持状況

転送ツールが自動で検証する範囲を確認し、重要なデータは別途検証してください。

## よくある間違い

- **ネットワーク転送時間の過小評価** — 実測スループットで算出し、再試行と検証の時間を考慮してください。
- **転送後の整合性検証を省略** — チェックサム比較なしにファイル数のみ確認し、破損したファイルを後になって発見する
- **イグレスコストを事前に算定しない** — 数十TBのオンライン転送では、イグレスコストがオフライン機器のレンタル費より高くなる場合がある

## チェックリスト

- [ ] データサイズとネットワーク速度に基づいてオンライン/オフライン転送方法を選択したか
- [ ] 転送完了後にチェックサム(MD5/SHA256)ベースの整合性検証を実施しているか
- [ ] イグレスコストと機器レンタル費を比較し、コスト最適な方法を選択したか

## 参考資料

### AWS

- [AWS Cloud Data Migration](https://aws.amazon.com/cloud-data-migration/)
- [AWS DataSyncドキュメント](https://docs.aws.amazon.com/datasync/)
- [AWS Snow Familyドキュメント](https://docs.aws.amazon.com/snowball/)
- [AWS Storage Gatewayドキュメント](https://docs.aws.amazon.com/storagegateway/)

### Azure

- [Azure Storage migration overview](https://learn.microsoft.com/azure/storage/common/storage-migration-overview)
- [AzCopyドキュメント](https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10)
- [Azure Data Boxドキュメント](https://learn.microsoft.com/azure/databox/)
- [Azure File Syncドキュメント](https://learn.microsoft.com/azure/storage/file-sync/)

### Google Cloud

- [Storage Transfer Serviceドキュメント](https://cloud.google.com/storage-transfer/docs)
- [Transfer Applianceドキュメント](https://cloud.google.com/transfer-appliance/docs)
- [Cloud Storage FUSEドキュメント](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview)

### OCI

- [OCI Data Transferの提供終了のお知らせ](https://docs.oracle.com/en-us/iaas/releasenotes/datatransfer/eol.htm)
- [OCI Storage Gatewayの提供終了のお知らせ](https://docs.oracle.com/en-us/iaas/releasenotes/changes/d67506ea-eb9b-4eeb-8c2b-e05e2dea70a4/index.htm)
- [OCI Object Storage Replication](https://docs.oracle.com/en-us/iaas/Content/Object/Tasks/usingreplication.htm)
