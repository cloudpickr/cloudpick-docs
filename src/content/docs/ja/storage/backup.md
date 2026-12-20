---
title: "バックアップと復旧"
description: "統合バックアップサービス、RPO/RTOのトレードオフ、3-2-1ルール、ランサムウェア対策をベンダー別に比較します。"
---

> 文書基準: 2026年12月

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
| **VM復旧** | AMI | VM Restore Point。[Instant Access](https://learn.microsoft.com/azure/virtual-machines/virtual-machines-create-restore-points#instant-access)（GA）により、アプリケーション整合性のある復元ポイントからPremium SSD v2またはUltra Diskのデータディスクの復元をバックグラウンドコピー完了前に開始可能 | Machine Image | ブートボリュームのバックアップ。データボリュームは別途保護 |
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

バックアップもランサムウェアの標的になり得るため、不変コピーと管理権限の分離を検討します。

| 機能 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **不変バックアップ** | AWS Backup Vault Lock(コンプライアンス)、論理エアギャップ保管庫 | ロック済み不変保管庫 | 最小保管期間を強制するBackup vault | Block Volume Retention Lock(Compliance) |
| **重要操作の保護** | 論理エアギャップ保管庫への復元アクセスに対する複数当事者承認 | Resource Guardによる複数ユーザー承認 | プロジェクト削除防止のlien解除に対するPAMの複数当事者承認 | Block Volumeの削除防止(Governance) |
| **分離と復旧の境界** | 別のバックアップアカウントへコピー | サブスクリプション間VMバックアップ(同一テナント)、テナント間復元(Preview、保管庫の復旧ポイントのみ) | 中央バックアッププロジェクトからサービスプロジェクトを保護 | Oracle管理の別テナンシにあるAutonomous Recovery Service |

## DRとの関係

バックアップはDR(災害復旧)の**材料**であり、DR**そのもの**ではありません。

### スナップショット増分バックアップがDRとして不十分な理由

| 限界 | 説明 |
| --- | --- |
| **RPOのギャップ** | スナップショット取得後の変更は、そのスナップショットでは復旧できない |
| **RTOの遅延** | ボリュームの復元、インスタンスへの接続、サービス起動にかかる時間を含める |
| **インフラ非包含** | スナップショットはディスクデータのみ。ネットワーク、LB、DNS、IAMなどインフラ全体を復旧しないとサービスが起動しない |
| **依存関係の整合性** | DB + アプリ + キャッシュをそれぞれ異なる時点でスナップショットすると、データ不整合が発生する可能性 |
| **テスト不足** | スナップショットがあっても復旧手順をテストしていなければ、実際の障害時に失敗する可能性 |

### バックアップ vs DR比較

| 区分 | バックアップ(スナップショット) | DR(災害復旧) |
| --- | --- | --- |
| 目的 | 特定時点のコピーからデータを復旧 | 障害後にサービスを復旧し継続性を確保 |
| 復旧対象 | 個別ファイル/ボリューム/DB | サービス全体(インフラ + データ + 設定) |
| RPO | 復旧に使える最新のスナップショット時点に依存 | バックアップ周期やレプリケーション遅延など戦略に依存 |
| RTO | データ復元時間に依存 | インフラ起動、フェールオーバー、検証などの時間を含む |
| 方式 | スナップショットと必要に応じたリージョン間コピー | バックアップと復元 / Pilot Light / Warm Standby / Active-Active |
| コスト | バックアップの管理・保存・復元コスト | 戦略によりレプリケーションや待機インフラなどのコストが追加 |

:::note
実際のDR戦略と実装方法は[災害復旧](../../governance/dr/)を参照してください。
:::

## 継続的に行うべきこと

- **復旧テストの定期実施** — バックアップがあっても復旧できなければ意味がありません。四半期に1回以上、実際の復旧テストを実施してください。
- **保存ポリシーの見直し** — 規制要件の変更やデータ増加に応じて、保存期間とストレージクラスを再検討します。

## よくある間違い

- **スナップショットを同じアカウントとリージョンにのみ保管** — アカウント侵害やリージョン障害に備え、別の権限で管理するオフサイトのコピーを用意してください。
- **バックアップを作成したまま復旧テストを行わない** — 実際の障害時に復旧手順が機能しない、またはデータが破損していることを後になって発見する
- **不変バックアップを設定しない** — ランサムウェアがバックアップを削除・暗号化するおそれがあるため、保管要件に合った不変コピーを構成してください。

## チェックリスト

- [ ] 3-2-1ルールに従い、別リージョンなどオフサイトにバックアップのコピーを保管しているか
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

- [Backup and DR Serviceドキュメント](https://docs.cloud.google.com/backup-disaster-recovery/docs)
- [Persistent Diskスナップショット](https://docs.cloud.google.com/compute/docs/disks/create-snapshots)

### OCI

- [OCI Block Volumeバックアップ](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/blockvolumebackups.htm)
- [OCI Boot Volumeバックアップ](https://docs.oracle.com/en-us/iaas/Content/Block/Concepts/bootvolumebackups.htm)
