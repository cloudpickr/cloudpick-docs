---
title: "バックアップと復旧"
description: "統合バックアップサービス、RPO/RTOのトレードオフ、3-2-1ルール、ランサムウェア対策をベンダー別に比較します。"
---

> 文書基準: 2026年9月

## 概要

オンプレミスではバックアップソフトウェアとテープライブラリ、または別のストレージを使用して、バックアップと保管ポリシーを運用できます。

クラウドの **統合バックアップサービス** は、対応するVM、ブロックストレージ、ファイル、データベースのスケジュールと保管期間を一元管理します。復元先とリージョン間のバックアップコピーの対応はワークロードによって異なります。

## 製品比較

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | AWS Backup | EBS、EFS、RDS、DynamoDB、S3など。リソースに応じてリージョン間・アカウント間コピーに対応。Cohesity技術を使ったハイブリッドバックアップ |
| Azure | Azure Backup | Recovery Services vault(VM、Files、VM上のSQL Server)、Backup vault(Disks、Blob、AKSなど) |
| Google Cloud | Backup and DR Service | Compute Engine、Cloud SQL、AlloyDB、Filestoreなど。GKEには別サービスのBackup for GKEを利用 |
| OCI | Block Volumeバックアップ / Autonomous Recovery Service | ボリュームはBlock Volumeのポリシーで保護。Oracle DBはRecovery Serviceで保護 |

### 個別サービスバックアップ

統合サービスのほか、個別サービスのスナップショット、イメージ、自動バックアップなどを利用できます。オブジェクトのバージョニングやレプリケーションもバックアップ設計に活用できます。

| 対象 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **ブロックディスク** | EBSスナップショット | Managed Diskスナップショット | Persistent Diskスナップショット | Block Volumeバックアップ |
| **VM復旧** | AMI | VM Restore Point | Machine Image | ブートボリュームのバックアップ。データボリュームは別途保護 |
| **マネージドDB** | RDS自動バックアップ + スナップショット | Azure SQL Database自動バックアップ | Cloud SQL自動バックアップ | Base Database Service自動バックアップ |
| **オブジェクトストレージ** | S3バージョニング + Replication | Blobバージョニング + Replication | Object Versioning | ソースのバージョニング、レプリケーションは旧バージョンを除外 |

## 主な違い

**AWS Backup** — 対応リソースの復旧ポイントを別アカウントにコピーできます。Backup Vault Lockのコンプライアンスモードは猶予期間が終了すると保管期間中の削除を防ぎます。Cohesityベースのアプライアンスで、対応するオンプレミス・自己管理リソースを保護できます。Vault Lockはクラウドの保管庫にコピーした復旧ポイントに適用されます。

