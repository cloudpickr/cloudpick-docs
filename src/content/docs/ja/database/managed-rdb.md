---
title: "管理型RDB"
description: "管理型RDBとクラウドネイティブDBの違い、HA構成、PITRをベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

オンプレミスでデータベースを運用するには、サーバー設置、OSパッチ、DBエンジンのインストール、バックアップ設定、レプリケーション構成、フェイルオーバーをすべて自分で行う必要があります。**管理型RDB**は、この運用負担をベンダーが代行し、ユーザーはデータとクエリのみに集中できるようにします。

:::note
AWS RDSをご存知の方向けに: AzureはAzure SQL/Flexible Server、Google CloudはCloud SQL、OCIはAutonomous Databaseです。
:::

### DBAの役割の変化

| 領域 | オンプレミスDBA | 管理型RDB環境 |
| --- | --- | --- |
| OS/パッチ管理 | 自ら実施 | ベンダーが処理 |
| バックアップ/復旧 | スクリプト作成、テスト | 自動バックアップ + PITR内蔵 |
| HA/レプリケーション構成 | 自ら設計・運用 | マルチAZチェックボックス |
| 性能チューニング | クエリ + インフラ両方 | **クエリ/スキーマ最適化に集中** |
| 容量計画 | ディスク購入・拡張 | オンライン拡張または自動拡張 |

:::caution
特別な理由がなければ管理型を優先的に選択してください。VMに直接インストールするケースは、「管理型がサポートしていないエンジン/バージョン」「OSレベルのアクセスが必要」「BYOLライセンスコスト削減」など明確な要件がある場合です。
:::

:::note
DB選択後の運用 — スケーリングパターン、クエリ性能、キャッシュ、HA、バックアップ — は[データベース運用](../../database/operations/)を参照してください。
:::

## 製品比較

### 汎用管理型RDB

| ベンダー | 製品 | タイプ | サポートエンジン |
| --- | --- | --- | --- |
| AWS | RDS | 管理型 | MySQL、PostgreSQL、MariaDB、Oracle、SQL Server、IBM Db2。[Blue/Greenデプロイ](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-rds-blue-green-encryption-changes/)によりMySQL・PostgreSQL・MariaDB（Aurora含む、Global Database除く）の未暗号化DB暗号化およびKMSキーの最小ダウンタイム変更に対応（2026.12） |
| AWS | Aurora | **ネイティブ** | MySQL/PostgreSQL互換。独自設計の分散ストレージ。Aurora PostgreSQL Limitless Database（自動水平シャーディング、GA）対応 |
| AWS | Aurora DSQL | **ネイティブ** | PostgreSQL互換の分散SQL。サーバーレス。単一リージョン99.99%・マルチリージョン99.999%の可用性設計。GA（2025.05）。CDC対応GA（2026.07）。監査ロギングGA（2026.11）。[SAVEPOINT](https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-dsql-savepoints/)対応GA（2026.12；直列化エラーSQLSTATE 40001は全トランザクションのロールバックが必要） |
| Azure | Azure SQL Database / SQL Managed Instance | 管理型 | SQL Serverベース。Database AgentsはPreview（Fabric Database Hub、手動対応が必要） |
| Azure | Azure Database for MySQL/PostgreSQL（Flexible Server） | 管理型 | オープンソースエンジン管理型。PostgreSQLはElastic Clusters（Citusベースの水平シャーディング）、Premium SSD v2の割合ベースストレージ自動拡張（GA、2026.12）、PITRバックアップ不変性（Preview、2026.11；有効化後は無効化不可・Elastic Clusters非対応）、PostgreSQL 19向けAI拡張スタック（azure_ai・pg_diskann・Apache AGE・pgvector；Preview、2026.12、Flexible Server限定）、Database Agents限定Preview（VS Code、承認が必要）に対応 |
| Azure | Azure HorizonDB | **ネイティブ** | PostgreSQL互換。コンピューティング・ストレージ分離の分散ストレージ。ベクトルインデックス（pgvector・DiskANN）内蔵。GA（2026.11） |
| Google Cloud | Cloud SQL | 管理型 | MySQL、PostgreSQL、SQL Server。Cloud SQL for MySQLブルーグリーンデプロイGA（2026.11） |
| Google Cloud | AlloyDB | **ネイティブ** | PostgreSQL互換。独自設計。ベクトル検索内蔵。AlloyDB Omni（K8s Operator 1.9.0 GA）でオンプレミス/マルチクラウドデプロイ対応。PostgreSQL 18互換。AlloyDB Express（PostgreSQL 18、scale-to-zero・最初の12か月間の月次無料枠）Preview（2026.11） |
| OCI | Autonomous AI Database | **ネイティブ** | Oracle DBベース。自動チューニング/パッチ/スケーリング |
| OCI | MySQL HeatWave / OCI Database with PostgreSQL | 管理型 | MySQL（OLTP + OLAP統合処理）およびPostgreSQLの管理型サービスを提供 |

