---
title: "現場デプロイメント（Field Deployment）"
description: "現場デプロイメントエンジニア（FDE）の役割、必要なスキル、そしてマルチクラウド環境での実務知識を整理します。"
---

> 文書基準: 2026年12月

現場デプロイメントエンジニア（Forward Deployment Engineer, FDE）は、顧客環境に直接エンベッドされ、製品をプロダクションに定着させる役割です。設計やアドバイザリーではなく、実際のプロダクションコードを作成し、所有します。

本文書は、FDEがマルチクラウド環境で知っておくべき中核知識を整理します。CloudPickの既存ドキュメントをFDEの観点からキュレーションし、FDE特有のコンテキストを補足します。

:::note
「FDE」というタイトルは組織によって異なる場合があります（Deployment Engineer、Field Engineer、Implementation Engineerなど）。本文書はタイトルではなく**役割** — 顧客現場でプロダクションコードを所有しながら製品をデリバリーするエンジニア — を基準とします。
:::

---

## 役割と拡散

PalantirはForward Deployed Software Engineer（Delta）の焦点を「1人の顧客、複数の能力」と説明します。Deltaの業務には、パートナーのミッションに合うソリューション構築、実際に動作するAIシステムの設計、新たに見つかった問題をコアプラットフォームへ反映することが含まれます。

2026年、OpenAIとAWSは顧客組織にFDEをエンベッドし、プロダクションのAIシステムをデプロイする組織を公式に発表しました。

### 2026年の主要イベント

| 時期 | イベント | 規模 |
| --- | --- | --- |
| 2026年5月4日 | AnthropicがBlackstone、Hellman & Friedman、Goldman SachsとAIサービス会社の設立を発表。7月15日の公式名称はOde with Anthropic | 公式発表に投資規模なし |
| 2026年5月11日 | OpenAI Deployment Company発足。パートナーシップはTPGが主導 | 初期投資40億ドル超 |
| 2026年6月30日 | AWS Forward Deployed Engineering組織を発表 | 10億ドルの投資 |
| 2026年11月17日 | AWS FDEが15か国へ拡大 | 商用・公共部門の顧客 |

---

## FDE vs Solutions Architect

FDEとSA（Solutions Architect）はいずれも顧客と技術をつなぐ役割ですが、核心的な違いは**コード所有権**と**エンベッドの深さ**にあります。

| 基準 | Solutions Architect（SA） | Forward Deployment Engineer（FDE） |
| --- | --- | --- |
| **主な活動時期** | プリセール ～ 初期実装 | ポストセール ～ プロダクション運用 |
| **中核業務** | アーキテクチャ設計、技術検証、PoC | プロダクションコード作成、統合、ライブ運用 |
| **コード所有** | 低い（PoC/デモレベル） | 高い（プロダクションコードを直接所有） |
| **顧客関係** | アドバイザリー型（Advisory） | エンベッド型（Embedded） |
| **成果物** | アーキテクチャ図、提案書、統合ガイド | プロダクションコード、カスタム統合、デプロイスクリプト |
| **成功指標** | セールス転換率、プラットフォーム採用率 | デプロイ成功率、システム安定性、TTV（Time-to-Value） |

### いつ誰を採用するか

- **SA**: 製品のPMFが明確で、技術的な異議がディール成立を妨げているとき
- **FDE**: 製品は強力だが、顧客環境で稼働させるにはカスタムコードが必要なとき
- **SI**: 大規模システム構築プロジェクトを納期内に人員投入で完遂しなければならないとき
- **両方**: 大型エンタープライズ契約 — SAがアーキテクチャを設計し、FDEが実行

### FDE vs SI（システムインテグレーター）

FDEとSI（System Integrator）はいずれも顧客現場でコードを書きますが、**目的と所有構造**が異なります。

