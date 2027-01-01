---
title: "AIプラットフォームとモデル比較"
description: "ベンダー別のAIプラットフォーム、モデルカタログ、GPU/AIチップ、Applied AIサービスを比較します。"
---

> 文書基準: 2026年12月 | この文書は変化の速い領域であり、四半期ごとのレビュー対象です。

## 概要

:::note
**AIが初めての方は** まず[AIを始める](../../ai/getting-started/)をお読みになることをお勧めします。本文書はAIサービスの比較に焦点を当てています。
:::

### 従来型MLから生成AIまで

| 世代 | 主要技術 | 特徴 | クラウドサービス例 |
| --- | --- | --- | --- |
| **従来型ML** | 回帰、分類、クラスタリング | 定型データベース、フィーチャーエンジニアリングが必要 | SageMaker, Azure ML, Gemini platform(旧Vertex AI) |
| **ディープラーニング** | CNN, RNN, Transformer | 非定型データ(画像、テキスト、音声)の処理。GPU必須 | GPUインスタンス、マネージド学習プラットフォーム |
| **生成AI** | ファウンデーションモデル (LLM、マルチモーダル) | テキスト/画像/コード生成。API呼び出しで利用 | Bedrock, Microsoft Foundry, Gemini |
| **エージェンティックAI** | LLM + ツール呼び出し + 自律実行 | 目標を与えると自ら計画・実行・検証 | AgentCore, Foundry Agents, [詳細→](../../ai/agents/) |

**パラダイムシフト:** 従来型MLは「データを集めてモデルを直接学習する」方式でした。2017年にGoogleが発表した**Transformerアーキテクチャ**("Attention Is All You Need")が転換点となりました。大規模テキストを並列で学習できるようになったことでGPT、BERTなどのファウンデーションモデルが誕生し、その後「すでに学習済みのモデルをAPIで呼び出す」生成AI時代が幕を開けました。エージェンティックAIでは、このモデルがツールを使って「自ら作業を完遂する」段階へと進化しています。

