---
title: "プロンプトエンジニアリング"
description: "プロンプトエンジニアリングの主要パターン(Few-shot、Chain-of-Thought、ReAct)とベンダー公式ガイドを結び付けます。"
---

> 文書基準: 2026年12月

:::note
LLM/プロンプトが初めての方は、まず[AI入門](../../ai/getting-started/)をお読みください。
:::

## プロンプトエンジニアリングとは

プロンプトエンジニアリングは「**モデルにどのように質問・指示すれば望む答えが得られるか**」を扱います。同じモデルでもプロンプト次第で出力品質が大きく変わります。

Anthropicの公式文書は、プロンプトを改善する前に**成功基準の定義、その基準に対する経験的なテスト、改善する初稿**を先に用意するよう求めています。単に「良いプロンプト」を探すのではなく、測定可能な基準で改善していくプロセスです — [Anthropic Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## 基本原則

Microsoft、Google、Anthropicの公式ガイドが共通して強調する原則です。

- **明確で具体的な指示** — 曖昧な要求は曖昧な答えを生みます。
- **文脈の提供** — モデルが知らない背景情報を先に提供します。
- **役割の付与** — 「あなたは法律の専門家です」のようなペルソナ設定。
- **出力形式の明示** — JSON、リスト、段落など望む形式を指定します。
- **例の提示** — 入出力の例を示すと品質が向上します(Few-shot)。
- **反復評価** — 代表的な事例で品質を測定してから改善します。

出典:
- [Microsoft — Prompt engineering techniques](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering)
- [Google Cloud — Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)
- [Anthropic — Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

Microsoftの文書は、これらの技法をgpt-5やo-seriesのようなreasoningモデルには推奨しないと記しています。

## 主要パターン

### Zero-shot

例を示さずにそのまま指示します。

```
以下の文章の感情を分析してください: 「今日の会議は退屈でした。」
```

単純な作業には適していますが、複雑な作業では品質が落ちます。

### Few-shot (One-shot, Multi-shot)

望むパターンを例として先に示す方式です。LLMは例を見て似た形式で答えます。

```
次の文章を肯定/中立/否定に分類してください。

文章: 「サービスが本当に素晴らしかったです。」
答え: 肯定

文章: 「配送は予定どおり届きました。」
答え: 中立

文章: 「商品が破損して届きました。」
答え:
```

**出典:**
- [Google Cloud — Give examples (few-shot prompting)](https://docs.cloud.google.com/gemini/platform/models/prompts/few-shot-examples)
- [Anthropic — Use examples (multishot prompting)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Chain-of-Thought (CoT)

モデルが段階的に推論するように誘導します。Microsoftのガイドは、すぐに答えようとすると推論の誤りが増え得るとし、各段階とその結果を一緒に出すよう案内しています。

```
問題を段階的に解いてください。

問題: 店にリンゴが23個あり、20個売れました。そして新たに6個入荷しました。今何個ありますか?

手順:
1.
```

Claudeはthinkingがオフのとき、chain-of-thoughtプロンプトを使えると案内しています。OpenAIのreasoningガイドは、GPT-5のreasoningモデルについて、明確な目標・強い制約・明示的な出力契約を示し、中間手順をすべて指定しないよう求めています。GoogleはThinkingを使う場合、段階的な推論指示なしで試すよう案内しています。

**出典:**
- [Microsoft — Chain of thought prompting](https://learn.microsoft.com/en-us/dotnet/ai/conceptual/chain-of-thought-prompting)
- [Anthropic — Let Claude think (CoT)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI — Reasoning models](https://developers.openai.com/api/docs/guides/reasoning)
- [Google Cloud — Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)
- 論文: [Wei et al., 2022 — Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)

### 役割の付与 (System Prompt / Persona)

モデルに役割を指定します。モデルのトーン、専門性、応答範囲が変わります。

```
あなたは韓国の法律専門家です。一般の人が理解できるようわかりやすく説明しつつ、
法律用語は正確に使用してください。

質問: 契約書に「甲」と「乙」という表現が出てきますが、どういう意味ですか?
```

Claudeではシステムプロンプトで役割を指定できます([Anthropicガイド](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))。Googleは、多くのモデルAPIでシステム指示を専用パラメーターで指定すると案内しています([Gemini platformのプロンプト戦略](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies))。

### 出力形式の強制

構造化された出力(JSON、XMLなど)を望む場合は形式を明示します。

```
以下のレビューから情報をJSONで抽出してください。

スキーマ:
{
  "product": "商品名",
  "rating": 1-5の整数,
  "sentiment": "肯定" | "中立" | "否定"
}

レビュー: 「このイヤホン本当にいいです!音質が優れていてバッテリーも長持ちします。星5つです。」
```

一部のベンダーは**構造化された出力(Structured Output)** をネイティブでサポートしています。
- [Microsoft Foundry Structured Outputs](https://learn.microsoft.com/azure/foundry/openai/how-to/structured-outputs)
- [Gemini platform Structured output](https://docs.cloud.google.com/gemini/platform/models/capabilities/control-generated-output)

### ReAct (Reasoning + Acting)

LLMが「思考 → 道具呼び出し → 観察 → 次の思考」を繰り返しながらツールを使用するパターンです。エージェント実装の基本パターンとして広く使われています。

```
使用可能なツール:
- search(query): ウェブ検索
- calculate(expression): 計算

質問: 2024年オリンピック開催地とソウルの間の距離は?

Thought: まず2024年オリンピック開催地を調べる必要がある。
Action: search("2024 Olympics host city")
Observation: パリ
Thought: パリとソウルの距離を計算する必要がある。
Action: search("distance Paris Seoul")
Observation: 約8,957 km
Answer: 2024年オリンピック開催地はパリであり、ソウルとの距離は約8,957 kmです。
```

**出典:**
- 論文: [Yao et al., 2022 — ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [AWS — Using Tools (Function Calling) with Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html)
- [Anthropic — Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## 技法の選択基準

パターンを知ることより、**いつどの技法を使うか**を判断することが実務の核心です。状況・モデル特性・コストを合わせて考慮します。

| 状況 | 推奨技法 | 理由 / 注意 |
| --- | --- | --- |
| 単純な分類・抽出・変換 | Zero-shot | 例なしで十分。トークンの無駄を最小化 |
| 出力形式・トーンが難しい | Few-shot | 例で形式を示す。Claudeは例を3–5個含めるよう勧めています |
| 多段階推論・数学・論理 | Chain-of-Thought | ClaudeはthinkingがオフのときCoTを使える。OpenAIのガイドはGPT-5のreasoningモデルに中間手順をすべて指定しないよう求めている |
| 構造化出力(JSONなど)が必須 | 出力形式の強制 + スキーマ | プロンプト指示より**ネイティブの構造化出力/関数呼び出しAPI**(対応時)の方が信頼性が高い |
| 外部ツール・検索と結合 | ReAct / ツール呼び出し | エージェントワークフロー。ループコスト・無限ループ防止策が必要 |
| 一貫した役割・ポリシー適用 | System Prompt / Persona | セッション全体に固定。ユーザー入力で上書きされないように |

**モデルタイプ別の考慮:**

- **Claude**: thinkingがオフのとき、chain-of-thoughtプロンプトを使える。
- **GPT-5のreasoningモデル**: OpenAIのガイドは、明確な目標・強い制約・明示的な出力契約を示し、中間手順をすべて指定しないよう求めている。
- **コスト観点**: Few-shotの例やCoTは入力トークンを増やす。反復呼び出しが多い経路では例数・推論長を最小化するかプロンプトキャッシングを活用する。

:::note
どの技法が実際に優れているかは**評価で確認**する必要があります。代表的な入力セットに対して正答率・形式順守率・トークンコストをA/Bで測定し、下記の[改善の反復ループ](#プロンプト改善の反復ループ)へつなげます。
:::

## ベンダー別推奨実践事項

各ベンダーが自社モデルに対して推奨する実践方法は少しずつ異なります。

| ベンダー | 特徴的な推奨事項 | 参考 |
| --- | --- | --- |
| **AWS Bedrock (Claude)** | XMLタグで構造化(`<context>...</context>`)、明確で直接的な指示 | [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| **Microsoft Foundry(GPTシリーズ)** | システムメッセージに指示、few-shotの例 | [Azureプロンプトエンジニアリングガイド](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering) |
| **Google Cloud Gemini platform (Gemini)** | 明確な指示、制約条件の明示、反復実験 | [Gemini platform Prompt strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies) |
| **OCI Enterprise AI (Cohere)** | systemメッセージで指示、ツール使用時はJSON Schema | [Cohere prompt guide](https://docs.cohere.com/docs/crafting-effective-prompts) · [Cohere tool use](https://docs.cohere.com/docs/tool-use-overview) |

## プロンプト改善の反復ループ

Anthropic公式ガイドが強調するワークフローです。

```mermaid
graph LR
    A[1. 成功基準の定義] --> B[2. 評価セットの構築]
    B --> C[3. プロンプトの初稿]
    C --> D[4. 評価の実行]
    D --> E{基準を満たすか?}
    E -->|いいえ| F[5. プロンプトの改善]
    F --> D
    E -->|はい| G[デプロイ]
```

「良いプロンプト」は一度で完成しません。代表的な質問で**評価セット(eval set)** を作り、プロンプト変更時に評価スコアで比較します。

## よくある間違い

- **多すぎる指示を1つのプロンプトに詰め込む** — 1つのプロンプトに複数の作業を入れると、モデルが見落としやすくなります。
- **例を示さずに複雑な形式を要求する** — Few-shotの例の方がはるかに効果的です。
- **代表的な質問だけをテストする** — エッジケースで品質が崩れることがあります。
- **モデルのアップグレード時にプロンプトの再検討を怠る** — モデルバージョンによって同じプロンプトでも出力が変わることがあります。

## 参考資料

### AWS

- [AWS — Bedrock Prompt Engineering Guidelines](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-engineering-guidelines.html)

### Azure

- [Microsoft Foundry — Prompt engineering techniques](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering)
- [Microsoft — Generative AI for Beginners](https://learn.microsoft.com/shows/generative-ai-for-beginners/)

### Google Cloud

- [Google Cloud Gemini platform — Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)

### 標準とコミュニティ

- [Anthropic Claude — Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
- [Cohere — Crafting effective prompts](https://docs.cohere.com/docs/crafting-effective-prompts)
- [OpenAI — Reasoning models](https://developers.openai.com/api/docs/guides/reasoning)
- [Wei et al., 2022 — Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)
- [Yao et al., 2022 — ReAct](https://arxiv.org/abs/2210.03629)
- [Brown et al., 2020 — GPT-3 (Few-shot learning)](https://arxiv.org/abs/2005.14165)
- [Anthropic — Interactive Prompt Engineering Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)