| 基準 | FDE | SI（システムインテグレーター） |
| --- | --- | --- |
| **所属** | 製品会社（モデル提供企業、SaaSベンダー） | 別のコンサルティング/SI法人 |
| **目的** | 自社製品を顧客環境に定着させ、製品フィードバックを本社に還流 | SOW（作業指示書）範囲のシステムを納期内に構築・納品 |
| **コード所有** | 製品コアへの貢献が可能。再利用可能なパターンを製品に還流 | 顧客所有。プロジェクト終了後は保守契約に移行 |
| **期間** | 製品が定着するまで反復 | SOW期間が終わると終了 |
| **成功指標** | 製品採用率、TTV、製品改善への貢献 | 納期遵守、受入テスト通過、検収 |
| **人員モデル** | 少人数チーム | 多数の人員投入 |
| **プレイブック** | なし（プレイブックがまだない場所で働く） | あり（方法論、成果物テンプレート） |
| **製品フィードバック** | 中核的役割 — 現場の問題を製品ロードマップに反映 | 限定的 — ベンダーとは別組織 |

:::note
公共・金融の大型プロジェクトでは、現地SIが全体システムを構築し、FDEは自社AI/SaaS統合のみを担当する**協業**構造が一般的です。国別のSI・調達構図は[韓国](../../korea/) · [米国](../../us/) · [EU](../../eu/) · [日本](../../japan/) · [シンガポール](../../singapore/)ガイドを参照してください。
:::

:::caution
タイトルだけではFDEとSE（Sales Engineer）、PS（Professional Services）を区別できません。プロダクションコードの所有、運用責任、営業クォータの有無をあわせて確認してください。
:::

---

## FDEが知っておくべき中核知識

### 1週目：顧客環境への参入

顧客環境に初めて入る際に直面する現実です。この領域はSAや一般的なSWEが経験しない、FDE固有の課題です。

| 課題 | 説明 | 関連ドキュメント |
| --- | --- | --- |
| 他人のアカウントで作業する | 顧客のAWS/Azure/Google Cloud/OCIアカウントで最小権限で作業 | [アカウントと組織構造](../../about-cloud/accounts-and-organizations/) |
| 交渉されたIAM | 顧客セキュリティチームと調整した制限付きアクセス権限 | [IAM概要](../../about-cloud/iam-overview/) |
| エアギャップ環境 | エアギャップ、プロキシ専用、制限されたインターネットアクセス | [網分離とネットワーク隔離](../../security/network-isolation/) |
| リモートアクセス制約 | 顧客ごとのVPN、踏み台ホスト、ゼロトラストアクセス | [リモートアクセス管理](../../devops/remote-access/) |
| コンプライアンス | 顧客の業界別規制（金融：PCI-DSS、医療：HIPAA、公共：FedRAMP） | [コンプライアンス](../../governance/compliance/) |

### インフラとクラウド

FDEは顧客環境に応じて、どのクラウドでも扱えなければなりません。

- [クラウド入門](../../about-cloud/getting-started/) — 基本概念
- [ベンダー比較](../../about-cloud/compare-clouds/) — 同一機能のベンダー別の違い
- [リージョンと可用性ゾーン](../../about-cloud/regions-and-zones/) — データ主権、レイテンシ
- [共同責任モデル](../../about-cloud/shared-responsibility/) — 顧客環境における責任境界

### セキュリティとガバナンス

顧客のセキュリティチームは、FDEが調整すべき主要なステークホルダーです。

- [IAM実践](../../security/iam/) — クロスアカウント、一時的な認証情報
- [シークレット管理](../../security/secrets/) — 顧客環境でのシークレットアクセス
- [データ保護](../../security/data-protection/) — 顧客データの取り扱い
- [ゼロトラスト](../../security/zero-trust/) — 現代のエンタープライズアクセスモデル
- [ランディングゾーン](../../governance/landing-zone/) — 顧客のクラウド基盤構造の理解

### 構築と運用

FDEがプロダクションコードを所有するなら、運用についても知っておく必要があります。

