---
title: "AIエージェント"
description: "AIエージェントの概念、アーキテクチャ、プロトコル、ベンダープラットフォーム、コーディング/Desktop/自律運用エージェントを比較します。"
---

> 文書基準: 2026年10月

## プロンプティングからエージェントへ

:::note[前提知識と関連ドキュメント]
AIが初めての場合は、[AIを始める](../../ai/getting-started/)と[プロンプトエンジニアリング](../../ai/prompt-engineering/)を先にお読みください。本ドキュメントは、その上で動作する自律エージェントの概念・アーキテクチャ・ベンダープラットフォームに焦点を当てます。組織導入戦略は[エージェント導入ガイド](../../ai/agent-adoption/)を参照してください。
:::

単発の対話では、モデルはプロンプトに応答します。AIエージェントは目標に向けてツールを呼び出し、その結果に基づいて次の手順を決められます。

| 区分 | LLMプロンプティング | AIエージェント |
| --- | --- | --- |
| 実行方式 | 単一リクエスト-レスポンス | 多段階ループ(観察→思考→行動→繰り返し) |
| 外部連携 | 限定的 | ツール呼び出し(API、DB、ファイルシステム) |
| 自律性 | 次の要求は利用者が指定 | 権限と承認ポリシーの範囲内で次の作業を選択 |

**エージェントが不要な場合:** 単純な質疑応答、定型化されたパイプライン(Step Functionsなど)、リアルタイム応答が必要な場合。

---

## エージェントの種類

| 種類 | 対象 | 例 | 特徴 |
| --- | --- | --- | --- |
| **Desktop Agent** (業務) | 全社員 | Claude Cowork、AWS Quick、ChatGPT Work、M365 Copilot、Gemini | ローカルファイル・アプリへのアクセス、Computer Use、MCPコネクタ |
| **Coding Agent** (開発) | エンジニアリング | Kiro、Claude Code、Codex、Grok Build、Copilot、Antigravity、OpenCode | ターミナル/IDE/Git、コード生成・修正・テスト・PR |
| **自律運用エージェント** | DevOps/セキュリティ/FinOps | AWS Ops Agent / AWS Security Agent / AWS Ops Agent for FinOps、Security Copilot、Google SecOps Agents | 実行時間と承認の条件は製品や作業によって異なる |

### Desktop Agent — なぜ登場したのか

Desktop Agentは製品によってローカルのファイルやアプリ、ブラウザ、外部コネクタを使い、複数手順の作業を実行します。

| 区分 | セルフホスティング (OpenClaw、Hermesなど) | マネージド (Claude Cowork、Quick、Copilot) |
| --- | --- | --- |
| 展開 | インストールと更新を自分で管理 | 製品に応じてMDMやSSOで一元管理 |
| モデル | ローカル/個人APIキー | ベンダーホスティング(フロンティアモデル) |
| データ制御 | ローカルデータと連携サービスのポリシーを自分で設定 | DLP、コネクタ制限、監査ログは製品・プランによる |
| 利点 | 実行環境とツール構成の柔軟性 | 管理機能や企業向けツール連携を利用できる |

[Claude Cowork](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile) はWeb・デスクトップ・モバイルからクラウドセッションを利用できます。連携したローカルファイルを扱うには、その端末でClaude Desktopアプリを開いておく必要があります。

:::note
導入評価ではモデルに加えて、データソースの連携範囲、ファイルのアクセス権限、承認・監査機能を確認してください。組織への展開は [エージェント導入ガイド](../../ai/agent-adoption/) を参照してください。
:::

### 自律運用エージェント

ドメインや製品ごとに、対応する業務範囲と実行権限を確認してください。

| ドメイン | AWS | Microsoft | Google Cloud |
| --- | --- | --- | --- |
| セキュリティ | AWS Security Agent (GA) | Security Copilot Phishing Triage (GA) | Google SecOps Triage and Investigation (GA) |
| DevOps/SRE | AWS Ops Agent (GA、旧AWS DevOps Agent) | Azure Copilot Troubleshooting Agent (GA) | Gemini Cloud Assist investigations (Preview、サポート契約か利用承認が必要) |
| FinOps | [AWS Ops Agent for FinOps](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/) (Preview) | Azure Copilot コスト最適化 | — |
| コーディング | Kiro (IDE/CLI/Web) | GitHub Copilot | Antigravity |

