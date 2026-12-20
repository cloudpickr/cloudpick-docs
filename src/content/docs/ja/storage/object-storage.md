---
title: "オブジェクトストレージ"
description: "オブジェクトストレージサービス、ストレージクラス、レイクハウスアーキテクチャの進化をベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

自社の情報センターでファイルを保存するには、NASやSANを購入し、容量が不足すればディスクを追加する必要があります。容量計画を誤ると、容量不足や過剰投資につながります。

**オブジェクトストレージ** はデータをオブジェクトとして保存するクラウドストレージです。容量を事前にプロビジョニングする必要がなく、画像、動画、バックアップ、ログ、データレイクなどに使います。

:::note
AWS S3に相当するサービス: AzureはBlob Storage、Google CloudはCloud Storage、OCIはObject Storageです。
:::

### なぜオブジェクトストレージなのか

- **アクセス頻度に応じたコスト管理** — アーカイブクラスで保存コストを抑えられます。取得・復元・リクエスト料金と最低保存期間も比較してください。
- **容量の拡張** — オブジェクトサイズやバケット・アカウント単位の上限を確認してください。
- **耐久性** (Durability) — ストレージクラスと複製構成ごとに、耐久性の目標とゾーン・リージョン障害への保護範囲を確認してください。
- **HTTP APIアクセス** — キーでオブジェクトを識別し、REST APIでアクセスします。
- **S3互換API** — S3互換ツールを再利用する場合は、必要なAPI操作や動作に対応しているか確認してください。

## 製品比較

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | S3 (Simple Storage Service) | Standard、Standard-IA、Glacierなど |
| Azure | Blob Storage | Hot/Cool/Cold/Archiveティア。Turboティア(Public Preview、SSDベースのブロックBlob、適格アカウントの申請が必要)。Data Lake Storage Gen2統合 |
| Google Cloud | Cloud Storage | Standard/Nearline/Coldline/Archive。Multi-region/Dual-region自動複製。ゾーン単位のRapid Bucket (GA) |
| OCI | OCI Object Storage | Standard/Infrequent Access/Archiveティア。S3互換APIに対応 |

### ストレージクラス(アクセス頻度別のコスト最適化)

アクセスパターンに合うクラスを選び、保存・取得・リクエストの料金を比較してください。

| アクセス頻度 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| 頻繁にアクセス | S3 Standard | Hot | Standard | Standard |
| たまにアクセス | S3 Standard-IA | Cool | Nearline(30日) | Infrequent Access |
| まれにアクセス | S3 Glacier Instant Retrieval | Cold | Coldline (90日) | — |
| アーカイブ | S3 Glacier Deep Archive | Archive | Archive(365日) | Archive |
| **自動切り替え** | S3 Intelligent-Tiering | Smart tier | Autoclass | Auto-Tiering |

AWS S3 Intelligent-Tiering、Azure Blob Storage Smart tier、Google Cloud Autoclass、OCI Auto-Tieringはアクセスパターンに応じて階層を自動で切り替えます。S3の汎用バケットではIntelligent-Tieringを既定のストレージクラスに指定できます。未設定の場合はS3 Standardが既定で、アップロードリクエストの指定が優先されます。このバケット設定自体に追加料金はありません。

:::note
判断が難しい場合は標準クラスから始めてください。アクセスパターンを分析した後、自動切り替えやライフサイクルポリシーを検討してください。
:::

:::caution
**アーカイブクラスの注意点** — 復元時間、取得料金、最低保存期間はクラスによって異なります。Google Cloud Archiveは別途復元せずに読み取れます。復旧時間の目標と早期削除の費用を確認してからクラスを選んでください。
:::

## 主な違い

**AWS S3** — S3 APIを使うツールやアプリケーションと連携できます。

S3 Tables、S3 Metadata、S3 Vectors、**S3 Annotations**など、ストレージ自体に分析・AI機能を内蔵する方向へ進化しています。S3 TablesはPutRows APIでIcebergテーブルへ行を直接ストリーミング取り込みでき、汎用バケットではGetPartでマルチパートアップロードの個々のパートをアップロード完了前にも読み取れます。 S3 Vectorsはリクエストを [サーバーアクセスログ](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html) に記録し、同じアカウントとリージョンの汎用バケットに配信できます。

S3 Metadataでは、10億オブジェクトを超えるバケットに適用されていたlive inventoryの月次維持料金が廃止されました。S3 Annotationsはオブジェクトのバージョンにカスタムメタデータを付与します。S3 Metadataのannotationテーブルを有効にすると、Athenaなどからクエリできます。