### クラウドネイティブDBとは

一般的な管理型(RDS、Cloud SQL)は既存のDBエンジンをそのまま使用しつつ運用のみを自動化したものです。Aurora、AlloyDBのような**クラウドネイティブDB**は、ストレージ層を独自設計しており根本的に異なるアーキテクチャを持ちます。

| 項目 | 一般管理型 | クラウドネイティブ |
| --- | --- | --- |
| **ストレージ** | インスタンスに接続されたブロックディスク | コンピューティングと分離された分散ストレージ |
| **レプリケーション** | 別インスタンスにデータ全体をコピー | ストレージ自体がマルチAZレプリケーション |
| **リードレプリカ追加** | データコピーが必要(遅い) | 同一ストレージ共有(速い) |
| **フェイルオーバー** | 待機インスタンスに切り替え(数十秒) | 新しいコンピューティング接続(数秒) |
| **容量** | 初期ディスクサイズを指定し、製品によって自動拡張に対応 | 自動拡張 |

:::note
2026年10月の発表によると、RDS for OracleとSQL Serverでは、最大上限を設定して追加ストレージボリュームにも自動拡張を適用でき（[AWS公式発表](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-rds-oracle-sqlserver-autoscaling-additional-storage-volumes/)）、2026年12月からは追加ストレージボリュームを使用するDBインスタンスでもクロスリージョン自動バックアップ（cross-Region automated backups）を正式サポートしています。
:::

### グローバル分散DB

リージョンを越えて世界中にデータを分散し、各リージョンで読み書きが可能なDBです。一般的な管理型の「クロスリージョンリードレプリカ」とは異なり、**マルチリージョン書き込み**をサポートするサービスがあります。

| タイプ | ベンダー | 製品 | マルチリージョン書き込み | 一貫性 |
| --- | --- | --- | --- | --- |
| **RDB** | AWS | Aurora Global Database | — (読み取りのみ分散、書き込みは単一リージョン) | 強い一貫性(プライマリ) |
| **RDB** | AWS | Aurora DSQL | サポート（アクティブ-アクティブ マルチリージョン） (3つのリージョンすべてで読み書きできる three-active 構成に対応) | 強い一貫性（分散トランザクション） |
| **RDB** | Google Cloud | Spanner（GoogleSQL / PostgreSQLインターフェース） | サポート | 強い一貫性(グローバルトランザクション) |
| **NoSQL** | Azure | Cosmos DB | サポート | 5段階のレベル選択可能 |
| **NoSQL** | AWS | DynamoDB Global Tables | サポート | 結果整合性（MREC）または強い一貫性（MRSC） |
| **RDB** | OCI | Autonomous Data Guard / Globally Distributed Autonomous AI Database | Autonomous Data Guardは単一リージョン書き込み（クロスリージョンレプリケーション）、Globally Distributedはリージョン間のシャード配置に対応 | 強い一貫性（プライマリ / シャード単位） |

### グローバルDBが難しい理由

リージョン間のデータ同期は物理法則(光の速度)に制約されます。大陸間RTTは数百msに達するため、すべての書き込みを同期的にレプリケーションすると性能が大きく低下します。

| トレードオフ | 説明 |
| --- | --- |
| **強い一貫性 + マルチリージョン書き込み** | Spanner、Aurora DSQL、DynamoDB Global Tables（MRSC）が対応。リージョン間の書き込み遅延とコストを考慮 |
| **結果整合性 + マルチリージョン書き込み** | DynamoDB Global Tables（MREC）、Cosmos DB。競合解決戦略が必要 |
| **強い一貫性 + 単一リージョン書き込み** | Aurora Global DB。読み取りのみ分散。最もシンプルだが書き込み遅延が存在 |