- AWS DevOps/SRE: [ネットワーク接続の問題分析](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/) (Preview).
- AWS DevOps/SRE: [コード変更のリスク分析 GA (2027-02-02まで追加料金なし)](https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/).
- AWS DevOps/SRE: [constellations](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/) (チーム横断のインシデント調査を調整).
- AWS DevOps/SRE: [SlackコードチャネルとMicrosoft Teamsの双方向会話](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-devops-agent-slack-code-channels-teams-two-way/)をサポートする(2026-11-19).

### 常時稼働プロアクティブエージェントへの移行

常時稼働エージェントはバックグラウンドで作業を続けられます。プロアクティブエージェントはスケジュールやイベントに応じて作業を提案・実行できます。

製品を比較する際は、次の機能と制約を確認してください。

- **バックグラウンド実行** — アプリを閉じたり端末の電源を切ったりしても作業を継続できるか確認します。
- **実行環境** — クラウド実行やローカル端末へのアクセスに必要な条件を確認します。
- **先回りの確認** — 連携アプリのイベントやスケジュールから実行を開始できるか確認します。
- **機微な操作の制御** — 送信・決済・削除に対する承認・監査機能を確認します。

以下は各ベンダーの代表的な製品です。「区分」はコンシューマー向けか企業向けかを示します。

