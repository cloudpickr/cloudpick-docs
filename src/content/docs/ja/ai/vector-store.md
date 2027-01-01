---
title: "ベクトルストアとエンベディング"
description: "ベクトルストアの概念、ベンダー別比較、エンベディングモデルの選択について整理します。"
---

> 文書基準: 2026年10月

## 概要

:::note
**ベクトル・エンベディングが初めての方は** [AI入門](../../ai/getting-started/)のRAGセクションを先にお読みください。本文書(ベクトルストアの基礎)を読んだ後、チャンキング・リランキング・ハイブリッド検索などの高度な実装は[RAG高度パターン](../../ai/rag-patterns/)へと続きます。
:::

### こんな状況で役立ちます

- **社内文書ベースのチャットボット** — 「昨年の休暇ポリシーは何だったか?」に会社の文書を検索して答えさせる
- **製品FAQ自動応答** — 数百ページの製品マニュアルをもとに顧客問い合わせを処理
- **セマンティック検索** — 「安い宿」で検索した際に「コスパの良いホテル」「手頃な価格のペンション」も一緒に見つける
- **レコメンドシステム** — 似た商品・コンテンツ・ユーザーを自動でおすすめ

## ベクトルストアとは

### わかりやすく理解する

図書館の司書を思い浮かべてください。司書に「機械学習の本はありますか?」と尋ねると、タイトルに「機械学習」が入っていなくても似たテーマの本を探してくれます。「人工知能」「ディープラーニング」「AI基礎」といった本たちをです。

**ベクトルストアは、こうした司書の役割を果たすデータベース**です。文書の「意味」を記憶しておき、似た意味の文書を素早く見つけてくれます。

### 通常検索 vs ベクトル検索

| 方式 | 検索基準 | 例 |
| --- | --- | --- |
| **キーワード検索** | 解析された検索語と文書のトークンの一致 | 「手頃な宿」→「手頃」などの検索語に一致する文書 |
| **ベクトル検索**(ベクトルストア) | 意味が類似 | 「安い宿」→「コスパの良いホテル」「お得なペンション」も検索 |

## 動作方式

```mermaid
graph LR
    A[元データ<br/>文書、画像など] -->|変換| B[数値配列<br/>= ベクトル]
    B -->|保存| C[ベクトルストア]
    Q[ユーザーの質問] -->|変換| V[質問ベクトル]
    V -->|類似検索| C
    C -->|回答| R[関連文書を返却]
```

3行要約:
1. 元データ(テキスト、画像)を**数値配列(ベクトル)** に変換します。この過程を**エンベディング**と呼びます。
2. ベクトルをベクトルストアに保存します。
3. 質問も同じ方式でベクトル化し、**最も似ているベクトル**を探して元データを返します。

:::note
エンベディングモデルは入力を固定長の数値配列で表現します。検索ではベクトル間の距離や類似度スコアで結果を並べます。
:::

## どんな選択肢があるか

導入方法には、専用検索サービス、既存DBのベクトル機能、マネージドRAGパイプラインがあります。

### 1. 専用ベクトルストア

ベクトル検索に特化した製品です。大規模・高性能が必要な場合に使用します。

