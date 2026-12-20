---
title: "データ分析プラットフォーム"
description: "データウェアハウス、データレイクハウス、分析プラットフォームをベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

:::note[前提知識と関連ドキュメント]
トランザクションデータベースの選択は、[マネージドRDB](../../database/managed-rdb/)、[NoSQL](../../database/nosql/)を先に参照してください。データ収集・変換は[データパイプライン](../../database/data-pipeline/)と連携します。本ドキュメントは、大規模集計・BI・データウェアハウスなどの分析(OLAP)ワークロードに焦点を当てます。
:::

### OLTP vs OLAP — なぜ分離するのか

運用データベース([管理型RDB](../../database/managed-rdb/)、[NoSQL](../../database/nosql/))はトランザクション処理(OLTP)に最適化されています。大量データを集計・分析するには別途の分析プラットフォーム(OLAP)が必要です。

**例え:** 運用DBは店舗のレジ(高速な個別取引処理)であり、ウェアハウスは本社の経営分析チーム(全店舗のデータを集めてトレンド分析)です。レジで経営分析を行うと行列が長くなります。

運用DBで大量の集計クエリを実行すると:
- トランザクション処理性能の低下(注文が遅くなる)
- 正規化されたスキーマでは分析クエリのJOINが数十個 → 遅く複雑
- そのため運用DB → ETL → 分析専用DB(ウェアハウス)に分離

| 区分 | OLTP(運用DB) | OLAP(分析プラットフォーム) |
| --- | --- | --- |
| **目的** | 個別トランザクション処理(注文、決済) | 大量データ集計・分析(売上トレンド、ユーザー行動) |
| **クエリパターン** | 少量行の読み書き(ミリ秒単位) | 大量行のスキャン・集計(秒〜分単位) |
| **データサイズ** | GB〜TB | TB〜PB |
| **スキーマ** | 正規化(3NF) | 非正規化(Star/Snowflake)またはスキーマレス |

## ベンダー別分析プラットフォーム比較

