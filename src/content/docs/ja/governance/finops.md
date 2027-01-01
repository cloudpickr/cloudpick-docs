---
title: "FinOps"
description: "FinOpsのライフサイクル、コスト管理ツール、実務適用の手順、FOCUS仕様をベンダー別に比較します。"
---

> 文書基準: 2026年10月

## FinOpsとは

FinOpsは、エンジニアリング、財務、ビジネスの各チームが連携し、技術投資のビジネス価値を高める運用フレームワークです。このガイドでは、[FinOps Foundationのフレームワーク](https://www.finops.org/framework/)をクラウドに適用する方法を説明します。

FinOpsの3段階のライフサイクル:

| 段階 | 説明 |
| --- | --- |
| **Inform** | コストの可視性確保 — 誰が、何に、いくら使っているかを把握 |
| **Optimize** | コスト最適化 — サイジング、リザーブド、スポットの活用、未使用リソースの削除 |
| **Operate** | 継続的運用 — 予算設定、異常検知、ガバナンスの自動化 |

:::note
FinOpsは単にコストを削減する活動ではありません。必要な場所にはコストをかけつつ、コストとビジネス価値の関係を透明にする運用方式です。
:::

### 単位経済（Unit Economics）

「月間コストはいくらか」よりも「利用者1人当たりのコスト」「トランザクション1件当たりのコスト」を追跡する方が、事業上の意思決定に有用です。

| 指標の例 | 計算例 |
| --- | --- |
| アクティブ利用者当たりコスト | 月間インフラコスト / 月間アクティブ利用者数（MAU） |
| トランザクション当たりコスト | 月間コスト / 月間処理リクエスト数 |
| 売上に対するインフラ比率 | 月間インフラコスト / 月間売上 |

単位経済を追跡すれば、トラフィック増加時にコストが線形かどうかを確認でき、サービスごとの収益性を評価できます。

## 主要CSPのコスト管理ツール比較

| 項目 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| コスト分析 | [AWS Cost Explorer](https://aws.amazon.com/aws-cost-management/aws-cost-explorer/) | [Microsoft Cost Management](https://azure.microsoft.com/en-us/products/cost-management) | [Cloud Billing Reports](https://cloud.google.com/billing/docs/reports) | [OCI Cost Analysis](https://docs.oracle.com/iaas/Content/Billing/Concepts/costanalysisoverview.htm) |
| 予算/アラート | [AWS Budgets](https://aws.amazon.com/aws-cost-management/aws-budgets/) | [Azure Budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | [Budget Alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets) | [OCI Budgets](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/budgetsoverview.htm) |
| 推奨/アドバイザー | [AWS Cost Optimization Hub](https://aws.amazon.com/aws-cost-management/cost-optimization-hub/) | [Azure Advisor](https://azure.microsoft.com/en-us/products/advisor) | [FinOps hub](https://docs.cloud.google.com/billing/docs/how-to/finops-hub) | [Cloud Advisor](https://docs.oracle.com/en-us/iaas/Content/CloudAdvisor/Concepts/cloudadvisoroverview.htm) |
| コスト配分 | Cost Allocation Tags | Cost Allocation (Tags + Subscriptions) | Projects + Labels + Tags | Cost Tracking Tags + Compartments |

### AIコストガバナンス

AIのコストはデプロイ方式によって異なります。セルフホストのGPUにはサイジングとコミットメントを適用できます。マネージドLLM APIでは、モデル料金、入出力トークン数、エージェントの呼び出し回数を合わせて管理します。

| 項目 | 従来のクラウドコスト | AIコスト |
| --- | --- | --- |
| 課金単位 | 時間、GB、リクエスト数 | 入出力トークンやGPU時間など、デプロイ方式ごとの単位 |
| 予測に使う値 | リソース数、使用量、単価 | モデル単価、プロンプト長、呼び出し回数、GPU使用量など |
| 最適化レバー | サイジング、リザーブド、スポット、未使用削除 | モデル階層化、トークン予算、プロンプトキャッシング、サーキットブレーカー |

**実務での対応:**

- **タスク別トークン予算** — エージェント/API呼び出しごとに最大トークン上限を設定
- **モデルの使い分け** — 分類には軽量モデルから検討し、複雑な推論にはタスク別の評価結果に基づいてモデルを選択
- **プロンプトキャッシング** — 繰り返されるシステムプロンプトをキャッシュして入力トークンを削減
- **コストタグ** — AIワークロードを別タグ（`ai:true`、`model:classifier`）で分離追跡
- **モデル別コスト配分** — AWS Cost Categories のルールで Amazon Bedrock のモデル・モデルプロバイダー・推論タイプ・機能の属性を使い、コストをチームごとに配分（2026年12月、追加料金なし）
- **プラットフォーム組み込みコスト制御** — [Microsoft Foundryコスト制御](https://learn.microsoft.com/azure/foundry/concepts/cost-controls)（Public Preview）のようにプロジェクト・モデルデプロイ・エージェント・ホスト型エージェントセッション単位で支出・トークン予算を設定し、閾値到達時にアラートまたはリクエスト遮断を適用（Preview範囲はGPT・OpenAI oシリーズモデルのモデルトークンに限定され、他社モデル・PTU・ツール/コンピュート費用は対象外）

:::note
GPU学習/推論インフラに特化したコスト最適化（容量予約・スポット・right-sizing・アイドル回収・GPU時間の配分）は[GPUインフラ — 推論サービング・信頼性・コスト最適化](../../ai/gpu-infra/serving-reliability-cost/#コスト最適化)を参照してください。
:::

### AWS Ops Agent for FinOps [Preview]

[AWS Ops Agent for FinOps](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/)（旧AWS FinOps Agent、[公式ドキュメント](https://docs.aws.amazon.com/finops-agent/latest/userguide/what-is.html)基準でPreview）は、[AWS Ops Agent](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/)（旧AWS DevOps Agent）のFinOps専門領域です。管理アカウントまたは委任管理者アカウントからAWS Organization単位で一度設定することで、組織全体のコスト異常調査、自然言語でのコスト照会、定期コストレポート生成を実行でき、作業結果をSlackに投稿したり、調査結果からJiraの課題を作成したりできます。

あわせて提供される[AWS Billing and Cost Management Data Hub](https://aws.amazon.com/about-aws/whats-new/2026/11/data-hub-billing-cost-management-preview/)（Preview）は、別途コストデータパイプラインを構築せずに13か月分の時間単位・リソースレベルのコストおよび使用量データをCUR 2.0スキーマで提供するマネージドデータ層であり、FinOpsエージェントがSQLで直接クエリしてリソース・タグ別のコスト変動を分析できます（PreviewではFinOpsエージェント連携向けに提供）。

| 機能 | 説明 |
| --- | --- |
| 異常調査と照会 | AWS Cost Anomaly Detectionのイベントに基づくコスト異常調査、根本原因分析、自然言語でのコスト照会 |
| 組織単位の設定 | 管理アカウントまたは委任管理者アカウントからAWS Organization全体のアカウント範囲を一括設定 |
| Data Hub連携（Preview） | 13か月分の時間単位・リソースレベルCUR 2.0データをSQLで照会し、リソース・タグ別の原因を分析 |
| 結果の送付と連携 | 定期レポート生成、Slackへの投稿・Jira課題の作成、AWS Ops Agentチャット連携 |
| ステータス | Preview（2026年12月にAWS Ops Agent for FinOpsへ再編） |

## 実務適用の手順

FinOpsを始めて導入する際は、ツールを数多く導入するよりも、コストを説明できる最低限の基準を先に作ることが重要です。

| 段階 | やるべきこと | 成果物 |
| --- | --- | --- |
| 1 | アカウント/サブスクリプション/プロジェクト構造の整理 | コスト所有組織のマッピング |
| 2 | タグ/ラベル標準の定義 | `service`、`env`、`owner`、`cost-center`等 |
| 3 | 予算とアラートの設定 | 月次予算、閾値アラート |
| 4 | 大きなコスト項目から最適化 | 未使用リソース、過大サイジング、ストレージクラス |
| 5 | リザーブド/コミット割引の検討 | RI、Savings Plans、CUD等 |

---

## Inform — 可視性の確保

コストを削減する前に、まず**どこにいくら使われているか**を正確に把握する必要があります。

- **タグ/ラベルポリシー** — すべてのリソースにチーム、環境、コストセンターをタグ付けし、コストの帰属を明確にします。
- **コストダッシュボード** — ベンダー別のコスト分析ツール(AWS Cost Explorer、Azure Cost Management、Google Cloud Billing)で日次/週次の傾向を可視化します。
- **コストアラート** — 予算のしきい値とコスト異常のアラートを個別に設定します。通知のタイミングにはコストデータの集計遅延を考慮します。
- **FOCUS仕様の活用** — マルチクラウド環境では、FinOps FOCUS標準でベンダー間のコストデータを統合します。

### タグ/ラベルポリシーの設計

FinOpsの出発点は、**誰が、何に、いくら使ったか**を正確に帰属させることです。アカウント/サブスクリプション/プロジェクト単位の分離だけでは不十分な場合（同一アカウントに複数チームのリソースがある場合など）が多く、タグ/ラベルが必須です。

### 標準タグセット

ベンダー中立的に推奨される最小限のタグセットです。

| タグキー | 値の例 | 用途 |
| --- | --- | --- |
| `env` / `environment` | `prod`、`staging`、`dev` | 環境別コスト分析、デプロイポリシー |
| `owner` | `team-payments@company.com` | 責任者の識別、通知ルーティング |
| `cost-center` | `CC-1001` | 会計システム連携、Chargeback |
| `project` / `workload` | `checkout-api`、`ml-pipeline` | サービス単位のコスト分析 |
| `service-tier` | `critical`、`standard`、`low` | SLO/DRポリシーとの連携 |
| `data-classification` | `public`、`internal`、`confidential` | セキュリティ/監査要件 |
| `compliance` | `pci`、`hipaa` | 規制対象リソースの識別 |
| `managed-by` | `terraform`、`manual` | IaC管理の有無、ドリフト検知 |

組織によっては`business-unit`、`customer`、`cost-allocation`等を追加できます。

### タグポリシーの原則

- **一貫した大文字/小文字と表記** — `env`と`Env`と`environment`は異なるキーとして扱われる。一つに統一する。
- **値の許可リストを制限** — 自由入力は誤字により集計に失敗する。`prod`/`staging`/`dev`のように許可値を固定する。
- **必須タグの適用** — タグ付けに対応するリソースには作成時にタグを必須とし、残りのコストはアカウントやプロジェクトで配分します。
- **上位階層からの継承** — 組織/OU/フォルダ/コンパートメントレベルのタグが下位リソースに自動適用されると運用負担が軽減する。
- **技術タグとコストタグの区別** — `app=nginx`は技術タグ、`cost-center=CC-1001`はコストタグ。コストレポートのノイズを減らす。

### ベンダー別タグガバナンスツール

| ベンダー | タグ強制/監査 | 備考 |
| --- | --- | --- |
| AWS | AWS Tag Policies、Resource Groups Tagging API、Cost Allocation Tags | Organizationレベルでタグポリシーを定義、Config Ruleで違反を検知 |
| Azure | [Azure Policy タグenforcement](https://learn.microsoft.com/azure/azure-resource-manager/management/tag-policies)、[Cost allocation rules](https://learn.microsoft.com/azure/cost-management-billing/costs/allocate-costs) | Management Group単位でタグポリシーを適用、継承ポリシーを提供 |
| Google Cloud | [Resource Tags](https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview)、[Labels](https://docs.cloud.google.com/resource-manager/docs/creating-managing-labels)、[Organization Policy](https://docs.cloud.google.com/organization-policy/scope-policies) | Resource Tagsはポリシーとコスト配分に、Labelsはコスト分析に使用 |
| OCI | Tag Namespaces、Tag Defaults、Cost Tracking Tags | Tag Namespaceでキーを管理、Tag DefaultsでCompartmentレベルの自動タグ付け |

- **AWS** — タグ強制・監査ツールのリンク: [タグポリシー](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)、[リソースグループのタグ付け](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/Welcome.html)、[コスト配分タグ](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html)。
- **OCI** — タグ強制・監査ツールのリンク: [タグネームスペース](https://docs.oracle.com/en-us/iaas/Content/Tagging/Tasks/managingtagsandtagnamespaces.htm)、[タグデフォルト](https://docs.oracle.com/en-us/iaas/Content/Tagging/Tasks/managingtagdefaults.htm)、[コスト追跡タグ](https://docs.oracle.com/en-us/iaas/Content/Tagging/Concepts/taggingoverview.htm)。

### デプロイパイプラインでの強制

タグは人が手動で付けると漏れが発生しやすくなります。ポリシーのコード化によって強制します。

- **IaCモジュールの標準化** — Terraformモジュールに必須タグを入力変数として強制。漏れがあればplan段階で失敗する。
- **ポリシーゲート** — 作成時の必須タグに対応するか確認し、AWS SCP、Azure Policy、Google Cloud Organization Policy、IaC検証を使い分けます。
- **CI/CD検証** — PR段階で`tflint`、`checkov`、`opa`によりタグの有無を確認する。
- **継続的監査** — AWS Config、Azure Resource Graph、Google Cloud Asset Inventoryのクエリで定期的にレポートする。

### 開始チェックリスト

- [ ] 標準タグキーセットを定義（8〜10個以内で開始し、その後拡張）
- [ ] タグ値の許可リストを文書化（例: `env`の値は`prod`/`staging`/`dev`のみ）
- [ ] 組織/OU/フォルダ/コンパートメントレベルの継承ポリシーを適用
- [ ] IaCモジュールに必須タグの入力を強制
- [ ] AWSコスト配分タグの有効化など、プロバイダーごとのコストデータ反映要件を確認
- [ ] 既存リソースの漏れたタグを補正する計画（一括更新スクリプト）
- [ ] 月1回のタグ規定準拠レポートを生成
- [ ] Showback/Chargebackレポートのタグベースのフィールドを確認

### ショーバック vs チャージバック（Showback vs Chargeback）

コストを組織内部にどのように配分するかを決めるモデルです。[FinOps Foundation公式フレームワーク](https://www.finops.org/framework/capabilities/allocation/)で定義されています。

| モデル | 説明 | 適した組織 |
| --- | --- | --- |
| **Showback** | 部門/チーム別の使用コストを「見せるだけ」。実際の予算移動なし | FinOps初期導入、コスト意識の浸透段階 |
| **Chargeback** | 部門別の使用コストを実際の予算から差し引く | 成熟した組織、部門別P&Lがある場合 |

### 実装のための前提条件

Showback/Chargebackを行うには、コストを正確に帰属させられる必要があります。

- **タグ/ラベルの標準化** — すべてのリソースに`cost-center`、`project`、`owner`、`env`タグを適用
- **アカウント/サブスクリプション/プロジェクトの分離** — 部門別の分離はタグよりも確実なコスト境界（[アカウントと組織構造](../../about-cloud/accounts-and-organizations/)を参照）
- **共有コスト配分ポリシー** — ネットワーク、セキュリティサービスといった共通コストをどう分けるか定義する

### FOCUS仕様

[FOCUS（FinOps Open Cost and Usage Specification）](https://focus.finops.org/)は、FinOps Foundationが主導するマルチクラウドコストデータの標準化仕様です。ベンダーごとに異なるコストデータ形式を単一のスキーマに統合し、マルチクラウド環境で一貫したコスト分析を可能にします。

[FOCUS 1.5は2026年12月3日に批准](https://focus.finops.org/what-is-focus/)されました。主な変更点は次のとおりです。
- SKU Priceデータセット（Preview）では、購入前に定価と交渉価格を確認できます。
- `SkuPriceDetails`の属性でモデル、トークンの方向、プロンプトキャッシュ別に料金を比較できます。
- `PrincipalId`、`CredentialId`、`RequesterDetails`でリクエストの主体を特定できます。

カラムの定義とベンダー別のエクスポート対応範囲は、[FOCUS仕様](https://focus.finops.org/docs/specification/v1-5/)と各CSPのエクスポートドキュメントを基準に確認してください。

| ベンダー | FOCUS対応状況 |
| --- | --- |
| AWS | [Data Exports — FOCUS 1.2 with AWS columns](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-focus-1-2-aws-columns.html)（CUR 2.0とは別のエクスポート） |
| Azure | [Cost Management FOCUS export](https://learn.microsoft.com/en-us/azure/cost-management-billing/dataset-schema/cost-usage-details-focus) （1.0および1.2 Preview） |
| Google Cloud | [BigQuery FOCUSコストエクスポート](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables/focus-export) （Preview、読み取り専用のリンクされたデータセット） |
| OCI | [Cost Report（FOCUS対応）](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costusagereportsoverview.htm) |

---

## Optimize — 最適化

### よく見られるコスト最適化項目

- **コンピューティングのサイジング** — CPU/メモリ使用率の低いVMを縮小または停止します。
- **スケジューリング** — 開発/テスト環境は業務時間外に自動停止します。
- **ストレージのライフサイクル** — 古いログとバックアップは安価なストレージクラスへ移動します。
- **イグレスコスト** — リージョン間、クラウド間のデータ転送経路を点検します。
- **VPCネットワーキングコスト** — NAT Gateway、クロスAZトラフィック等の隠れたコストを点検します。
- **コミット割引** — 安定的に使用するベースラインワークロードにリザーブド/コミットを適用します。

:::caution
コスト最適化は、セキュリティ、可用性、パフォーマンスを損なわない範囲で行う必要があります。特にバックアップ保持期間やDR構成をコストだけを見て縮小すると、障害発生時により大きな損失が生じる可能性があります。
:::

### VPCネットワーキングコストの落とし穴

VPC関連のコストは見えにくいため、予期しない請求が発生しやすい領域です。

| コスト項目 | 説明 | 対応 |
| --- | --- | --- |
| **NAT Gateway** | 時間料金とGB単位の処理料金 | 対応サービスのVPCエンドポイントでNATを迂回 |
| **クロスAZトラフィック** | AZ間転送料金はサービスと経路によって異なる | 可用性要件の範囲内でAZを考慮したルーティングを適用 |
| **VPC Endpoint vs インターネット経由** | S3等へのアクセス時にNAT Gateway経由だと処理コストが発生 | Gateway Endpoint（S3、DynamoDB）は無料 |
| **Transit Gateway** | 時間当たり＋GB当たりのデータ処理コスト | VPCピアリング（データ転送のみ課金）と比較検討 |

**ベンダー別の違い:**

- **AWS** — [NAT Gateway料金](https://aws.amazon.com/vpc/pricing/)はリージョンによって異なります。AWSの米国東部（オハイオ）の例では、1時間あたり$0.045、処理量1GBあたり$0.045です。
- **Google Cloud** — [VM間の転送](https://cloud.google.com/vpc/network-pricing)は同一ゾーン内の内部IP通信なら無料で、同一リージョン内の別ゾーンへの転送は$0.01/GiBです。経路によってはインターネット転送料金が適用されます。
- **Azure** — [VNetピアリング](https://azure.microsoft.com/pricing/details/virtual-network/)では受信と送信の転送にそれぞれ課金されます。

> 上記の数値は文書作成時点のものであり、変動する可能性があります。最新の価格は各ベンダーの公式価格表を確認してください。

関連: [VPCとサブネット](../../networking/vpc-subnet/)

### コミット割引戦略

コミットメント期間と割引率は、プロバイダー、商品、利用条件によって異なります。コミットメントの使用率が低いと節約効果が小さくなります。

### コミット商品のタイプ

| タイプ | 特徴 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- | --- |
| **インスタンス・容量予約** | 料金割引と容量確保の有無は商品によって異なる | Reserved Instances / On-Demand Capacity Reservations | Azure Reservations / On-demand Capacity Reservation | リソースベースのCUD / オンデマンド予約 | Capacity Reservations（容量確保） |
| **使用金額コミットメント** | 支出額をコミットし、適用範囲は商品によって異なる | Savings Plans | Azure savings plan for compute | Compute flexible CUD | Universal Credits（年間クレジット） |
| **自動割引** | コミットなしで使用量に応じて自動割引 | — | — | SUD (Sustained Use Discount) | — |
| **スポット/Preemptible** | 中断可能な容量を割引料金で利用 | Spot Instances | Spot VMs | Spot VMs / Preemptible VMs | Preemptible Instances（オンデマンド比50%割引） |

Google Cloudでは、Google CloudコンソールでCompute Engineのオンデマンド予約を作成する際に、予約リソースの数量・種類に合致する[ハードウェアリソースベースCUDを同時に購入・関連付け](https://docs.cloud.google.com/compute/docs/committed-use-discounts/purchase-commitments-with-reservations)できます（GA、2026-11-25、[リリースノート](https://docs.cloud.google.com/compute/docs/release-notes)）。

### 適用戦略

- **70/30原則** — 安定したベースラインワークロードの70%はコミット、30%はオンデマンドで柔軟性を確保
- **段階的コミット** — 最初から3年コミットではなく1年から始めて使用パターンを検証
- **スポットの活用** — 中断に強いワークロード（バッチ、CI、開発環境）はスポットへ移行
- **定期的な再評価** — 四半期ごとにコミット活用率を確認

:::note
**コミットは確定使用量に対する財務的な選択です。** 使用量が確実なワークロードにのみ適用してください。使用量より大きくコミットすると割引は得られますが柔軟性を失います。
:::

## Operate — 運用

### コスト異常検知

人が常時監視しなくても、機械学習で異常なコスト増加を自動検知する機能です。

| ベンダー | サービス |
| --- | --- |
| AWS | [AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html) · [Prioritize timeliness](https://docs.aws.amazon.com/cost-management/latest/userguide/cost-data-delivery.html) （一般的な顧客のコストの95%が利用後24時間以内に検知サービスに表示され、CUR・FOCUSへのエクスポートは14時間以内） |
| Azure | [Microsoft Cost Management — Anomaly Detection](https://learn.microsoft.com/azure/cost-management-billing/understand/analyze-unexpected-charges) |
| Google Cloud | [Cloud Billing Cost Anomaly Detection](https://docs.cloud.google.com/billing/docs/how-to/manage-anomalies) |
| OCI | [OCI Cost Anomaly Detection](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costanomalydetectionoverview.htm) |

### 検知時に確認すべきこと

- 意図されたトラフィック増加か（マーケティング、イベント）
- 誤って残されたリソース（テスト用の大型インスタンス、未使用のNAT Gateway）
- オートスケーリングの異常（イベント後も縮小されない）
- セキュリティインシデントによる悪意ある使用（クリプトマイニング、外部攻撃）

## よくある間違い

- **タグなしでリソースを作成する** — 複数チームがアカウントやプロジェクトを共有すると、チーム別・サービス別のコスト配分が難しくなります。
- **予算アラートを設定しない** — 支出がしきい値を超えた際に対応する機会を逃す可能性があります。
- **コミットの過剰購入** — 使用パターンを十分に分析せず大きなコミットを購入すると、未使用分が浪費され柔軟性を失います。

## チェックリスト

- [ ] すべてのリソースにタグポリシー(env、owner、cost-center)を適用しているか
- [ ] 予算アラート(閾値50%、80%、100%)を設定したか
- [ ] 月次コストレビューを定期的に実施しているか
- [ ] 未使用リソース(停止中のVM、未接続ディスク、空のロードバランサー)を整理しているか

## 参考資料

### フレームワーク

- [FinOps Foundation](https://www.finops.org/)
- [FOCUS仕様](https://focus.finops.org/)

### AWS

- [AWS Cost Management ドキュメント](https://docs.aws.amazon.com/cost-management/latest/userguide/what-is-costmanagement.html)
- [AWS Ops Agent for FinOps ドキュメント（Preview）](https://docs.aws.amazon.com/finops-agent/latest/userguide/what-is.html)
- [AWS Billing and Cost Management Data Hub 発表（Preview）](https://aws.amazon.com/about-aws/whats-new/2026/11/data-hub-billing-cost-management-preview/)

### Azure

- [Microsoft Cost Management ドキュメント](https://learn.microsoft.com/en-us/azure/cost-management-billing/)
- [Microsoft Foundry コスト制御の概要（Public Preview）](https://learn.microsoft.com/azure/foundry/concepts/cost-controls)

### Google Cloud

- [Cloud Billing ドキュメント](https://docs.cloud.google.com/billing/docs)
- [Compute Engine 予約作成時のコミット同時購入](https://docs.cloud.google.com/compute/docs/committed-use-discounts/purchase-commitments-with-reservations)

### OCI

- [OCI Billing ドキュメント](https://docs.oracle.com/en-us/iaas/Content/Billing/home.htm)