| ベンダー | 製品 | 特徴 |
| --- | --- | --- |
| AWS | [OpenSearch Serverless ベクトルエンジン](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vector-search.html) | スケーラブルなベクトル検索。NextGenコレクションはGA |
| AWS | [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html) | S3の耐久性 + 低コスト(GA 2025.12、多数のリージョンに対応 — [公式リージョン一覧](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html)) |
| Azure | [Azure AI Search](https://learn.microsoft.com/azure/search/vector-search-overview) | ベクトル + キーワード + セマンティックランキング統合 |
| Google Cloud | [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview) · [Agent Retrieval](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview) | Vector SearchはANNインデックスを提供。Agent Retrieval (GA、旧Vector Search 2.0) はデータとベクトルをまとめて保存・検索 |
| OCI | [Autonomous AI Vector Database](https://docs.oracle.com/en/cloud/paas/autonomous-vector-database/vecdb/autonomous-ai-vector-database.html) | ベクトル処理向けマネージドDB。SDK、REST、SQLをサポート |

S3 Vectorsのハイブリッド検索には `ENHANCED` インデックスが必要です。 [S3 Vectors hybrid search](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html)

### 2. 既存DBのベクトル拡張

対応バージョンとインデックスタイプを確認して、既存DBにベクトル検索を追加できます。

| ベンダー | 製品 | 特徴 |
| --- | --- | --- |
| AWS | [Aurora PostgreSQL (pgvector)](https://aws.amazon.com/about-aws/whats-new/2023/07/amazon-aurora-postgresql-pgvector-vector-storage-similarity-search/) | リレーショナル + ベクトルを1つのDBで |
| AWS | [ElastiCache for Valkey](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/search-features-limits.html) | ノードベースのValkey 8.2以降とServerlessの対応バージョンでベクトル検索 |
| Azure | [Cosmos DB ベクトル検索](https://learn.microsoft.com/azure/cosmos-db/vector-search) | グローバル分散 + ベクトル |
| Google Cloud | [AlloyDB (ベクトル検索)](https://docs.cloud.google.com/alloydb/docs/ai/vector-search-landing) | PostgreSQL互換、pgvectorとScaNNインデックスをサポート |
| Google Cloud | [Cloud SQL (pgvector)](https://docs.cloud.google.com/sql/docs/postgres/extensions#pgvector) | 簡単に始められる |

### 3. RAG自動パイプライン

マネージドRAGパイプラインは文書の取り込み、インデックス作成、検索をサポートします。エンベディングモデルと検索の設定はサービスによって異なります。

| ベンダー | 製品 | 特徴 |
| --- | --- | --- |
| AWS | [Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html) | 文書 → エンベディング → 保存 → RAGを自動化 |
| Azure | [Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/agentic-retrieval-overview) | ナレッジベース検索。Azure OpenAI On Your Dataは2026-10-14にサポート終了 |
| Google Cloud | [RAG Engine](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview) | 文書取り込み、エンベディング、検索を統合 |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm) | OCI Responses APIのFile Searchとマネージドベクトルストア |

## いつ何を選ぶか

| 状況 | 推奨される選択 |
| --- | --- |
| 初めて導入し、設定なしで素早く | RAG自動パイプライン(Bedrock Knowledge Basesなど) |
| 既にPostgreSQLを使用している | 既存DBのベクトル拡張(pgvector) |
| 大規模検索で目標の遅延や再現率を満たせない | 専用ベクトルストアまたは検索サービス (OpenSearch、Vector Search) |
| Oracle DBを使用している | Oracle AI Vector Searchのサポートを確認 |
| 超低遅延が必要(リアルタイムレコメンドなど) | Valkeyベースのインメモリ |

:::note
**最初はシンプルに始めましょう。** マネージドRAGや既存DBの拡張で遅延と再現率を測定し、専用検索サービスが必要か判断します。
:::

## 発展編: アルゴリズムと性能

ベクトルストアの性能を深く理解したり、チューニングが必要な際に知っておくとよい内容です。

### ANNアルゴリズム

全件比較はデータが増えるほど計算量が増えます。近似最近傍 (ANN) アルゴリズムは検索候補を絞って遅延を抑えますが、一部の最近傍を見落とすことがあります。

| アルゴリズム | 特徴 | 主な使用先 |
| --- | --- | --- |
| **HNSW** | 階層グラフベース | pgvector、OpenSearch、Azure AI Search、Neptune Analytics |
| **IVF** | ベクトルをクラスターに分割し、一部を検索 | pgvector (IVFFlat)、FAISS |
| **IVFPQ** | IVFと積量子化によるベクトル圧縮 | FAISS |
| **ScaNN** | Googleが開発。量子化を利用した近似検索 | Vector Search、AlloyDB |

### エンベディングの次元と保存容量

データ型が同じなら、次元数が増えると生のベクトルの保存容量が増えます。実際のインデックスサイズと検索時間は圧縮やインデックス設定にも依存します。

簡単な計算: 1,000,000件 × 1536次元 × 4バイト = **約6GB**

| ベンダー | モデル | 次元 | 特徴 |
| --- | --- | --- | --- |
| AWS | Titan Text Embeddings V2 | 256、512、1024 | Amazon Bedrockのテキストエンベディング |
| AWS | TwelveLabs Marengo 3.0 | 512 | マルチモーダル（動画・音声・画像）、Bedrock Managed KB、セグメントのタイムスタンプを返却 |
| Azure | text-embedding-3-large | 既定は3072、縮小可能 | OpenAIのテキストエンベディング |
| Google | Gemini Embedding 2 | 既定は3072、縮小可能 (MRL) | Geminiプラットフォームのマルチモーダルエンベディング |
| Cohere | Embed 4 | 256、512、1024、1536 | マルチモーダル、多言語、OCI/Bedrock |
| オープンソース | BGE-M3、multilingual-e5-large | 両モデルとも1024 | セルフホスティング可能 |

**選定基準:** 実際に検索する言語とデータでモデルを評価し、目標品質を満たす次元数を選びます。互換性のないモデルに移行する場合は、新しいモデルで文書とクエリをエンベディングし、文書インデックスを再構築します。

### ハイブリッド検索

ハイブリッド検索はベクトル類似性検索とBM25などのキーワード検索を組み合わせます。意味が近い結果と、製品コード (`SKU-12345`) のような正確な語句を含む結果をまとめて探すときに役立ちます。

:::note
ハイブリッド検索のベンダー別サポート方式、実装パターン、RRFアルゴリズムなどの詳細は[RAG高度なパターン](../../ai/rag-patterns/)を参照してください。
:::

## よくある間違い

- **最初から専用ベクトルストアを導入** — pgvectorやマネージドRAGで要件を満たせるか、先に測定します。
- **モデル移行時にインデックスとクエリのエンベディングが不一致** — 新しい文書インデックスを検証してから、クエリモデルとインデックスを同時に切り替えます。
- **メタデータフィルタリングを設計しない** — 権限ベースの文書フィルタリングやカテゴリフィルタなしに全ベクトルを検索し、不要な結果を返す

## チェックリスト

- [ ] データ規模と性能要件に合ったベクトルストアの種類(RAG自動パイプライン / DB拡張 / 専用)を選択したか
- [ ] エンベディングモデル変更時に全ベクトル再生成パイプラインを用意したか
- [ ] メタデータ(権限、カテゴリ、日付)をベクトルと共に保存し、フィルタリング検索が可能か

## 参考資料

### AWS

- [S3 Vectorsドキュメント](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html)
- [Bedrock Knowledge Basesドキュメント](https://docs.aws.amazon.com/ko_kr/bedrock/latest/userguide/knowledge-base.html)
- [OpenSearch ベクトル検索](https://docs.aws.amazon.com/ko_kr/opensearch-service/latest/developerguide/knn.html)

### Azure

- [Azure AI Search ベクトル検索](https://learn.microsoft.com/ko-kr/azure/search/vector-search-overview)
- [Foundry IQナレッジベース検索](https://learn.microsoft.com/azure/search/agentic-retrieval-overview)

### Google Cloud

- [Vector Searchドキュメント](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview)
- [AlloyDB AIドキュメント](https://docs.cloud.google.com/alloydb/docs/ai)

### OCI

- [Oracle AI Vector Searchドキュメント](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/index.html)