| ベンダー | データウェアハウス | 特徴 | 課金モデル |
| --- | --- | --- | --- |
| AWS | [Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html) | クラスタベース + Serverlessオプション。S3データを直接クエリ(Spectrum) | ノード時間またはRPU(Serverless) |
| Azure | [Azure Synapse Analytics](https://learn.microsoft.com/azure/synapse-analytics/) · [Microsoft Fabric](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview) | SynapseはSQLとSpark。Fabric Data WarehouseはOneLakeベース。Synapse Data Explorerは2025-10-07に終了 | Synapse: DWU(専用)またはクエリデータ処理量(サーバーレス)。Fabric: 容量 |
| Google Cloud | [BigQuery](https://cloud.google.com/bigquery/docs) | 完全サーバーレス。インフラ管理不要。ML内蔵(BQML) | クエリスキャン量またはスロット(容量予約) |
| OCI | [Autonomous AI Lakehouse](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/about-autonomous-database-workloads.html) | Autonomous Data Warehouseの後継ワークロード。Icebergなどのオープンフォーマット。自動チューニング | ECPU |

### 主な違い

**BigQuery(Google Cloud)** — 完全サーバーレスでクラスタ管理が不要です。クエリスキャンデータ量に基づく課金であり、BigQuery MLによりSQLベースのML学習をサポートします。Geminiモデルを生成AI関数で直接利用でき（対応モデルは[公式文書](https://docs.cloud.google.com/bigquery/docs/generative-ai-overview)で確認）、Conversational Analytics（GA）で自然言語データ分析が可能です。MCP（Model Context Protocol）統合でエージェントベースの分析ワークフローを構築できます。 クロスクラウド接続(GA)により、すべてのBigQueryリージョンからAWS、Azure、Salesforce Data 360のデータをクエリできます。[リリースノート](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

BigQuery Storage API `v1beta1` は2027年8月31日に終了します。利用中のクライアントは `v1` に移行してください。 2026年11月20日以降、このバージョンにアクセスできるのは、2026年3月1日から8月31日までに利用実績のあるプロジェクトに限られます。 [公式文書](https://docs.cloud.google.com/bigquery/docs/release-notes#November_25_2026)

**Redshift(AWS)** — クラスタベースとServerlessオプションの両方を提供します。S3のデータをRedshift Spectrumで直接クエリでき、データレイクとの統合が容易です。ServerlessではAI駆動の自動スケーリングが新規ワークグループのデフォルトとなりました（2026.04）。3年予約（Serverless Reservations）でコスト削減が可能です。

Redshift Serverlessで同じネームスペースにスナップショットを復元すると、zero-ETLとS3イベント統合が自動で保持されます（2026.07）。プロビジョンドクラスタや別ネームスペースへの復元は対象外です。[Serverless express configuration](https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/)はRedshift Serverlessに対応する商用リージョンで提供されています（2026年12月）。エンドポイントのアイドル時は課金されません。RedshiftはApache Icebergテーブルの[複数ステートメントトランザクション、書き込み競合の自動解決、タイムトラベル](https://aws.amazon.com/about-aws/whats-new/2026/11/redshift-time-travel-multi-statement/)をサポートします（2026年11月）。

**SynapseとFabric(Azure)** — Azure Synapse AnalyticsはSQL分析とApache Sparkを提供します。サーバーレスSQLエンドポイントでデータレイクをクエリでき、Power BIと統合されます。Synapse Data Explorer(Preview)は2025年10月7日に終了し、MicrosoftはFabric Eventhouseへの移行を案内しています。Fabric Data Warehouseはコンピューティングとストレージを分離し、Deltaテーブルで保存します。

Microsoft Fabric内のサーバーレスPostgreSQLである[Fabric HorizonDB](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498)はパブリックプレビューです。[Fabric Apps](https://learn.microsoft.com/en-us/fabric/apps/overview)はRayfin SDKでFabric上にデータアプリを作ります。リリース状態は公式ソースが分かれます。2026年11月のAzureブログは一般提供とし、[Fabric What's New](https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new)はRayfin SDKバックエンドをプレビューと表示します。[Microsoft Copilotによるアプリ作成の統合](https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/)はFrontierパブリックプレビューです（2026年11月）。

**Autonomous AI Lakehouse(OCI)** — Autonomous Data Warehouseの後継ワークロードで、Oracle Databaseベースの自動チューニングとApache Icebergなどのオープンフォーマットをサポートします。新規作成時のコンピュートはECPUです。Oracleは[Snowflake AI Data Cloud](https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/)をOCIのファーストパーティサービスとして提供する予定であると発表しました（2026年10月）。

## データレイク vs データウェアハウス vs レイクハウス

| アーキテクチャ | 特徴 | 適した場合 |
| --- | --- | --- |
| **データレイク** | 生データをそのまま保存(S3/ADLS/GCS)。スキーマオンリード | 多様な形式の大量データ保存、ML学習データ |
| **データウェアハウス** | 整形されたデータを構造化して保存。スキーマオンライト | 定型データ分析、BIレポート、ダッシュボード |
| **レイクハウス** | レイクの上にウェアハウス機能を追加(Delta Lake、Iceberg) | 両者を統合したい場合 |

ベンダー別レイクハウスアプローチ:

| ベンダー | レイクハウスアプローチ |
| --- | --- |
| AWS | S3 + Glue Catalog + Redshift Spectrum + Athena(Apache Icebergサポート)。RedshiftのIceberg機能と、GlueのSnowflake・Databricksカタログ連携は2026年11月に発表。DuckDBを利用するAthenaはプレビュー（2026年12月、ワークグループで選択）。EMRとRedshiftのDuckDBは予定。 |
| Azure | ADLS Gen2 + Synapse + Delta Lake。新規レイクハウスはMicrosoft Fabric OneLake。Azure Databricksの [Private network gateway](https://learn.microsoft.com/en-us/azure/databricks/security/network/serverless-network-security/private-network-gateway)（GA、Premium）はサーバーレスコンピューティングを顧客VNetのリソースに接続 |
| Google Cloud | GCS + BigQuery。外部テーブルはBigLakeテーブル（製品名BigLakeはGoogle Cloud Lakehouseに変更）。[Managed Service for Apache Spark](https://docs.cloud.google.com/managed-spark/docs/release-notes#December_10_2026) のサーバーレスランタイム1.2.93および2.2.93では、BigQueryコネクタの完全なクエリプッシュダウンを廃止。リネージの転送先として `datacatalog` または `kinesis` を明示したワークロードは `gcplineage` への移行が必要 |
| OCI | Object Storage + Autonomous AI Lakehouse + OCI Data Flow(Spark) |

- **AWS** — RedshiftはIcebergの複数ステートメントトランザクションとタイムトラベルをサポートします（2026年11月）。Glue Data CatalogはSnowflake Horizon CatalogとDatabricks Unity Catalogの連携を発表しました（2026年11月）。 Glue 6.1とEMR 8.2はSQLパイプラインの各段階に [Icebergマテリアライズドビュー](https://aws.amazon.com/about-aws/whats-new/2026/12/iceberg-materialized-views-for-data-pipelines/) を使用でき、射影、フィルター、内部結合を増分更新できます。
- **AWS** — [DuckDBを利用するAthena](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb/)はワークグループで選べるプレビューです（2026年12月）。EMRとRedshiftへのDuckDB導入は[計画段階](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/)です。

## BI可視化ツール

分析結果を人が見るにはBI(Business Intelligence)ツールが必要です。

| ベンダー | BIツール | 特徴 |
| --- | --- | --- |
| AWS | [AWS Quick Sight](https://aws.amazon.com/quick/) | AWS Quick傘下のBI機能(旧QuickSight)。AIエージェントベースの自然言語クエリ、ダッシュボード、分析。Quick Desktopアプリからもアクセス可能 |
| Azure | [Power BI](https://learn.microsoft.com/en-us/power-bi/fundamentals/power-bi-overview) | Excel連携、Copilot統合、Microsoft FabricのBIワークロード |
| Google Cloud | [Looker](https://cloud.google.com/looker) / [Data Studio](https://docs.cloud.google.com/data-studio/welcome) | LookMLベースのセマンティックレイヤー。Data Studio（旧Looker Studio）は無償版を提供 |
| OCI | [Oracle Analytics Cloud](https://docs.oracle.com/en/cloud/paas/analytics-cloud/) | Oracleネイティブ。対話型可視化とレポート・ダッシュボード |
| 3rd party | Tableau、Metabase、Apache Superset | ベンダー中立、マルチクラウド環境で有用 |

BIツールが重要な理由:
- SQLを知らないビジネスユーザーもデータ活用が可能
- ダッシュボードでリアルタイムモニタリング
- セルフサービス分析 → データチームのボトルネック解消

## 選択基準

| 基準 | 推奨 |
| --- | --- |
| インフラ管理の最小化 + クエリベース課金 | BigQuery |
| 既存AWSデータレイク(S3)との統合 | Redshift + Spectrum |
| SQL + Spark + BI統合プラットフォーム | Synapse / Microsoft Fabric |
| Oracle DBワークロード + 自動チューニング | OCI Autonomous AI Lakehouse |
| コスト予測可能性(固定容量) | Redshiftクラスタ / BigQueryスロット予約 |
| 断続的な分析(コスト最小化) | BigQueryオンデマンド / Redshift Serverless / Synapseサーバーレス |

## よくある間違い

- **運用DBで直接分析クエリを実行** — OLTPとOLAPを分離しないと分析クエリがトランザクション処理性能を低下させます。必ず分析専用プラットフォームに分離してください。
- **クエリスキャン量ベースの課金でSELECT *を乱用** — BigQueryなどスキャン量課金モデルで必要なカラムのみを指定しないと、スキャン量が増えてコストが大きくなります。
- **データレイクにガバナンスなしでデータを蓄積** — スキーマ管理、アクセス制御、データカタログなしで蓄積すると「データスワンプ(Data Swamp)」になります。

## チェックリスト

- [ ] OLTP(運用)とOLAP(分析)のワークロードが物理的に分離されているか
- [ ] 分析プラットフォームの課金モデル(スキャン量/スロット/ノード)を理解し、コスト上限を設定したか
- [ ] データカタログとアクセス制御ポリシーが構成されているか

## 参考資料

### AWS

- [Amazon Redshift ドキュメント](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html)
- [AWS Quick ドキュメント](https://docs.aws.amazon.com/quick/latest/userguide/what-is.html)
- [AWS Quick Desktop ダウンロード](https://aws.amazon.com/quick/download/)

### Azure

- [Azure Synapse Analytics ドキュメント](https://learn.microsoft.com/azure/synapse-analytics/)
- [Microsoft Fabric ドキュメント](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview)

### Google Cloud

- [Google BigQuery ドキュメント](https://cloud.google.com/bigquery/docs)

### OCI

- [Oracle Autonomous AI Lakehouse](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/about-autonomous-database-workloads.html)

### 標準とコミュニティ

- [Apache Iceberg](https://iceberg.apache.org/)
- [Delta Lake](https://delta.io/)