**Azure Backup** — ワークロードに応じてRecovery Services vaultまたはBackup vaultを使用します。Azure Site Recoveryは別途、レプリケーションとフェールオーバーを担います。Azure VMは同じテナントとリージョンの別サブスクリプションのRecovery Services vaultにもバックアップできます(GA)。Confidential VMはこのサブスクリプション間バックアップの対象外です。[対応範囲](https://learn.microsoft.com/azure/backup/backup-support-matrix-iaas) 既存のバックアップデータを保管庫間で移動することはできません。[Azure Backupサポートマトリックス](https://learn.microsoft.com/azure/backup/backup-support-matrix)

**Google Cloud Backup and DR** — 対応ワークロードをバックアッププランで管理します。中央管理プロジェクトのバックアッププランを複数のサービスプロジェクトのリソースに適用できます。

**OCI** — Block Volumeではブロック・ブートボリュームをポリシーでバックアップし、バックアップを別リージョンにコピーできます。Base Database Serviceのマネージド自動バックアップ先にはAutonomous Recovery Serviceを使用できます。

## バックアップ周期とコスト

目標復旧時点とデータの変更量を考慮してバックアップ間隔を決めます。保存容量、転送量、復元リクエストなどのコスト要因も確認します。

| 戦略 | 周期 | 主なコスト要因 | ワークロード例 |
| --- | --- | --- | --- |
| 1日1回のスナップショット | 24時間 | 保存量・保管期間 | 開発・テスト環境 |
| 時間ごとのスナップショット | 1時間 | 変更ブロックの保存量・保管期間 | 一般業務システム |
| 同期レプリケーション(バックアップを補完) | 連続 | レプリカのインフラ・転送量 | 短いRPOが必要なシステム |
| アーカイブバックアップ | 保管ポリシーに応じて決定 | 長期保存・取り出し | 長期保管データ |

:::note
バックアップ周期は目標復旧時点(RPO)から導出されます。RPO/RTOとビジネスアラインメントについては[災害復旧](../../governance/dr/)で詳しく扱います。
:::

## バックアップの種類

データ量と復元時間のトレードオフに応じてバックアップ方式を選択します。

| 種類 | 説明 | メリット | デメリット |
| --- | --- | --- | --- |
| **Full Backup** | 全データを毎回コピー | 単一バックアップで完全復元が可能 | 保存容量と時間を多く消費 |
| **Incremental Backup** | 最後のバックアップ以降の変更分のみ保存 | 保存容量/時間を節約 | 復元時にFull + すべてのIncrementalが必要 |
| **Differential Backup** | 最後のFull以降の変更分を保存 | 復元時にFull + 最新のDifferential1つのみ必要 | Incrementalより容量を多く使用 |
| **Snapshot** | 特定時点のディスク状態を記録 | ブロック単位の増分保存が可能 | 保存先と復元オプションはサービスによって異なる |

たとえば、EBSの最初のスナップショットはボリュームに書き込まれたブロックを保存し、以降は変更されたブロックを増分保存します。EBSは各スナップショットからその時点のボリュームを復元するために必要なブロックを管理します。

:::note
スナップショットを同じアカウントとリージョンだけに置くと、アカウント侵害やリージョン障害時に復旧用のコピーにアクセスできないことがあります。管理権限の分離と別リージョンのコピーは、それぞれ異なるリスクを軽減します。
:::

## 3-2-1バックアップルール

復旧用のコピーを複数の保存媒体と場所に分散させるバックアップの原則です。

- **3**つのコピー: 原本 + 2つのバックアップ
- **2**種類のメディア: 異なる保存媒体またはサービス
- **1**個はオフサイト。別リージョンなど、本番環境と地理的に分離された場所に保管

クラウドワークロードに3-2-1を適用する例:
- 原本: 本番アカウントのEBSボリュームに保存したデータベース
- コピー1: 同じリージョンのEBSスナップショット
- コピー2: データベースのエクスポートをオフラインテープに記録し、別の施設に保管

## ランサムウェア対策

バックアップ自体がランサムウェア攻撃の対象になり得ます。不変(immutable)バックアップが必須です。

| 機能 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **不変バックアップ** | Backup Vault Lock (WORM) | Recovery Services Vault Immutability | Backup Vault Immutability | Immutable Backup |
| **MFA削除保護** | Backup Vault Lock | Soft Delete + MFA | Bucket Lock | Resource Lock |
| **クロスアカウント隔離** | Backup Account分離 + Vault複製 | Cross-tenant Backup | Cross-Project Backup | Cross-Tenancy Backup |

## DRとの関係

バックアップはDR(災害復旧)の**材料**であり、DR**そのもの**ではありません。

### スナップショット増分バックアップがDRとして不十分な理由

| 限界 | 説明 |
| --- | --- |
| **RPOギャップ** | スナップショットは周期的(毎時/毎日)。最後のスナップショット以降の変更分は失われる |
| **RTO遅延** | スナップショットからのボリューム復元 → インスタンス接続 → サービス起動まで数十分～数時間 |
| **インフラ非包含** | スナップショットはディスクデータのみ。ネットワーク、LB、DNS、IAMなどインフラ全体を復旧しないとサービスが起動しない |
| **依存関係の整合性** | DB + アプリ + キャッシュをそれぞれ異なる時点でスナップショットすると、データ不整合が発生する可能性 |
| **テスト不足** | スナップショットがあっても復旧手順をテストしていなければ、実際の障害時に失敗する可能性 |

### バックアップ vs DR比較

| 区分 | バックアップ(スナップショット) | DR(災害復旧) |
| --- | --- | --- |
| 目的 | データ損失防止 | サービス継続性の保証 |
| 復旧対象 | 個別ファイル/ボリューム/DB | サービス全体(インフラ + データ + 設定) |
| RPO | 時間～日単位 | 秒～分単位(リアルタイム複製) |
| RTO | 数十分～数時間 | 秒～分(自動フェイルオーバー) |
| 方式 | スナップショット + クロスリージョンコピー | Pilot Light / Warm Standby / Active-Active |
| コスト | 安価(ストレージコストのみ) | 待機インフラコストが発生 |

:::note
実際のDR戦略と実装方法は[災害復旧](../../governance/dr/)を参照してください。
:::

## 継続的に行うべきこと

- **復旧テストの定期実施** — バックアップがあっても復旧できなければ意味がありません。四半期に1回以上、実際の復旧テストを実施してください。
- **保存ポリシーの見直し** — 規制要件の変更やデータ増加に応じて、保存期間とストレージクラスを再検討します。

## よくある間違い

- **スナップショットを同じアカウント/リージョンにのみ保管** — アカウントのハッキングやリージョン障害時にバックアップまで一緒に失われる。3-2-1ルールに従い、別のアカウント/リージョンへの複製が必要
- **バックアップを作成したまま復旧テストを行わない** — 実際の障害時に復旧手順が機能しない、またはデータが破損していることを後になって発見する
- **不変(Immutable)バックアップを設定しない** — ランサムウェアがバックアップまで暗号化/削除し、復旧が不可能になる

## チェックリスト

- [ ] 3-2-1ルールに従い、最低1つのバックアップを別のアカウントまたは別のリージョンに保管しているか
- [ ] 四半期に1回以上、実際の復旧テストを実施し、結果を文書化しているか
- [ ] Backup Vault Lock / Immutability設定でバックアップの削除を防止しているか

## 参考資料

### AWS

- [AWS Backupドキュメント](https://docs.aws.amazon.com/ko_kr/aws-backup/)
- [EBSスナップショットドキュメント](https://docs.aws.amazon.com/ko_kr/ebs/latest/userguide/EBSSnapshots.html)

### Azure

- [Azure Backupドキュメント](https://learn.microsoft.com/ko-kr/azure/backup/)
- [Azure Site Recoveryドキュメント](https://learn.microsoft.com/ko-kr/azure/site-recovery/)

### Google Cloud

- [Backup and DR Serviceドキュメント](https://cloud.google.com/backup-disaster-recovery/docs)
- [Persistent Diskスナップショット](https://cloud.google.com/compute/docs/disks/create-snapshots)

### OCI

- [OCI Block Volumeバックアップ](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)
- [OCI Boot Volumeバックアップ](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm)