| 製品 | ベンダー | 公開 | 区分 | ガバナンス・セキュリティの特徴 |
| --- | --- | --- | --- | --- |
| [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) | Meta | 2026.09 | コンシューマー | 専用Secure VMで動作。別個のSentinelエージェントが外部送信を承認し、認証情報を露出せずに利用 |
| [Autopilot](https://learn.microsoft.com/copilot/autopilot/requirements) (旧Scout) | Microsoft | 2026.06～09 | 企業 | エージェント専用IDと承認制御。Frontier Previewで提供 |
| [Quick 常時稼働エージェント](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) | AWS | 2026.09 | 企業 | スケジュール・モニタリングエージェントがクラウドで常時実行。管理者制御(MDM・権限)、Purview DLP連携 |
| [Gemini Spark / Daily Brief](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) | Google | 2026.05 (I/O) | 消費者 | クラウドでバックグラウンド実行。Macアプリで許可したローカルファイルを利用可能 |
| [dots](https://openai.com/index/introducing-dots/) | OpenAI | 2026.09 (DevDay) | 消費者/企業 | クラウドで常時稼働。ChatGPT Plus・Pro・Business・Enterpriseに対応 |
| [Claude Duet](https://claude.com/resources/articles/claude-duet) | Anthropic | 2026.10 | 消費者/チーム | 機微な操作の前に利用者に確認。対象国のPro・Max・Ultra・Teamで待機リストなしで提供 |

:::note
組織に導入する際は、エージェントID、DLPの適用箇所、機微な操作の承認、監査ログを確認してください。導入ポリシーと非人間IDの管理は [エージェント導入ガイド](../../ai/agent-adoption/) を参照してください。
:::

:::caution
常時稼働エージェントには2つの大きなリスクがあります。第一に、長時間の自律実行で**コストが急増**する可能性があります。第二に、外部入力を通じた**クロスアプリのプロンプトインジェクション**にさらされる可能性があります。セッション予算・自動停止、コネクタ許可リスト、送信・決済前の承認ゲートを併せて適用してください。詳細なリスクは下記の[Desktop Agent固有のリスク](#desktop-agent固有のリスク)を参照してください。
:::

---

## アーキテクチャパターン

| パターン | 説明 | 適した場合 |
| --- | --- | --- |
| **ReAct** | 推論と行動を交互に実行 | 単一エージェント、単純なツール呼び出し |
| **Plan-and-Execute** | 全体計画を立ててから順次実行 | 複雑な多段階作業 |
| **マルチエージェント** | 役割別の専門エージェントが協業 | 大規模ワークフロー、ドメイン分離 |
| **Human-in-the-Loop** | 危険な行動の前に人が承認 | プロダクション、高リスク作業 |

---

## エージェントプロトコル — MCP、A2A

| プロトコル | 役割 | 要点 |
| --- | --- | --- |
| [MCP](https://modelcontextprotocol.io/) | エージェント → ツール/データ | 2026-07-28仕様。ステートレスコアと拡張フレームワーク |
| [A2A](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/) | エージェント → エージェント (ベンダー間) | v1.0 (2026年3月の安定版)。複数プロトコルバインディングと署名付きAgent Card |

MCPとA2Aは [Agentic AI Foundation](https://aaif.io/blog/where-a2a-fits-in-the-open-agent-ecosystem) のプロジェクトです。

### MCP 2026-07-28の主な変更

2026-07-28改訂の主な変更点です。

- **ステートレスコア** — プロトコルレベルのセッション(`Mcp-Session-Id`)と`initialize`ハンドシェイクを廃止。サーバーレス/エッジへのデプロイが可能に
- **Extensionsフレームワーク** — 逆順DNS識別子で拡張を識別し、コア仕様とは独立してバージョン管理
- **Tasks** — コアの実験機能を公式拡張に移行し、長時間実行タスクの状態確認に対応
- **MCP Apps** — ホストがサーバーから取得した対話型UIをサンドボックスでレンダリング
- **認可の強化** — OAuth 2.1ベースの認可改善
- **公式非推奨ポリシー** — Roots、Sampling、Loggingがdeprecated表示

AgentCore Gatewayは2026-07-28改訂に対応しています。導入前にクライアントとサーバーそれぞれの対応バージョンと拡張を確認してください。

---

## ベンダー別エージェントプラットフォーム

| ベンダー | プラットフォーム | 特徴 |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | フレームワーク非依存、Harness(マネージド、オープンソースのStrands harnessとは別)、Memory、Gateway(ツール接続・呼び出し)、MCP |
| Azure | [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview) | プロンプト・音声・ホスト型エージェント、MCP、[Agent 365](https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753) によるガバナンス |
| Google | [Gemini platform](https://cloud.google.com/gemini/platform) (旧Gemini Enterprise Agent Platform) | オープンソースのADK、A2A対応、Agent runtime |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm) | Responses APIとホスト型エージェント、MCPツール. [Autonomous AI Database Serverless](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-11-support-mcp-server.htm) — A2AサーバーとMCPサーバーを組み込みツールとしてサポート (2026-11-10提供開始). MCPサーバーは[外部IdPサインイン](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-12-extauth-support-mcp.htm)をサポートする(2026-12-10). |

- Bedrock AgentCore: [Payments](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/) (2026-08-18 GA), [2026-11-29に電子商取引の決済を追加](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/).
- Bedrock AgentCore: [Connections](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/) (Preview、Harnessの外部ツール連携), [エージェント・フリートのコスト可視化](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/) (Preview).
- Amazon Bedrock: [Claude Managed Agents](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) (Preview、ツールは顧客のAWSアカウントで実行)、[Managed Agents for OpenAI](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai.html) (Preview、ローカルツールは顧客の実行環境で動作可能)。
- Gemini platform: [IAM Agent Identity](https://docs.cloud.google.com/iam/docs/release-notes#November_23_2026) (GA、エージェント自身のIDで外部サービスやCloud Run・GKEのワークロードに認証). [リージョン・マルチリージョンエンドポイント](https://docs.cloud.google.com/iam/docs/release-notes#December_08_2026)はGA(2026-12-08).
- Gemini platform: [GKE](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes-new-features) — Agent Sandbox (GA)、Agent Substrate (GA, GKE Standard)、Agent Identity for GKE (GA)、Agent Gateway (Preview、Rapidチャネル).
- Gemini platform: [CELポリシー](https://docs.cloud.google.com/gemini/platform/govern/policies/configure-cel-policies) (Preview、MCPツール呼び出しの引数をルールで検査して許可・拒否).

### エージェントレジストリとゲートウェイ

組織でエージェントとツールが増えると、チームごとに同じ機能を重複して作り、「誰が何を作ったか」の追跡が難しくなります。これに対処する2つの層があります — **レジストリ(Registry)** は何が存在するかを探すカタログであり、**ゲートウェイ(Gateway)** はツール呼び出しが実際に通過するランタイムの入口です。両者は代替ではなく補完の関係です。

| 区分 | エージェントレジストリ | エージェントゲートウェイ |
| --- | --- | --- |
| 役割 | 発見・メタデータカタログ・ガバナンス | ツール呼び出し中継・プロトコル変換・ランタイム認証 |
| 扱うもの | エージェント・ツール・スキル・MCPサーバーのレコード(所有者、プロトコル、公開機能、呼び出し方法) | REST・Lambda・Smithy・MCPを呼び出し可能なMCPツールに変換 |
| 主な作業 | 検索、公開承認(キュレーション)、所有権追跡 | ingress・egress認証、ルーティング、監査ログ |

:::note
レジストリへの登録は「何が存在するか」を識別するものであり、実行権限を付与するものではありません。呼び出し時点の権限・隔離はゲートウェイとランタイムガードレールが別途担当します。全社的なエージェントガバナンスの構築手順は[エージェント導入ガイド](../../ai/agent-adoption/)を参照してください。
:::

主要ベンダーがレジストリ/ディレクトリサービスを提供しており、多くは自社だけでなく他プロバイダー・オンプレミスのエージェントまで登録範囲を広げています。ただし強調点はベンダーごとに異なります。

| ベンダー | サービス | 状態・焦点 |
| --- | --- | --- |
| AWS | [Agent Registry](https://aws.amazon.com/bedrock/agentcore/) (Bedrock AgentCore) | 2026.08 GA。エージェント・ツール・スキル・MCPサーバーのカタログ、キュレーター承認、IAM・OAuth(JWT) |
| Google Cloud | [Agent Registry](https://docs.cloud.google.com/agent-registry/overview) (Gemini Enterprise Agent Platform) | GA。MCPサーバー・ツール・エージェントのカタログ、ランタイム自動登録(一部Preview) |
| Microsoft | [Entra Agent Registry](https://learn.microsoft.com/entra/agent-id/identity-platform/what-is-agent-registry) (Entra Agent ID) | Preview。ID・ディレクトリの観点 — 他社ビルダー・マルチプラットフォームのエージェントのインベントリ可視性 |

:::note[誰に適しているか]
- **エージェントを作る人(開発者・非開発者)** — 必要な機能が既にあるかを検索して再利用し、インストール前にそのエージェント・ツールが何をするかをレコードで確認します。自分が作ったものを登録すれば、組織内で発見・再利用される資産になります。キュレーションが有効なレジストリでは、公開はレビューを経てから検索に表示されます。
- **IT・プラットフォーム管理** — 組織全体のエージェント・ツール・MCPサーバーのインベントリと公開承認プロセスを運用し、IAM・OAuth認証と暗号化・監査でアクセスを統制します。可視性の範囲は登録・収集の対象によって変わるため、実行統制はゲートウェイ・ランタイムポリシーで別途適用します。
:::

### オープンソースフレームワーク

| フレームワーク | 特徴 |
| --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | ステートマシンベースのマルチエージェント |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 役割ベースの協業 |
| [Strands Agents](https://strandsagents.com/) | AWSオープンソース、モデル非依存。SDK(部品を自ら組み立て)+ harness(組み合わせ層。`create_harness()`で完成形エージェントを返す、公開2026-09-21) |
| [AG2](https://ag2.ai/)(旧AutoGen) | コミュニティフォーク、オープンソースAgentOS |
| [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/) | AutoGen後継、2026.04 GA |

:::note[Strandsの3層構造]
- **SDK** — エージェントの構成要素(部品)を自ら組み立てるライブラリ。
- **harness** — SDK上の薄い組み合わせ層。ツール・コンテキスト・セッション・メモリ・フックとシステムプロンプトを構成した標準のStrands Agentを返し、すべてのデフォルト設定は変更できます。
- **Bedrock AgentCore** — エージェントをマネージド環境でホストする別のランタイム層。

harnessはローカルでも任意のクラウドでも実行できます。
:::

---

## コーディングエージェント

| 製品 | 提供社 | 特徴 |
| --- | --- | --- |
| [Kiro](https://kiro.dev/) | AWS | Spec-driven、Hooks、IDE/CLI/Web |
| [Claude Code](https://github.com/anthropics/claude-code) | Anthropic | Agent Teams、29 hooks、プラグイン |
| [Codex](https://openai.com/codex/) | OpenAI | 並列エージェント、Computer Use |
| [Grok Build](https://x.ai/news/grok-build-cli) | xAI | 8並列サブエージェント、Git worktree分離 |
| [GitHub Copilot](https://github.com/features/copilot) | Microsoft | Agent Mode、Agent Merge、Cloud Sessions |
| [Antigravity](https://antigravity.google/) | Google | Agent-first IDE、Managed Agents, [`/swarm`](https://antigravity.google/docs/swarm/) (Preview、1つのプロンプトの作業を複数のエージェントが分担) |
| [OpenCode](https://opencode.ai/) | Anomaly | オープンソース、モデル非依存 |

:::note
Claude Codeは100万（1M）トークンのコンテキストをサポートします（2026年3月GA）。Max・Team・Enterpriseプランでは大規模コードベース全体を1セッションで扱うのに活用でき、対応モデル・条件は[公式文書](https://claude.com/blog/1m-context-ga)で確認してください。
:::

---

## デプロイと運用

| 項目 | 内容 |
| --- | --- |
| **コスト** | モデルとツールの反復呼び出しに備え、タスクごとのコストを計測し予算と反復回数の上限を設定 |
| **評価** | タスク成功率、ツール選択精度、ハルシネーション率。ベンダー別評価サービスを活用 |
| **可観測性** | OpenTelemetryベースのトレーシング。エージェント特化の指標は[LLMOps](../../ai/llmops/)参照 |
| **セキュリティ** | プロンプトインジェクション、権限昇格、データ流出、無限ループ。詳細は[AIセキュリティ](../../security/ai-security/)参照 |

### Desktop Agent固有のリスク

| リスク | 対応 |
| --- | --- |
| 長時間実行によるコスト急増 | セッション予算、自動停止 |
| クロスアプリインジェクション | コネクタ許可リスト、入力サニタイズ |
| 自律エージェントのドリフト | チェックポイント、kill switch、diffレビュー |
| シャドーAI | 公式Desktop Agentで同等の体験を提供 |

---

## チェックリスト

- [ ] エージェントが必要な作業か判断(単純なプロンプトで十分か)
- [ ] ツールごとの最小権限 + ホワイトリスト
- [ ] ガードレール(入力/出力/実行の制限)
- [ ] Human-in-the-Loopポリシー
- [ ] トレーシング・モニタリング(OpenTelemetry)
- [ ] コスト予算とサーキットブレーカー
- [ ] 多数のエージェント運用時: エージェント・ツール・MCPサーバーのインベントリ(レジストリ)と公開承認プロセス — 実行統制はゲートウェイ・ランタイムポリシーで別途適用
- [ ] 導入戦略は[エージェント導入ガイド](../../ai/agent-adoption/)参照

## 関連ドキュメント

- [エージェント導入ガイド](../../ai/agent-adoption/) — AX戦略、ロールアウト、ガバナンス
- [AIプラットフォームとモデル比較](../../ai/ai-ml/) — モデルカタログ
- [LLMOps](../../ai/llmops/) — エージェントの可観測性、評価、コスト
- [AIセキュリティ](../../security/ai-security/) — ガードレール、プロンプトインジェクション
- [LLMチャネル選定ガイド](../../ai/1p-vs-3p/) — Seat vs API、チャネルパターン
- [現場デプロイ (Field Deployment)](../../about-cloud/field-deployment/) — 顧客環境でエージェントを本番に定着させ、ゴーライブ・Human-in-the-Loopを判断する役割

## 参考資料

- [Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/)
- [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-get-started.html) · [Google Agent Registry](https://docs.cloud.google.com/agent-registry/overview) · [Microsoft Entra Agent Registry](https://learn.microsoft.com/entra/agent-id/identity-platform/what-is-agent-registry)
- [Microsoft Foundry Agents](https://learn.microsoft.com/azure/ai-foundry/agents/)
- [Gemini Agent Platform](https://cloud.google.com/products/agent-builder)
- [MCP](https://modelcontextprotocol.io/) · [MCP 2026-07-28 Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) · [A2A](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/)
- [Kiro](https://kiro.dev/) · [Claude Code](https://github.com/anthropics/claude-code) · [Codex](https://openai.com/codex/)
- プロアクティブエージェント: [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [Microsoft Scout](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) · [Microsoft Copilot (Home・Code・Autopilot)](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) · [AWS Quick](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) · [Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [OpenAI DevDay 2026](https://openai.com/devday/2026/) · [Claude Duet](https://claude.com/resources/articles/claude-duet)
