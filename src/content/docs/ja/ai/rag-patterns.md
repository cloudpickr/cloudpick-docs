---
title: "RAG高度パターン"
description: "基本的なRAGの限界と、チャンキング、リランキング、クエリ拡張などの高度なパターンをベンダー公式ガイドに基づいて説明します。"
---

> 文書基準: 2026年12月 | 本文書は変化の速い領域であり、四半期ごとのレビュー対象です。

:::note
RAGの基礎(ベクトルストア・エンベディング・基本的な検索)は[AI入門](../../ai/getting-started/)のRAGセクションと[ベクトルストアとエンベディング](../../ai/vector-store/)を先にお読みください。本文書はその基礎の上で、**本番品質を高める高度なパターン**(チャンキング・リランキング・ハイブリッド検索・クエリ拡張・評価)を扱います。
:::

## 基本的なRAGの限界

単純に「文書 → エンベディング → 検索 → LLMに渡す」だけでは、実務レベルの品質を満たすことは困難です。

- **チャンキング(Chunking)** — Azureのチャンキングガイドは、大きな文書を小さく分割し、方式ごとの利点と欠点を試すよう案内しています。AWSの作成ガイドは、大きな文書を小さな単位に分けると検索とインデックス作成がしやすくなるとしています。
- **Re-ranking** — 検索結果を関連度の順に並べ直すパターンです。
- **曖昧な質問** — 代名詞や省略語がある場合は、質問を展開してから検索する方が扱いやすいです。

