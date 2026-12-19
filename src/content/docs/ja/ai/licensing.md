---
title: "LLMライセンスとコスト管理"
description: "FM提供社別のライセンスティア(Seat/API)、3P予約キャパシティ、コスト管理ツールとパターンを整理します。"
---

> 文書基準: 2026年9月

## SeatプランとAPIティア

:::note[前提知識と関連ドキュメント]
ファウンデーションモデルとプラットフォームの基本は[AIを始める](../../ai/getting-started/)、同一のFMをどこで消費するか(1P直接 vs 3Pクラウド経由)は[LLMチャネル選択ガイド](../../ai/1p-vs-3p/)を先に参照してください。本ドキュメントは、FMのライセンス等級とコスト管理に焦点を当てます。
:::

Seat(座席単位)とAPI(トークン単位)は別個の課金体系です。ほとんどのエンタープライズは両方を併用します。

### OpenAI — Seatベース

| プラン | 価格 | 対象 | Businessとの違い |
| --- | --- | --- | --- |
| **Business** (旧Team) — Standard席 | $25/席/月 (年払い $20) | 1–200席 | — |
| **Business** — Premium席 | $125/席/月 (年払い $100) | 高使用量ユーザー | Standardより多い使用量、5時間の使用制限なし。1つのワークスペースで席タイプを混在可能 |
| **Enterprise** | カスタム価格 (営業への問い合わせ) | 大規模組織 | SCIM, RBAC, EKM, Compliance API, データレジデンシー, SLA |

**Business → Enterpriseへのアップグレード時期:**
- 200席超、またはSCIM・RBAC・EKM・データレジデンシーが必要なとき
- HIPAA対象データの処理: ChatGPT for Enterprise with Regulated WorkspaceとBAAが必要で、BusinessにはBAAがありません
- 組織全体のガバナンス(役割ベースのアクセス制御)

### OpenAI — APIティア