:::caution
グローバルDBはコストが高く設計が複雑です。ほとんどのワークロードは以下の順序で検討してください:
1. 単一リージョンで十分か?(CDN + APIキャッシングで読み取り遅延を解決)
2. 読み取りのみ分散すればよいか?(クロスリージョンリードレプリカ)
3. 書き込みも分散する必要があるか?(グローバルDB — 競合解決/一貫性のトレードオフを受け入れる必要あり)
:::

## 主な違い

**AWS Aurora** — MySQL/PostgreSQL互換。ストレージが3つのAZに6つのコピーとして自動レプリケーションされます。Aurora Serverlessでアイドル時にコンピュートコスト0が可能（ストレージは別途課金）。Aurora PostgreSQLでは、データベースブランチング（Preview、2026.12；PostgreSQL 17以上、ブランチのコンピューティングと変更データ量に課金）、Amazon S3 Tablesへの継続的レプリケーション統合（Preview、2026.12；PostgreSQL 16.4・17.4・18.3以上）、共有クラスター内のマルチテナント分離向けdata groups（Preview、2026.12；Amazon RDS Database Preview環境のPostgreSQL 19 beta 4限定）を提供します。Aurora MySQL（Aurora MySQL 8.4・一部リージョン限定）およびAurora PostgreSQL（Amazon RDS Database Preview環境のPostgreSQL 19.0限定）では、複数クラスターを一元管理・ルーティングするdatabase cluster groups（Preview、2026.12）を提供します。