出典:
- [Azure — Develop a RAG Solution: Chunking Phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
- [AWS — Writing best practices to optimize RAG applications](https://docs.aws.amazon.com/prescriptive-guidance/latest/writing-best-practices-rag/introduction.html)

## チャンキング戦略

文書をどれくらい、どのように分割するかが検索品質を左右します。

### 主なチャンキング方式

| 方式 | 説明 | 適した文書タイプ |
| --- | --- | --- |
| **Fixed-size** | 固定サイズ(例: 512トークン)で単純分割 | 一般的なテキスト、ブログ |
| **Sentence-based** | 文単位で分割 | 自然言語文書 |
| **Recursive** | 段落 → 文 → 単語の順で階層的に分割 | 構造化された文書 |
| **Semantic** | 意味が近い文をまとめて分割 | 長い説明文 |
| **Document-structure** | 見出し、セクションベースの分割 | マニュアル、Wiki、技術文書 |

Azureのチャンキングガイドは、構造の少ない文書には文単位の分割、または重複のある固定サイズ分割を案内し、複数の方式を試して選ぶよう求めています([Chunking Phaseドキュメント](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase))。

### チャンクサイズガイド

- **小さすぎると** — 文脈が不足し、検索された断片が意味を失う
- **大きすぎると** — 1つのチャンクに複数のトピックが混在し検索精度が低下、LLMのトークン消費が増加

Azure AI Searchのチャンキング文書が勧める出発点([チャンキング](https://learn.microsoft.com/azure/search/vector-search-how-to-chunk-documents)):
- チャンクサイズ: **512トークン**
- 重複(Overlap): **25%**(128トークン)

:::note
チャンクサイズは一度決めたら終わりではありません。代表的な質問で検索品質を測定し、調整を繰り返す作業が必要です。
:::

### ベンダー提供のチャンキングオプション

| ベンダー | 対応方式 | 参考 |
| --- | --- | --- |
| AWS Bedrock Knowledge Bases | 基本、固定サイズ、階層的(Hierarchical)、セマンティック(Semantic)チャンキング | [Knowledge Basesチャンキングオプション](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html) |
| Azure AI Search (Foundry IQ) | 統合ベクトル化時の自動チャンキング、ユーザー定義可能 | [Azure AI Searchチャンキング](https://learn.microsoft.com/azure/search/vector-search-how-to-chunk-documents) |
| RAG Engine (Gemini platform) | 既定のチャンクは1,024トークン、重複は256トークン | [RAG Engineの変換](https://docs.cloud.google.com/gemini/platform/build/rag-engine/fine-tune-rag-transformations) |

### マネージドRAGパイプライン

チャンキング、エンベディング、検索、リランキングを自前で構築する代わりに、**マネージドサービス**にパイプライン全体を委ねることができます。

| ベンダー | サービス | 特徴 |
| --- | --- | --- |
| AWS | [Amazon Bedrock Managed Knowledge Base](https://aws.amazon.com/bedrock/knowledge-bases/) | **2026年6月GA**。6つのネイティブデータコネクタ(S3、SharePoint、Confluence、Web Crawler、Google Drive、OneDrive)、**Smart Parsing**(マルチフォーマット自動パース)、**Agentic Retriever**(複雑なマルチステップクエリを分解・検索)、マネージドベクトルストア。Amazon Bedrock AgentCore統合とMCP互換 |
| Azure | [Azure AI Search (Foundry IQ)](https://learn.microsoft.com/azure/search/) | 統合ベクトル化、セマンティックランカー、スキルセットパイプライン。エージェントがMicrosoft Foundryポータルのナレッジベースに接続できる |
| Google Cloud | [RAG Engine (Gemini platform)](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview) | データ収集、変換、エンベディング、インデックス、検索を統合管理。**Cross Corpus Retrieval**は `us-central1` のみで提供。Serverlessモードはプレビューで `us-central1` のみで提供され、このモードではRagManagedDbをベクトルDBとして使えない |

:::note
マネージドRAGは迅速なプロトタイピングに適していますが、チャンキングロジックや検索アルゴリズムを細かく調整する必要がある場合は、自前構築の方が有利な場合があります。
:::

## Re-ranking

エンベディング検索は意味の類似度を見ます。**Re-ranking** は検索結果の上位N件を別のモデルで並べ直します。

```mermaid
graph LR
    Q[質問] --> V[ベクトル検索<br/>上位50件]
    V --> R[Re-ranker<br/>関連度再評価]
    R --> T[上位5件]
    T --> L[LLM]
```

### ベンダー別Re-rankingサービス

| ベンダー | サービス | 参考 |
| --- | --- | --- |
| AWS | Bedrockリランカー(Amazon Rerank 1.0、Cohere Rerank 3.5) | [Rerankerガイド](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html) |
| Azure | Azure AI Search Semantic Ranker | [Semantic Ranker](https://learn.microsoft.com/azure/search/semantic-search-overview) |
| Google Cloud | Agent Search Ranking API | [Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking) |
| OCI | Cohere Rerank 4(OCI Generative AI)。Cohere Rerank 3.5はDeprecated。[Qwen3-Reranker-8B](https://docs.oracle.com/iaas/releasenotes/generative-ai/qwen3-reranker-8b.htm)はインポートして専用AIクラスターでホスト(2026.12) | [OCI Generative AIモデル](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm) |

## ハイブリッド検索

ベクトル検索だけでは、製品コード(`SKU-12345`)、固有名詞、正確な文字列マッチングに弱いという課題があります。**ハイブリッド検索** は、ベクトル検索と従来のキーワード検索(BM25)を組み合わせます。

| ベンダー | ハイブリッド対応方式 | 参考 |
| --- | --- | --- |
| AWS | OpenSearch Serverlessのハイブリッド検索、またはS3 Vectorsのハイブリッド検索(RRF、`ENHANCED` インデックス) | [OpenSearch](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-configure-neural-search.html) · [S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html) |
| Azure | Azure AI Searchハイブリッドクエリ(全文検索とベクトル検索、RRF) | [Hybrid Search](https://learn.microsoft.com/azure/search/hybrid-search-overview) |
| Google Cloud | Agent Search(キーワード検索とセマンティック検索を組み合わせ)。[フィルターの前方一致・部分一致](https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes)(`STARTS_WITH`・`CONTAINS`)はGA(2026.12) | [Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs/about-generic-search) |
| OCI | Oracle AI Vector Searchのハイブリッド検索(全文検索とベクトル検索) | [ハイブリッド検索](https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/understand-hybrid-search.html) |

## エンタープライズアクセス制御(ACL-aware検索)

顧客環境でRAGを運用する際に見落としがちなのが**文書のアクセス権限**です。元の文書(SharePoint、ファイル共有、DB)にはユーザー・グループごとのアクセス権限(ACL)があり、これを無視して全体を単一のインデックスに入れると、権限のないユーザーに機密文書の内容が露出する可能性があります。

本文書が扱うパターンは3段階です。

- **インジェスト時に権限を同期** — 文書本文・エンベディングとともに、元のACL(許可/拒否のユーザー・グループ)やメタデータ(部署、分類レベルなど)をインデックスに保存します。
- **クエリ時に identity ベースでフィルタ** — アプリケーションが認証したユーザー identity(グループ・ロールを含む)を検索リクエストに渡し、検索レイヤーがそのユーザーがアクセス可能な文書のみを返します。
- **認証はアプリケーションの責任** — このフィルタはアクセス制御を**補助**するだけで、認証・認可そのものではありません。ユーザー認証と identity 検証は上位アプリケーションが担い、検索レイヤーのACLフィルタを唯一のセキュリティ境界としてはなりません。

| ベンダー | 文書レベルのアクセス制御 | 参考 |
| --- | --- | --- |
| AWS | Bedrock Managed Knowledge Base — ACL-aware retrieval(事前フィルタ + リアルタイム検証)、メタデータフィルタリング | [ACL-aware retrieval](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-acl.html) |
| Azure | Azure AI Search — SharePoint ACL、ADLS Gen2 ACL・RBAC、BlobコンテナーRBACのインデックスおよびクエリ権限フィルター(GA、データプレーン REST API `2026-10-01`)。文字列ベースのsecurity trimmingにも対応。Purviewの機密ラベル適用はプレビュー | [Document-level access control](https://learn.microsoft.com/azure/search/search-document-level-access-overview) |
| Google Cloud | Gemini Enterprise — データソースの `acl_info` をIDプロバイダーのユーザーと照合し、クエリ時にアクセス検査 | [Configure access controls](https://docs.cloud.google.com/gemini/enterprise/docs/identity) |
| OCI | Generative AI Agents — Oracle AI Database 26aiをBYOベクトルストアとして接続。一部の接続はプライベートエンドポイントまたはmTLSを要求し、このガイドは文書ACLフィルターを記載していない | [OCI Generative AI Agents DBガイド](https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/oracle-db-guidelines.htm) |

:::caution
検索レイヤーのACLフィルタは認証(authentication)の代わりにはなりません。AWSは「ACL awareness is not authorization」と明示的に警告しています。検索フィルタのみで認可を保証しないでください。
:::

閉域網・エアギャップや顧客固有の権限体系が絡む環境で、このパターンを実際の本番コードとして定着させるデリバリーの観点は[現場デプロイ (Field Deployment)](../../about-cloud/field-deployment/)を参照してください。

## クエリ拡張と変換

ユーザーの質問が短い、または曖昧な場合に、LLMで質問を書き換えたり拡張したりします。

- **Query Rewriting** — 代名詞/省略語を明示的に展開する(例: 「それ」→「前回の会議で議論したポリシーX」)
- **Multi-Query** — 1つの質問を複数のバージョンに生成し、それぞれ検索
- **HyDE(Hypothetical Document Embeddings)** — LLMが仮の回答を生成した後、その回答をエンベディングして検索

上記の技法は設計パターンです。Azureのenrichment文書は、チャンクのクリーニング、メタデータ、言い換え、チャンクが答えられる質問を扱います。Query Rewriting、Multi-Query、HyDEをその名前では説明していません。
- [Azure — Enrichment Phase of RAG](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-enrichment-phase)

## 評価

RAGシステムは単に「答えが出る」だけでなく、**検索品質**と**応答品質**を分離して測定する必要があります。

### 検索品質指標

| 指標 | 意味 |
| --- | --- |
| **Recall@K** | 上位K件の結果のうち正解文書を含む割合 |
| **MRR**(Mean Reciprocal Rank) | 正解文書の平均順位の逆数 |
| **NDCG**(Normalized Discounted Cumulative Gain) | 上位の結果ほど重みを与えるランキング品質 |

### 応答品質指標

| 指標 | 意味 |
| --- | --- |
| **Faithfulness** | 生成された回答が検索された文書に基づいているか |
| **Answer Relevance** | 回答が質問に実際に答えているか |
| **Context Precision / Recall** | 検索された文脈がどれだけ正確かつ十分か |

### 評価ツール

| ツール | 説明 | 参考 |
| --- | --- | --- |
| **RAGAS** | オープンソースのRAG評価フレームワーク | [RAGAS](https://github.com/vibrantlabsai/ragas) |
| **Azure AI Evaluation SDK** | Groundedness、Relevanceの評価器。プレビューで、Foundry classicポータル向けの文書 | [Evaluation SDK](https://learn.microsoft.com/azure/foundry-classic/how-to/develop/evaluate-sdk) |
| **Amazon Bedrock Evaluations** | RAGの検索・生成評価 | [Bedrock RAG evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html) |
| **Gen AI evaluation service** | Gemini platformの生成AI評価 | [Gen AI evaluation](https://docs.cloud.google.com/gemini/platform/models/evaluation) |

## よくある間違い

- **チャンクサイズを一度決めたきり調整しない** — 代表的な質問で検索品質を測定しないため、文脈が途切れたり複数のトピックが混在したチャンクが返される
- **Re-rankingなしでベクトル検索結果をそのままLLMに渡す** — 上位結果に無関係な文書が混在し、幻覚(Hallucination)が発生
- **ハイブリッド検索を検討しない** — 製品コード、固有名詞など正確な文字列マッチングが必要な場合、ベクトル検索だけでは見つけられない

## チェックリスト

- [ ] チャンクサイズと重複(Overlap)を代表的な質問で検索品質を測定しながら調整したか
- [ ] Re-ranking(Semantic Ranker、Cohere Rerankなど)を適用して検索結果の精度を高めたか
- [ ] Faithfulness、Answer RelevanceなどのRAG評価指標を定期的に測定しているか

## 参考資料

### AWS

- [AWS Prescriptive Guidance: RAG options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html)
- [Writing best practices to optimize RAG applications](https://docs.aws.amazon.com/prescriptive-guidance/latest/writing-best-practices-rag/introduction.html)
- [Bedrock Knowledge Basesチャンキングオプション](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html)
- [Bedrockリランカー](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html)

### Azure

- [Azure Architecture Center: Design and Develop a RAG Solution](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)
- [RAG Chunking Phase](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
- [Azure AI Search Hybrid Search](https://learn.microsoft.com/azure/search/hybrid-search-overview)
- [Azure AI Search Semantic Ranker](https://learn.microsoft.com/azure/search/semantic-search-overview)

### Google Cloud

- [RAG Engine (Gemini platform)](https://docs.cloud.google.com/gemini/platform/build/rag-engine/rag-overview)
- [Agent Search Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking)
- [Gen AI evaluation service](https://docs.cloud.google.com/gemini/platform/models/evaluation)

### OCI

- [Autonomous AI Databaseのベクトル](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/use-vectors-autonomous-database.html)
- [OCI Generative AIモデル](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm)