- [DevOps入門](../../devops/getting-started/) — CI/CD、自動化
- [モニタリング](../../devops/monitoring/) → [オブザーバビリティ](../../devops/observability/) — 顧客環境のデバッグ
- [SLI/SLO](../../devops/slo/) — 成功指標の定義
- [災害復旧](../../governance/dr/) — 顧客環境の障害対応
- [セキュリティインシデント対応](../../security/incident-response/) — インシデント時の顧客との協業

### データと統合

顧客のデータを理解し、連携させることがFDE業務の中核です。

- [データベース運用](../../database/operations/) — 顧客DBへのアクセスと連携
- [データベースマイグレーション](../../database/migration/) — データ移行

### AI/エージェントデプロイ

2026年の公式発表は、FDEを顧客環境にエンベッドしてAIシステムをプロダクションへデプロイする役割として説明しています。

- [AI入門](../../ai/getting-started/) — AI製品の理解
- [RAG高度なパターン](../../ai/rag-patterns/) — 顧客データに基づくRAG構築
- [AIエージェント](../../ai/agents/) — エージェンティックワークフローのデプロイ
- [LLMOps](../../ai/llmops/) — 評価、コスト、運用、**エージェント観測**
- [AIセキュリティ](../../security/ai-security/) — ガードレール、プロンプトインジェクション対策

---

## FDEの技術スタック

顧客環境はそれぞれ異なりますが、FDEが共通して扱うツールです。

| カテゴリ | ツール |
| --- | --- |
| 言語 | Python, TypeScript, SQL, Go/Java, Bash |
| バックエンド | FastAPI, NestJS, Spring Boot |
| フロントエンド | React, Next.js（運用ダッシュボード、顧客ポータル） |
| データ | PostgreSQL, Spark, dbt, Airflow, Kafka |
| クラウド | AWS, Azure, Google Cloud, OCI |
| コンテナ | Docker, Kubernetes, Helm |
| IaC | Terraform, Pulumi, CloudFormation |
| CI/CD | GitHub Actions, GitLab CI, Argo CD |
| 観測 | Datadog, Grafana, Prometheus, Sentry |
| AI/エージェント | LangGraph, CrewAI, Semantic Kernel, ベクトルDB |

---

## エージェンティックデリバリー

AWSは2026年6月30日、AWS FDEがエージェントのデプロイ技術とAI-Driven Development Lifecycleを使うと発表しました。AI-DLCはAIによる実行と人の監督を組み合わせ、AIが計画を作り、重要な判断は人に委ねます。

エージェントのアーキテクチャパターンとデプロイ・運用の具体的な考慮事項（ツール権限、ガードレール、Human-in-the-Loop）については、[AIエージェント](../../ai/agents/)で詳しく扱います。

**変わらないもの**: 顧客環境の曖昧さの解消、ステークホルダーの説得、プロダクション所有権 — これらは自動化されません。

---

## キャリアの視点

| 経路 | 説明 |
| --- | --- |
| ICトラック | FDE → Senior → Staff/Principal FDE |
| 製品転換 | 現場フィードバック → PM/TPM |
| GTMリーダーシップ | 技術営業/デプロイ組織のリード |
| 起業 | 現場の課題理解 → 製品・サービスの起業 |

---

## 参考資料

- [Palantir採用: Deltaの役割](https://www.palantir.com/careers/)
- [Palantir: Software EngineerとForward Deployed Software Engineer](https://www.palantir.com/careers/students-and-early-talent/)
- [OpenAI Deployment Company発表](https://openai.com/index/openai-launches-the-deployment-company/)
- [AnthropicエンタープライズAIサービス会社の発表](https://www.anthropic.com/news/enterprise-ai-services-company)
- [Ode with Anthropic公式発表](https://www.ode.com/press/anthropic-blackstone-and-hellman-friedman-introduce-ode-with-anthropic-an-enterprise-ai-services-firm)
- [AWS Forward Deployed Engineering発表](https://www.aboutamazon.com/news/aws/aws-1-billion-forward-deployed-ai-engineers)
- [AWS AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