**Azure SQL Database** — SQL Serverベース。既存のSQL Serverワークロードを最も容易にマイグレーションできます。Hyperscaleティアで単一DB 128TB（エラスティックプール100TB）まで拡張でき、アクティブgeoレプリカを最大4つまで構成できます（GA、2026.11）。SSMS 22以降で評価・プール構成・BACPAC移行を統合する[Hyperscaleアップグレード機能](https://learn.microsoft.com/ssms/migrate/upgrade-to-azure-sql-hyperscale)はPreviewで提供されており（2026.12）、200GBを超えるDBにはAzure DMSの使用が必要です。Pythonの[mssql-python](https://techcommunity.microsoft.com/blog/sqlserver/mssql-python-1-19-and-1-20-native-vectors-table-valued-parameters-retries-and-ca/4583441)とNode.jsの[tedious](https://techcommunity.microsoft.com/blog/sqlserver/native-vector-support-in-tedious-for-node-js/4583440)はベクトルデータ型のネイティブ読み書きに対応します（GA、2026.12）。Azure SQL Managed InstanceのNext-gen General Purposeティアはゾーン冗長をサポートしており（GA、2026.11）、提供可否はリージョンごとのAzure Elastic SAN ZRS対応に依存します。サポート対象のパフォーマンス問題を検出・調査し対応ガイドを提供するDatabase Agentsは、Fabric Database HubでPreviewとして提供されており、すべての変更は手動対応が必要です。Azure Database for PostgreSQL flexible server向けDatabase Agentsは、Visual Studio Codeで承認制の限定Previewとして提供されています。

**Azure HorizonDB** — PostgreSQL互換のクラウドネイティブDB（GA、2026.11）。コンピューティング・ストレージ分離アーキテクチャとゾーン回復力ストレージを標準で備え、pgvector・DiskANNベクトルインデックス、Microsoft Foundry連携、Terraform（`azurerm`プロバイダー）によるネイティブプロビジョニング（GA、2026.12）をサポートします。

**Google Cloud AlloyDB** — PostgreSQL互換。ベクトル検索が内蔵されており、AIワークロードとの統合が強みで、PostgreSQL 17以降では`ai.analyze_sentiment`などのSQL内蔵AI関数とスマートバッチング（smart batching）高速化をサポートします（GA、2026.11）。[最適化されたAI関数](https://docs.cloud.google.com/alloydb/docs/release-notes#December_22_2026)が一般提供されています（GA、2026.12）。既定では、最初の`ai.if()`クエリと同じモデルを要求する並行クエリは、プロキシモデルの学習を最大60秒待ちます。AlloyDB Omniにより、オンプレミスやマルチクラウド（GDC含む）環境にもデプロイ可能で、PostgreSQL 18互換と透過的データ暗号化（TDE）をサポートします。迅速なプロトタイピングやエージェントワークフロー向けのAlloyDB Expressは、アイドル時のscale-to-zeroと最初の12か月間の月次無料枠を提供します（Preview、2026.11；PostgreSQL 18限定）。

**OCI Autonomous AI Database** — Oracle DBベース。自動チューニング、自動パッチ、自動スケーリング。Autonomous AI Database Serverlessでは、RAG・ベクトル類似検索と埋め込みモデル管理を支援するAutonomous AI Vector Databaseも提供しています（2026.11リリース）。MySQL HeatWaveによるOLTP+OLAP統合処理に対応し、OCI Database with PostgreSQLも管理型で提供しています。

## Database@Cloud

Oracleは自社データベースを競合他社のデータセンター内に直接配置する戦略を推進しています。

| サービス | 配置場所 | 特徴 |
| --- | --- | --- |
| [Oracle Database@Azure](https://www.oracle.com/cloud/azure/) | Azure DC | Azure Portalからネイティブプロビジョニング。Oracle AI Database@Azureとして提供され、単一OCIテナンシへの同一Azureテナント内複数プライベートオファー・Azureサブスクリプション連携に対応（GA、2026.10；1サブスクリプションにつきプライベートオファー1件） |
| [Oracle Database@AWS](https://www.oracle.com/cloud/aws/) | AWS DC | AWSコンソールから直接プロビジョニング。Oracle AI Database@AWSにリブランディング。対応リージョンおよびサービス別の利用可能物理ゾーンは継続的に拡大しており、最新一覧は[公式リージョン可用性ドキュメント](https://docs.oracle.com/en-us/iaas/Content/database-at-aws/oaaws-regions.htm)を参照 |
| [Oracle Database@Google Cloud](https://www.oracle.com/cloud/google/) | Google Cloud DC | Google Cloudコンソールから直接使用。Oracle AI Database@Google Cloudとして提供され、Google Cloudデータセンター内のOCI管理ExadataインフラおよびAutonomous AI Databaseに対応 |

アプリとDBが同一データセンターにあるため、レイテンシ最小化、イグレスコストなし、データ主権の充足が可能です。

## いつ何を選ぶか

| 状況 | 推奨 |
| --- | --- |
| MySQL/PostgreSQL + 高可用性 + 自動ストレージ拡張 | AWS Aurora |
| 既存SQL Serverワークロードのマイグレーション | Azure SQL Database |
| PostgreSQL + AI/ベクトル検索統合 | Google Cloud AlloyDB、Azure HorizonDB |
| Oracle DB + 自動チューニング/パッチ | OCI Autonomous AI Database |
| アイドル時にコンピュートコスト0(開発/テスト) | Aurora Serverless、Azure SQL Serverless |
| OLTP + OLAP統合MySQL | OCI MySQL HeatWave |

## よくある間違い

- **シングルAZ配置** — プロダクションDBを単一AZに配置すると、そのAZ障害時にサービスが完全に停止します。Multi-AZを必ず有効化してください。
- **バックアップの未テスト** — 自動バックアップを設定しても実際の復旧テストを行わないと、障害時に復旧が失敗したり想定より長くかかることがあります。
- **インデックスなしでの運用** — 適切なインデックスなしで運用すると、データ増加に伴いクエリ性能が急激に低下し、全テーブルスキャンによりDB負荷が増加します。

## チェックリスト

- [ ] Multi-AZ(または高可用性構成)を有効化したか
- [ ] 自動バックアップを設定し、復旧テストを実施したか
- [ ] スロークエリログを有効化しモニタリングしているか
- [ ] コネクションプーリング(RDS Proxy、PgBouncerなど)を設定したか

## 参考資料

### AWS

- [Amazon RDS ドキュメント](https://docs.aws.amazon.com/ko_kr/rds/)
- [Amazon Aurora ドキュメント](https://docs.aws.amazon.com/ko_kr/AmazonRDS/latest/AuroraUserGuide/)

### Azure

- [Azure SQL Database ドキュメント](https://learn.microsoft.com/ko-kr/azure/azure-sql/)
- [Azure Database for PostgreSQL ドキュメント](https://learn.microsoft.com/ko-kr/azure/postgresql/)
- [Azure HorizonDB ドキュメント](https://learn.microsoft.com/azure/horizondb/overview/overview)

### Google Cloud

- [Cloud SQL ドキュメント](https://cloud.google.com/sql/docs)
- [AlloyDB ドキュメント](https://cloud.google.com/alloydb/docs)

### OCI

- [OCI Autonomous Database ドキュメント](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/index.html)
- [OCI MySQL HeatWave ドキュメント](https://docs.oracle.com/en-us/iaas/mysql-database/index.html)