**Azure Blob Storage** — Blob StorageとData Lake Storage Gen2が同一のストレージアカウントで統合されます。階層的な名前空間(フォルダ構造)をサポートし、ビッグデータワークロードでのファイル管理が容易です。Microsoft Fabricとの統合により、分析パイプラインの構成が簡単になります。 [IPv6サポート](https://learn.microsoft.com/azure/storage/common/storage-ipv6-endpoints) はパブリックプレビューで、専用のIPv6パブリックエンドポイントを使用します。

**Google Cloud Cloud Storage** — Multi-regionとDual-regionでは複数のリージョンに自動で複製されます。Autoclassでストレージクラスを自動切り替えでき、Google Cloud Lakehouse（旧BigLake）のテーブルをBigQueryからクエリできます。

**OCI Object Storage** — S3互換APIに対応し、Auto-Tieringでアクセスパターンに応じてStandardとInfrequent Accessを自動で切り替えます。OCIのパブリックインターネットへのデータ送信は、月間最初の10 TBが無料です。

## 何を選ぶべきか

| こういう場合 | これを選択 |
| --- | --- |
| S3互換APIのエコシステムを最大限活用したいとき | AWS S3 |
| ビッグデータ + 階層的な名前空間(フォルダ構造)が必要なとき | Azure Data Lake Storage Gen2 |
| 別途の設定なしにマルチリージョン自動複製を望むとき | Google Cloud Cloud Storage(Multi-region) |
| ストレージクラスの自動切り替えを望むとき | AWS S3 Intelligent-Tiering、Azure Blob Storage Smart tier、Google Cloud Autoclass、OCI Auto-Tiering |
| 大量のインターネット向けデータ送信のコストを比較するとき | OCI Object Storageなどの無料枠と超過料金を確認 |
| オブジェクトストレージから直接SQL分析をしたいとき | AWS Athena + S3またはGoogle Cloud BigQuery External Tables |

:::caution
**転送とリクエストの料金を確認してください。** アップロードにも書き込みリクエスト料金がかかる場合があります。インターネットへの送信費用は、転送経路、送信元リージョン、月間使用量から見積もってください。

最新の料金は各ベンダーの公式価格表を確認してください。
:::

## 活用パターン

| ユースケース | 説明 | なぜオブジェクトストレージなのか |
| --- | --- | --- |
| 静的Webホスティング | SPA、静的サイトの配信 | CDNオリジンとして利用 |
| データレイク | 原本データの保存場所 | スキーマ不要、低コストな大容量、多様なフォーマット |
| ログ/イベントアーカイブ | 監査ログ、イベントストリームの保存 | ライフサイクルポリシーによる自動アーカイブ |
| ML学習データ | 画像、テキスト、特徴量ストア | 大容量の非構造化データ、並列読み取り |
| バックアップ/DR | DBスナップショット、システムイメージ | 複製オプションで別リージョンにコピーを保持 |
| メディア保存/ストリーミング | 動画、画像の原本 | 大容量、CDNオリジン、トランスコーディングパイプラインの入力 |

:::note
データレイク上での分析サービスは[データ分析サービス](../../database/analytics/)を、ETL/ELTパイプラインの構成は[データパイプライン](../../database/data-pipeline/)を、イベントトリガーベースの処理は[サーバーレス](../../compute/serverless/)を参照してください。
:::

## オブジェクトストレージの進化

レイクハウスではオブジェクトストレージ上のテーブルをクエリできます。

### レイクハウスパターン

オブジェクトストレージに原本データをそのまま置き、テーブルフォーマット(Iceberg、Delta Lake、Hudi)で構造化することで、別途のデータウェアハウスなしに直接SQLクエリを実行します。

**メダリオンアーキテクチャ(Bronze/Silver/Gold):**

- **Bronze** — 原本のまま(JSON、CSV、Parquetが混在)。ライフサイクルポリシーによる自動アーカイブ
- **Silver** — 精製/変換されたデータ(Parquet、スキーマ適用)
- **Gold** — ビジネス集計/マート(即座に分析可能)

### イベントドリブンパイプライン

オブジェクトのアップロード時にイベントをトリガーし、変換/分析を自動実行します。

| ベンダー | トリガー | 処理 |
| --- | --- | --- |
| AWS | S3 Event Notifications | Lambda、EventBridge経由のStep Functions |
| Azure | Blob Storageイベント (Event Grid) | Functions、Data Factory |
| Google Cloud | Cloud Storageイベント (Eventarc) | Cloud Run functions |
| OCI | OCI Events | OCI Functions |

### ベンダー別データプラットフォームサービス

| 機能 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **データレイク** | S3 + Lake Formation | Data Lake Storage Gen2 + Fabric | Cloud Storage + Google Cloud Lakehouse | OCI Object Storage + Oracle AI Data Platform |
| **テーブル保存 (Iceberg)** | S3 Tables (PutRowsによる直接ストリーミング取り込み) | Fabric OneLake (Icebergテーブルへのショートカット) | Google Cloud Lakehouse (Iceberg) | Oracle AI Data Platform (OCI Object Storageを利用) |
| **メタデータ管理** | S3 Metadata (live inventory) | Blob Index Tags (ユーザー定義) | Storage Insightsインベントリレポート | — |
| **ベクトル保存/検索** | S3 Vectors(GA) | AI Search + Blob連携 | BigQuery Vector Index | Autonomous AI Vector Database |
| **SQL直接クエリ** | Athena | Synapse、Query Acceleration | BigQuery External Tables | OCI Data Flow (Spark) |

:::note
クエリエンジンが対応する形式とアクセス方法を確認してください。
:::

## よくある間違い

- **ライフサイクルポリシー未設定** — ライフサイクルポリシーなしで運用すると、古いデータが高コストなストレージクラスに留まり続け、不要なコストが積み上がります。
- **パブリックアクセスの放置** — バケット/コンテナのパブリックアクセスをブロックしないと、機密データがインターネットに露出する可能性があります。
- **復旧設定の確認漏れ** — バージョン管理、ソフト削除、バックアップの復旧範囲を確認してください。

## チェックリスト

- [ ] ライフサイクルポリシー(Lifecycle Policy)を設定し、古いデータを自動的に切り替え/削除しているか
- [ ] パブリックアクセスのブロック(Block Public Access)を有効化したか
- [ ] バージョニングまたはクロスリージョン複製を有効化したか
- [ ] サーバー側暗号化(SSE)が適用されているか

## 参考資料

### AWS

- [Amazon S3ドキュメント](https://docs.aws.amazon.com/ko_kr/s3/)
- [Amazon S3ストレージクラス](https://docs.aws.amazon.com/ko_kr/AmazonS3/latest/userguide/storage-class-intro.html)
- [S3 Intelligent-Tiering](https://docs.aws.amazon.com/ko_kr/AmazonS3/latest/userguide/intelligent-tiering.html)
- [S3 Tablesドキュメント](https://docs.aws.amazon.com/ko_kr/AmazonS3/latest/userguide/s3-tables.html)
- [S3 Metadataドキュメント](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html)
- [AWS Lake Formationドキュメント](https://docs.aws.amazon.com/ko_kr/lake-formation/)
- [Amazon Athenaドキュメント](https://docs.aws.amazon.com/ko_kr/athena/)

### Azure

- [Azure Blob Storageドキュメント](https://learn.microsoft.com/ko-kr/azure/storage/blobs/)
- [Azure Blobアクセス層](https://learn.microsoft.com/ko-kr/azure/storage/blobs/access-tiers-overview)
- [Data Lake Storage Gen2ドキュメント](https://learn.microsoft.com/ko-kr/azure/storage/blobs/data-lake-storage-introduction)
- [Azure Synapse Analyticsドキュメント](https://learn.microsoft.com/ko-kr/azure/synapse-analytics/)
- [Microsoft Fabricドキュメント](https://learn.microsoft.com/ko-kr/fabric/)

### Google Cloud

- [Google Cloud Storageドキュメント](https://cloud.google.com/storage/docs)
- [Cloud Storageクラス](https://cloud.google.com/storage/docs/storage-classes)
- [Autoclassドキュメント](https://cloud.google.com/storage/docs/autoclass)
- [Google Cloud Lakehouseドキュメント](https://docs.cloud.google.com/lakehouse/docs)
- [BigQuery External Tables](https://cloud.google.com/bigquery/docs/external-data-cloud-storage)

### OCI

- [OCI Object Storageドキュメント](https://docs.oracle.com/en-us/iaas/Content/Object/home.htm)
- [OCI Object Storageストレージティア](https://docs.oracle.com/en-us/iaas/Content/Object/Concepts/understandingstoragetiers.htm)