:::note
上記の表はモデル選択・技術的特徴の観点からの詳細説明です。各世代が何であり、どの使う方法につながるかについての入門的な概観は[AI入門 — 背景: AI技術の系譜](../../ai/getting-started/#背景-ai技術の系譜)を参照してください。
:::

### こんな状況で役立ちます

- **チャットボット/問い合わせ自動化** — 顧客問い合わせに24時間対応したいとき
- **文書要約/分類** — 大量の報告書、メール、契約書を素早く分析したいとき
- **翻訳/コンテンツ生成** — 多言語対応、マーケティングコピー生成、製品説明の自動化
- **コード作成/レビュー** — 開発生産性の向上、セキュリティ脆弱性の検出
- **データ分析** — 自然言語の質問でデータインサイトを得る

オンプレミスでAI/MLを行うには、GPUサーバーの購入、フレームワークのインストール、学習インフラの構成を自ら行う必要があります。クラウドではGPUを時間単位でレンタルし、マネージドプラットフォームでモデルを学習・デプロイできます。

## 生成AIモデルの種類

| 種類 | 入力 → 出力 | 代表的サービス | ユースケース |
| --- | --- | --- | --- |
| **テキスト (LLM)** | テキスト → テキスト | GPT-6系, Claude Opus 5.6, Gemini 4系 | チャットボット、要約、コード生成 |
| **画像生成** | テキスト → 画像 | GPT Image系, MAI-Image, Gemini画像モデル(Nano Banana 3 GA等) | マーケティング、デザイン |
| **音声 (TTS/STT)** | テキスト ↔ 音声 | Polly, Nova Sonic, MAI-Voice, Azure Speech, Cloud TTS | 議事録、ARS、アクセシビリティ、音声エージェント |
| **動画生成** | テキスト → 動画 | Nova Reel（2026-09-30 EOL）, Veo 3.1, Gemini Omni 1.2 Flash | 広告、ショート動画 |
| **動画理解** | 動画 → テキスト | Bedrock（TwelveLabs Pegasus）、Gemini platform（Gemini）、Azure Content Understanding、OCI Generative AI（Video Understanding） | 動画検索、シーン分析、字幕・要約 |
| **マルチモーダル** | テキスト+画像(+音声等はモデルごと) → テキスト | GPT-6系, Gemini 4系, Claude Opus 5.6 | 文書理解、画像分析 |
| **エンベディング** | テキスト/画像 → ベクトル | Titan Embeddings, Gemini Embedding, Cohere Embed | RAG、類似度検索 |

:::note
**動画理解**は動画を入力として受け取り、テキストで説明・検索・要約する範疇で、動画をベクトルに変換するエンベディング（例：TwelveLabs Marengo）とは役割が異なります。各サービスの提供状況や段階はクラウドごとに異なります — リージョンや対象顧客が限定される場合（例：Bedrockはクロスリージョン推論でのみ提供）や、Preview/GAの段階が分かれる場合があるため、導入前に各ベンダーの公式ドキュメントで最新状況を確認してください。
:::

### 意思決定モデル（System One・非生成型）

上記の種類の多くはコンテンツを**生成**しますが、テキストを生成せず、**定義済みの質問に構造化された判定を返す**モデル群が2026年9月を起点に急速に形成されています。ベンダーはこれらを「意思決定モデル（decision model）」または「System One モデル」と呼びます。状態（state）とタイプの定まった質問を受け取り、**選択肢・スコア・確率に較正された信頼度（calibration）を付けて**返すため、ソフトウェアは自由テキストをパースせずに結果をそのまま分岐条件として使えます。柔軟性を手放す代わりに、**低遅延・高効率・常に列挙された選択肢内での応答**を得られますが、複雑な推論・生成（コーディング・要約・チャットボット）には不向きです。

| モデル | 提供元 | 形態 | 特徴 |
| --- | --- | --- | --- |
| **Jev** | TypeSafe AI | ホステッド | TypeSafeが「System One」と名付けて2026年9月中旬に公開したモデル。タイプ質問（Noul・Choice・Score）に確率・信頼度の判定を返す。コンテキスト32,000トークン、入力100万トークンあたり$0.042・出力課金なし、zero data retention。[Cloudflare Workers AI](https://developers.cloudflare.com/ai/models/typesafe/jev/)経由で提供 |
| **GLiNER2.5-Decide** | Fastino Labs | オープンウェイト（Apache 2.0） | 2026年9月下旬公開。モデルカード基準で340Mパラメータ、**GPUなしのCPUでも実行**。DeBERTa-v3エンコーダベースで、ルーティング・感情・yes/noゲート・順位スコアなどの運用判定に特化。確率分布・信頼度・制約充足メタデータを返す。オープンソース[GLiNER2](https://github.com/fastino-ai/GLiNER2)系列の意思決定派生 |
| **Strands Decider 2B** | Strands Labs | オープンウェイト（Apache 2.0） | 2026年10月初旬公開。ローカル（CPU・CUDA・MPS・MLX）実行、選択肢分布に基づく信頼度を提供。配布物はアダプタ・ヘッドで、Qwenベース重みは別途ダウンロードが必要。[ブログ](https://strandsagents.com/blog/introducing-strands-decider/) · [GitHub](https://github.com/strands-labs/strands-decider) |

Strands Decider 2BはQwen3.5-2Bデコーダから生成ヘッドを除去し、ポインタヘッド（約100万パラメータ）を載せて列挙された選択肢の一つを指す方式であり、遅延は自社測定基準でタスク・ハードウェアにより大きく変動します（例：RTX 3090で全体中央値約115ms）。

上記のモデルは似た入出力規約を共有しつつ、**デプロイ形態**（ホステッド ↔ オープンウェイト）と**実行環境**（マネージドAPI ↔ ローカルCPU/GPU）で分かれます。選択軸は「どこで動かすか（データ移転制約・エッジの有無）」と「要求精度・遅延」です。主要クラウドベンダーもこの領域に参入しており、Google Cloud Gemini platformはマルチモーダル共有入力に対し出力トークン0で較正済み確率判定を返すDecisions APIとGemini Decision 2を提供しています（Preview、2026.12；global・us・euエンドポイント限定）。

:::note
意思決定モデルは、分類・ルーティング・ポリシー判定など**決定が明確に列挙されるタスク**に適しています。自由記述・要約・生成が必要な場合は依然として生成型LLMが適しており、両者は代替ではなく用途が異なります。このカテゴリは2026年9月のJev公開直後からオープンソース再実装を含めて急速に増えているため、導入前にサポートされる質問タイプ・評価精度・較正品質を自社データで検証してください。公開されているベンチマーク値の多くはベンダー自社測定であるため、独立検証なしに順位・優位の主張をそのまま受け取らないでください。
:::

## 生成AIサービス

### ファウンデーションモデルAPI

自らモデルを学習させることなく、ベンダーがホスティングする大規模言語モデル(LLM)をAPIで呼び出します。各ベンダーは自社開発モデルとパートナーモデルを併せて提供しており、エコシステムが急速に拡大しています。

| モデル提供社 | 主要モデル | 1P (直接) | 3P (クラウド提供) |
| --- | --- | --- | --- |
| **OpenAI** | GPT-6系(GPT-6.3 Astraフラッグシップ / GPT-6.2 Sol汎用 / GPT-6.1 Terra視覚・コンピュータ操作 / GPT-6 Luna低コスト)、GPT-5.6 | [api.openai.com](https://platform.openai.com/) | Azure Foundry, Bedrock |
| **Anthropic** | Claude Fable 5.2, Opus 5.6, Sonnet 5.6, Haiku 5.5 | [api.anthropic.com](https://platform.claude.com/) | Bedrock, Vertex AI, Foundry |
| **Google** | Gemini 4系(Carbon/Neon/Hydrogen/Argon)・Gemini HeliumとGemini 3.x Flash系 (世代・バリアント・Preview/GAは[公式文書](https://ai.google.dev/)で確認)、Gemini Omni | [Gemini API](https://ai.google.dev/) | Vertex AI (ネイティブ) |
| **SpaceXAI (旧xAI)** | Grok 4.7, Grok Imagine | [docs.grok.com](https://docs.grok.com/developers/models) | OCI, Vertex AI, Bedrock, Azure |
| **Moonshot AI** | Kimi K3.1 Pro、[Kimi K3.2 Flash](https://aws.amazon.com/about-aws/whats-new/2026/12/kimi-k3-2-flash-available-amazon-bedrock/)（オープンウェイト・ネイティブマルチモーダル、1Mコンテキスト・明示的プロンプトキャッシュ、Bedrock商用リージョンでクロスリージョン推論提供、2026.12）、Kimi K3（オープンウェイト） | [platform.kimi.ai](https://platform.kimi.ai/) | Bedrock, Azure Foundry, OCI(インポート), セルフホスティング |
| **Meta** | Llama 4 (オープンウェイト)、Muse系 | [dev.meta.ai](https://dev.meta.ai/) | Bedrock, Vertex, Azure, OCI (ホスティング) |
| **Amazon** | Nova 1(Premier/Pro/Lite/Micro/Sonic等) + **Nova 2**(Lite・2 Sonic・2.5 Sonic音声等、BedrockでActive)、**Amazon Ergo-1.0**(オープンウェイトMoE、2026年12月GA) | — (Bedrock専用) | Bedrock |
| **Microsoft** | MAI (Image/Voice/Transcribe) | — (Foundry専用) | Azure Foundry |
| **Mistral** | Mistral 5 Flash, Mistral 5 Nano(オープンウェイトMoE)、Large 4, Small 4 (Codestral 25.08は2026-12-31終了) | [api.mistral.ai](https://docs.mistral.ai/) | Bedrock, Azure, Vertex |
| **Upstage** | Solar Pro 4、Solar Mini 4.5、Solar Open 2（オープンウェイト。API提供は2026-08-12終了。Solar Pro 3の版は2026-10-30に非推奨） | [console.upstage.ai](https://console.upstage.ai/) | AWS/Azure Marketplace |
| **LG AI Research** | EXAONE 4.x | 直接契約 | セルフホスティング(Hugging Face) |

:::note
**1P(直接)と3P(クラウド提供)の違い** — 同じモデルでもチャネルによって機能範囲、クォータ、請求方式が異なります。チャネル選択基準は[LLMチャネル選択ガイド](../../ai/1p-vs-3p/)を参照してください。
:::

:::note
**Anthropicのティアとバージョン番号** — Claude Fable 5.2はOpus 5.6より上位(高難度)のティアです。ティアごとに改訂周期が異なるため、下位ティアのバージョン番号が上位ティアより大きくなることがあります(例: Opus 5.6とFable 5.2)。数字だけでティアや世代の新旧を判断しないでください。Opus 5.6とSonnet 5.6は2026年12月21日に提供が始まりました。Opus 5.6は、ZDR(zero data retention)の利用資格がない組織に30日間のデータ保持を求めるため、切り替え前に[データ保持の要件](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)を確認してください。Claude Mythos 5.2は検証プログラムに参加した組織にのみ提供されるため、この表から除外しています。
:::

### クラウドプラットフォーム別の特徴

上記のモデルをホスティングするクラウドプラットフォームは、それぞれ独自の付加価値を提供します。

| プラットフォーム | 強み |
| --- | --- |
| [Amazon Bedrock](https://aws.amazon.com/bedrock/) | マルチモデル単一API、AgentCore、AWS IAM/VPC統合 |
| [Microsoft Foundry](https://azure.microsoft.com/products/ai-foundry) | OpenAI主力チャネル、M365/GitHub統合、Foundry Local(閉域網)、PTU |
| [Gemini platform (旧Vertex AI)](https://cloud.google.com/gemini/platform) | Geminiネイティブ、1Mトークンのコンテキスト(Gemini 4)、Model Garden 200+モデル、ADK |
| [OCI Enterprise AI](https://docs.oracle.com/iaas/Content/generative-ai/home.htm) | Oracle DB統合、専用GPUクラスター(RDMA)、イグレス10TB無料 |

### AIエージェント / RAG

| ベンダー | エージェントプラットフォーム | RAG |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | [Bedrock Knowledge Bases](https://aws.amazon.com/bedrock/knowledge-bases/) — Managed KB(Smart Parsing, Agentic Retriever), [Bedrock Web Search](https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html) |
| Azure | [Microsoft Foundry Agents](https://learn.microsoft.com/azure/foundry/agents/overview) | Azure AI Search |
| Google Cloud | [Gemini Enterprise Agent Platform](https://cloud.google.com/products/agent-builder) | RAG Engine |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/iaas/Content/generative-ai/agents.htm) | OCI Search連携 |

### コードアシスタント / AIエージェント

コーディングエージェント(Kiro, Claude Code, Codex, Copilotなど)とエージェントプラットフォーム(AgentCore, Foundry Agentsなど)は[AIエージェント](../../ai/agents/)で扱います。

## MLプラットフォーム

自らモデルを学習・デプロイする必要がある場合に使用します。

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | SageMaker AI | 学習、チューニング、デプロイ、MLOps統合プラットフォーム |
| Azure | Azure Machine Learning | ノートブック、AutoML、パイプライン、モデルレジストリ |
| Google Cloud | Gemini platform(旧Vertex AI) | 学習、デプロイ、パイプライン、Feature store統合 |
| OCI | OCI Data Science | ノートブック、モデル学習/デプロイ、パイプライン |

### GPU / AIアクセラレータ

モデルの学習・推論に使うベンダー別GPUインスタンス（Blackwell B200/GB200、Hopper H100/H200、A100）、自社AIチップ（AWS Trainium/Inferentia、Azure Maia、Google TPU）、予約・スポットオプションは、[マルチクラウドAI — GPU可用性](../../ai/multicloud-ai/#gpu可用性)に世代別スペック・性能・リージョン可用性とあわせて一元的に整理しています。

GPUインスタンスを選んだら、それらをどうクラスターにまとめて学習・推論するか（通信網・配置・分散学習・Kubernetes・容量・コスト）は[GPUインフラ](../../ai/gpu-infra/workload-and-architecture/)の文書群で扱います。

## 主な違い

**Amazon Bedrock** — Nova 2 LiteやNova 2.5 SonicなどのAmazon Nova、オープンウェイトのAmazon Ergo-1.0（2026年12月GA）、Anthropic Claude、OpenAI GPTシリーズ（フラッグシップのGPT-6.3 Astra 2026年12月GAを含む）などにBedrock APIでアクセスできます。Novaの世代と提供状況は[公式モデル一覧](https://aws.amazon.com/nova/models/)を参照してください。AIエージェントの運用にはAgentCoreを利用できます。

**Microsoft Foundry** — 旧Azure AI Foundryがブランドを統合した上位プラットフォームです。OpenAIモデル(GPT-6系 — GPT-6.3 Astra・GPT-6.2 Sol・GPT-6.1 Terra・GPT-6 Luna等、GPT-5.6系列)をエンタープライズ環境で利用できる主要な経路であり、Anthropic、Metaなど他社モデルも幅広く提供します。自社の**MAIモデル群**(MAI-Image-2.6 GA・2.7 Preview、Voice、Transcribe — 状態は[Foundryモデル文書](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)で確認)と**Foundry Local**(ローカル/閉域網実行)が追加されました。Microsoft 365、GitHub、Power Platformなど既存のMicrosoftエコシステムとの深い統合が最大の強みです。

**Gemini Enterprise Agent Platform** — 旧Vertex AIがエージェント中心に全面刷新されたプラットフォームです。Google自社の**Gemini 4系**(Carbon/Neon/Hydrogen/Argon)と**Gemini Helium**、Gemini 3.x Flash系(各バリエーションの世代・Preview/GA・上限は[公式文書](https://cloud.google.com/vertex-ai/generative-ai/docs)で確認)のネイティブなマルチモーダル能力とTPUインフラが強みです。長文コンテキスト・推論モード・**Gemini Omni**(マルチモーダル)や、Agent Studioを通じたローコードエージェント開発、Google Search/BigQueryとの連携が差別化ポイントです。Gemini Helium(2026-12-18 GA)・Neon・Carbonは検証済みのエンタープライズ顧客と一部のリージョンに限定して提供され、Gemini 4 ArgonはGemini API(1P)では2026-12-15に廃止され既存プロジェクトのリクエストはCarbonへ自動ルーティングされますが、Agent PlatformではGAとして提供されます。画像生成・編集モデルのGemini Nano Banana 3は一般提供されていますが（GA、2026.12）、グローバルエンドポイント（`locations/global`）専用であり、提供開始時点でデータレジデンシおよびCMEKには非対応です。

**OCI Enterprise AI** — Cohere、Meta Llama、Grokなどのモデルと専用AIクラスター（Dedicated AI Cluster）を提供します。OCIはRDMAネットワーキングに対応するベアメタルGPUインスタンスも提供します。AI Guardrailsはコンテンツモデレーション、PII検出、プロンプトインジェクション検出に対応します。Enterprise AI Agentsでは、OCI Responses APIまたはマネージドホスティングを通じてエージェントを実行でき、OCI Responses APIは専用AIクラスターでホストするインポートモデル（imported models）の呼び出しにも対応しています（2026年12月に対応モデル4種を追加）。米国の顧客は、OCI MarketplaceでOpenAI APIとCodexの利用権を購入する際に、条件を満たすOracle Universal Creditsを適用できます。2026年12月には、インポート可能なモデルに[Qwen3-Reranker-8B](https://docs.oracle.com/iaas/releasenotes/generative-ai/qwen3-reranker-8b.htm)と[MiniMax-M3.1-Flash](https://docs.oracle.com/iaas/releasenotes/generative-ai/minimax-m3-1-flash.htm)が加わり、FP8量子化版のGLM-5.3は[H200_X8](https://docs.oracle.com/iaas/releasenotes/generative-ai/glm-5-3-fp8-h200.htm)ユニットシェイプにも対応しました。[Smart model router](https://docs.oracle.com/iaas/Content/generative-ai/model-region-routing.htm)はオンデマンドのモデル呼び出しを許可されたOCIリージョンのいずれかに送り、商用リージョン（OC1）では優先リージョンをプロファイルまたはリクエストヘッダーで指定できます（2026-12-18）。外部でホストされるモデルでは、OCIリージョンを選択してもモデル提供元の処理場所は決まらないため、データの所在に関する要件は別途確認が必要です。

:::tip[AIシステムライフサイクルとエンタープライズ導入マトリクス]
AIシステムの7段階エンドツーエンドライフサイクル(AI System Life Cycle)、対象ペルソナおよび責任境界別4-Tier導入マトリクス、技術タスク別選択ガイド、そしてMLOps vs LLMOpsの運用体系は、[AIシステムライフサイクルとエンジニアリング](../../ai/lifecycle/)で独立して詳しく解説しています。
:::

## AI活用の拡張方向

### Applied AI (業界別完成型サービス)

| 領域 | ベンダーサービス | トレンド (2025-2026) |
| --- | --- | --- |
| コンタクトセンター | Amazon Connect Customer, Dynamics 365 Contact Center, Google Cloud CCAI Platform | オペレーター支援と顧客対応の自動化 |
| 文書処理 | Amazon Textract, Azure Document Intelligence, Google Cloud Document AI | OCRと構造化データの抽出 |
| BI | AWS Quick, Copilot in Power BI, Gemini in Looker | 自然言語による問い合わせとデータ分析 |
| ヘルスケア | Amazon Connect Health, Microsoft Healthcare agent service | 患者対応と医療従事者の業務支援 |

### Physical AI (物理世界との接続)

センサー・ロボット・設備など物理世界とAIを接続するPhysical AI(エッジ推論、デジタルツイン・シミュレーション、ロボティクス基盤モデル)は、別文書[Physical AI](../../ai/physical-ai/overview/)でベンダー中立の視点から詳しく扱います。

## マルチクラウドモデルアクセスの変化 (2025-2026)

2025～2026年には、モデル提供各社がクラウドでの提供経路を拡大しました。OpenAIとMicrosoftも契約を改定し、OpenAIが複数のクラウドを通じて製品を提供できるようになりました。

| 時期 | イベント | 影響 |
| --- | --- | --- |
| 2026.04 | **OpenAI–Microsoft間の契約改定** | Microsoftのライセンスが非独占となり、Azureでの先行提供の原則は継続 |
| 2026.04～06 | **OpenAIモデルをBedrockで提供** | 4月に限定プレビューが始まり、6月にGPT-5.5とGPT-5.4を一般提供 |
| 2025～2026 | **Grokのマルチクラウド提供** | Azure AI FoundryでGrok 4（2025.09）、Google Cloud・OCI・BedrockでGrok 4.7を提供（BedrockのAWS GovCloud (US)は2026.10に追加） |
| 2025-2026 | **Anthropic Claudeのチャネル強化** | Bedrock/Vertexに加え、Microsoft Foundryでも提供 |
| 2026.09 | **GPT-6シリーズとClaude Opus 5.5の提供開始** | GPT-6 Astra・Sol・LunaはOpenAI API、Claude Opus 5.5はClaude API・Bedrock・Google Cloud・Foundryで提供 |
| 2026.11 | **Gemini 4・Claude Fable 5.2の提供開始** | Gemini 4(Hydrogen・Carbon・Neon)がGemini Enterprise Agent PlatformでGA、Fable 5.2がAPI・Bedrock・Vertex・Foundryで提供 |
| 2026.12 | **Amazon Ergo-1.0 Bedrock GA** | AWS自社開発のオープンウェイトモデルをBedrockで提供し、重みはHugging Faceからも入手可能 |

**運用上の示唆:**

- 単一のクラウドベンダーに縛られず、複数の経路で同一モデルにアクセスできるようになりました
- モデル選択時に「どのモデルか」だけでなく「どのプラットフォームからアクセスするとコスト/SLA/リージョンが有利か」が意思決定基準となります
- [マルチクラウドAI](../../ai/multicloud-ai/)でベンダーの組み合わせ戦略を詳しく扱います

## 推論コスト最適化

生成AIの主なコストは**推論(inference)** で発生します。2025-2026年にベンダーが導入したコスト削減オプションです。

| 戦略 | 説明 | ベンダー対応 |
| --- | --- | --- |
| **Flex/バッチ推論** | 応答の遅延を許容できる処理にFlex料金ティアまたは非同期バッチを使ってコストを削減 | Amazon Bedrock Flex, Azure OpenAI Batch API, Geminiのバッチ推論 |
| **モデルルーティング** | リクエストの複雑さに応じて軽量モデルと高性能モデルに振り分け | Bedrock intelligent prompt routing, Bedrock smart routing（一部の顧客向けプレビュー）, 独自実装 |
| **プロンプトキャッシング** | 共通のプロンプト接頭部やコンテキストを再利用し、キャッシュヒット時の入力コストを削減 | Anthropic Prompt Caching, OpenAI Prompt Caching, Gemini Context Caching |
| **長期コンテキスト vs RAG** | モデルのコンテキストウィンドウ拡張(1M+トークン)によりRAGなしでも十分な場合が発生 | Gemini 4系, Claude Opus系 |
| **GPUインスタンスのコスト比較** | 必要なGPUと処理量を基準にインスタンスのコストを比較 | 各ベンダーの公式料金ページを参照 |

:::note
推論コストはモデル別、ベンダー別に随時変更されます。正確な現在の価格は各ベンダーの公式価格ページを確認してください。コストトラッキングと予算管理は[LLMOps](../../ai/llmops/)で詳しく扱います。
:::

## よくある間違い

- **Fine-tuningから開始** — RAGで十分な問題をFine-tuningで解決しようとし、コストと時間を浪費。RAGをまず試すべき
- **モデルバージョンを固定しない** — ベンダーがモデルを更新すると既存プロンプトの挙動が変わり、プロダクション品質が突然低下する
- **単一モデルで全ワークロードを処理** — 単純な分類作業にも最大級のモデルを使用し、コストが不必要に増加。タスク別のモデル分離が必要

## チェックリスト

- [ ] ワークロード特性(対話、要約、コード生成など)に合ったモデルを選択し、コスト/品質を比較したか
- [ ] モデルID/バージョンをコードに固定し、アップグレード時は評価を経て切り替えているか
- [ ] RAG → Fine-tuning → 直接学習の順で段階的にアプローチしているか

## 参考資料

### AWS

- [Amazon Bedrock文書](https://docs.aws.amazon.com/ja_jp/bedrock/)
- [Amazon SageMaker AI文書](https://docs.aws.amazon.com/ja_jp/sagemaker/)
- [Kiro](https://kiro.dev/)

### Azure

- [Microsoft Foundry文書](https://learn.microsoft.com/ja-jp/azure/foundry/)
- [Azure Machine Learning文書](https://learn.microsoft.com/ja-jp/azure/machine-learning/)

### Google Cloud

- [Google Cloud Geminiプラットフォーム文書](https://docs.cloud.google.com/gemini/platform)
- [Gemini API文書](https://aistudio.google.com/docs)

### OCI

- [OCI AI Services文書](https://www.oracle.com/artificial-intelligence/ai-services/)
- [OCI Data Science文書](https://docs.oracle.com/en-us/iaas/Content/data-science/using/home.htm)
- [OCI Enterprise AI(旧OCI Generative AI)文書](https://docs.oracle.com/en-us/iaas/Content/generative-ai/home.htm)