APIの利用ティアは、累積のクレジット購入額に応じて自動的に上がります。([公式Rate Limits文書](https://developers.openai.com/api/docs/guides/rate-limits))

| ティア | 条件 | 月間利用上限 | RPM/TPM水準 |
| --- | --- | --- | --- |
| Free | 許可地域 | $100/月 | 低い |
| Build | $5のクレジット購入 | $500/月 | 中程度 |
| Launch | $100のクレジット購入 | $5,000/月 | 高い |
| Grow | $500のクレジット購入 | $200,000/月 | 最大 |

:::note
モデル別の正確なRPM/TPM上限は、Rate Limits文書が案内する Settings > Organization > Limits で確認してください。
:::

### Anthropic — Seatベース

| プラン | 価格 | 対象 | Teamとの違い |
| --- | --- | --- | --- |
| **Team Standard** | $25/席/月、年払い $20 ([公式価格](https://claude.com/pricing)) | 小規模チーム (2～150席) | — |
| **Team Premium** | $125/席/月、年払い $100 ([公式価格](https://claude.com/pricing)) | 高使用量チーム | Standard比5倍の使用量 |
| **Enterprise** | $20/席/月の年払い、最小20席、API使用量は別 ([公式案内](https://claude.com/pricing)) | 大規模組織 | SCIM, 監査ログ, Compliance API, 対象組織のCMEK, HIPAA-ready, 組織別支出上限 |

**Team → Enterpriseへのアップグレード時期:**
- HIPAA-ready製品が必要なとき
- SCIMベースのユーザープロビジョニング
- 監査ログ + Compliance API
- 暗号鍵の直接管理(CMEK)

### Anthropic — APIティア

| ティア | レベル | 備考 |
| --- | --- | --- |
| **Start** | 入門 | 月間支出上限 $500 |
| **Build** | 開発/テスト | 月間支出上限 $1,000 |
| **Scale** | プロダクション | 月間支出上限 $200,000。超過は営業に問い合わせ、Customティアは月間上限なし |

公式Rate Limits: [platform.claude.com/docs/en/api/rate-limits](https://platform.claude.com/docs/en/api/rate-limits)

---

## 3Pチャネル予約キャパシティ

| ベンダー | 方式 | 適した時期 |
| --- | --- | --- |
| **Azure PTU** (Provisioned Throughput Unit) | 固定の時間単位課金、スループット保証 | 月1.5–2億+トークン以上の安定トラフィック |
| **Bedrock Provisioned Throughput** | モデルユニット予約 (1/6か月コミット) | 大量の安定ワークロード + レイテンシ保証 |
| **Bedrock On-demand** | トークン単位課金、予約なし | バースト/実験/不規則ワークロード |

:::note
予約キャパシティ(PTU、Provisioned)は使用しなくてもコストが発生します。正確な価格と損益分岐点はベンダーの公式ページを確認してください。
:::

---

## コストと利用量の管理

### チャネル別管理ツール

| チャネル | コストトラッキング | 予算/アラート | チーム別割り当て |
| --- | --- | --- | --- |
| **OpenAI** | Platform Usage Dashboard | プロジェクト別の月間予算上限 | Projects + API Keys |
| **Anthropic** | Console使用量ダッシュボード | ワークスペース別支出キャップ | Workspaces |
| **Azure Foundry** | Microsoft Cost Management | Azure Budgets + アラート | リソースタグ (`project`, `team`) |
| **Bedrock** | AWS Cost Explorer + CUR 2.0 | AWS Budgets + Cost Anomaly Detection | 推論プロファイル + コスト配分タグ |

### エンタープライズコスト管理パターン

| パターン | 説明 |
| --- | --- |
| **Showback** | チーム別使用量を可視化するが、実際の請求は行わない。意識向上が目的 |
| **Chargeback** | チーム予算から実際に控除。エージェントコストの暴走防止に効果的 |
| **モデルルーティング** | 単純な作業は軽量モデル、複雑な作業のみフロンティアモデルに分岐 |
| **トークン予算** | プロジェクト/チーム/ユーザー別の日次/月次トークン上限 |
| **AIゲートウェイ** | LiteLLM、Portkey等で仮想キーを発行し、ハード予算、ルーティング制御 |

:::note
上記の表は組織レベルの**課金モデル・調達ガバナンス**(誰がいくら使い、どう配分・請求するか)に焦点を当てます。プロダクションランタイムでリクエスト単位に予算を強制し(Budget Guardrail)、モデル障害時に切り替える(Fallback)運用制御は[LLMOps](../../ai/llmops/)を、モデル別の推論単価削減(プロンプトキャッシュ・バッチ・モデルルーティング)は[AIプラットフォームとモデル比較 — 推論コスト最適化](../../ai/ai-ml/#推論コスト最適化)を参照してください。
:::

---

## 関連ドキュメント

- [LLMチャネル選択ガイド](../../ai/1p-vs-3p/) — チャネルパターン、Seat vs API選択
- [AIプラットフォームとモデル比較](../../ai/ai-ml/) — モデルカタログ、推論コスト最適化
- [LLMOps](../../ai/llmops/) — ランタイムコスト運用(Budget Guardrail、Fallback、リクエストあたりコスト)
- [FinOps](../../governance/finops/) — クラウドコストガバナンス全般
- [エージェント導入ガイド](../../ai/agent-adoption/) — エージェントコスト管理

## 参考資料

Seat/API価格・最小座席数・ティア上限は随時変わります。以下の公式ページを基準に確認してください。

### モデル提供社

- [OpenAI Business/Enterprise価格](https://openai.com/business/pricing/)
- [OpenAI API価格](https://openai.com/api/pricing/)
- [Anthropic (Claude) プラン](https://claude.com/pricing)
- [Anthropic API価格](https://platform.claude.com/docs/en/about-claude/pricing)
- [Upstage Console](https://console.upstage.ai/)

### クラウドチャネル

- [Amazon Bedrock価格](https://aws.amazon.com/bedrock/pricing/)
- [Azure OpenAI価格](https://azure.microsoft.com/en-us/pricing/details/azure-openai/)
- [Google Cloud Vertex AI価格](https://cloud.google.com/vertex-ai/pricing)
- [OCI Generative AI価格](https://www.oracle.com/artificial-intelligence/generative-ai/generative-ai-service/pricing/)
