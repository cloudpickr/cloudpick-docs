---
title: Prompt Engineering
description: Core prompt engineering patterns (Few-shot, Chain-of-Thought, ReAct) with links to vendor official guides.
---

> Last reviewed: September 2026

:::note
New to LLMs/prompts? Read [Getting Started with AI](../../ai/getting-started/) first.
:::

## What Is Prompt Engineering

Prompt engineering addresses **"how to question/instruct a model to get the desired output."** The same model produces vastly different quality depending on the prompt.

Anthropic's official guide says to have a **clear definition of success criteria, ways to empirically test against those criteria, and a first draft prompt** before improving a prompt. It's not about finding a "good prompt" but improving against measurable criteria — [Anthropic Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

## Core Principles

Common principles emphasized by Microsoft, Google, and Anthropic guides:

- **Clear, specific instructions** — Vague requests produce vague answers.
- **Provide context** — Give background information the model doesn't have.
- **Assign a role** — Persona setting like "You are a legal expert."
- **Specify output format** — JSON, list, paragraph, etc.
- **Provide examples** — Input/output examples improve quality (Few-shot).
- **Iterate with evaluation** — Measure quality on representative cases, then refine.

Sources:
- [Microsoft — Prompt engineering techniques](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering)
- [Google Cloud — Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)
- [Anthropic — Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)

Microsoft's page says these techniques are not recommended for reasoning models such as gpt-5 and o-series models.

## Key Patterns

### Zero-shot

Direct instruction without examples. Suitable for simple tasks but quality drops on complex ones.

```
Analyze the sentiment of the following sentence: "Today's meeting was boring."
```

### Few-shot (One-shot, Multi-shot)

Show desired patterns via examples first. The LLM mimics the format.

```
Classify each sentence as positive/neutral/negative.

Sentence: "The service was excellent."
Answer: Positive

Sentence: "Delivery arrived on schedule."
Answer: Neutral

Sentence: "The product arrived damaged."
Answer:
```

Sources:
- [Google Cloud — Give examples (few-shot prompting)](https://docs.cloud.google.com/gemini/platform/models/prompts/few-shot-examples)
- [Anthropic — Use examples (multishot prompting)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Chain-of-Thought (CoT)

Guide the model to reason step by step. Microsoft's guide says models make more reasoning errors when they try to answer right away, and recommends asking the model to include the steps and the result of each step.

```
Solve this step by step.

Problem: A store has 23 apples. 20 were sold. Then 6 new ones arrived. How many are there now?

Steps:
1.
```

Claude says that when thinking is off, you can fall back on chain-of-thought prompting. OpenAI's reasoning guide says reasoning-capable GPT-5 models usually work best with a clear goal, strong constraints, and an explicit output contract, without prescribing every intermediate step. Google says that if you use Thinking, try prompting without step-by-step reasoning instructions.

Sources:
- [Microsoft — Chain of thought prompting](https://learn.microsoft.com/en-us/dotnet/ai/conceptual/chain-of-thought-prompting)
- [Anthropic — Let Claude think (CoT)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI — Reasoning models](https://developers.openai.com/api/docs/guides/reasoning)
- [Google Cloud — Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)
- [Wei et al., 2022 — Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)

### Role Assignment (System Prompt / Persona)

Assign a role to shape tone, expertise, and response scope. Claude can take a role in the system prompt. Google says that for many model APIs, system instructions are specified in a dedicated parameter.

```
You are a Korean legal expert. Explain in terms a layperson can understand,
while using legal terminology accurately.

Question: What do the contract terms '갑' (gap, "Party A") and '을' (eul, "Party B") mean?
```

See the [Anthropic guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) and [Gemini platform prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies) for system instructions.

### Structured Output

Specify desired format (JSON, XML) explicitly.

```
Extract information from the review below as JSON.

Schema:
{
  "product": "product name",
  "rating": "integer 1-5",
  "sentiment": "positive" | "neutral" | "negative"
}

Review: "These earbuds are amazing! Great sound quality and long battery life. Five stars."
```

Some vendors natively support **Structured Outputs**:
- [Microsoft Foundry Structured Outputs](https://learn.microsoft.com/azure/foundry/openai/how-to/structured-outputs)
- [Gemini platform Structured output](https://docs.cloud.google.com/gemini/platform/models/capabilities/control-generated-output)

### ReAct (Reasoning + Acting)

The LLM alternates "think → tool call → observe → next thought" in a loop. Foundational pattern for agent implementations.

```
Available tools:
- search(query): web search
- calculate(expression): calculation

Question: What is the distance between the 2024 Olympics host city and Seoul?

Thought: First, I need to find the 2024 Olympics host city.
Action: search("2024 Olympics host city")
Observation: Paris
Thought: I need to calculate the distance between Paris and Seoul.
Action: search("distance Paris Seoul")
Observation: approximately 8,957 km
Answer: The 2024 Olympics host city is Paris, approximately 8,957 km from Seoul.
```

Sources:
- [Yao et al., 2022 — ReAct](https://arxiv.org/abs/2210.03629)
- [AWS — Tool Use with Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html)
- [Anthropic — Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

## Choosing the Right Technique

Knowing the patterns matters less than judging **which technique to use when**. Consider the situation, model characteristics, and cost together.

| Situation | Recommended technique | Why / caution |
| --- | --- | --- |
| Simple classification/extraction/transformation | Zero-shot | Sufficient without examples; minimizes token waste |
| Tricky output format or tone | Few-shot | Show the format with examples. Claude recommends 3–5 examples |
| Multi-step reasoning, math, logic | Chain-of-Thought | Claude can use CoT when thinking is off. OpenAI's guide says not to prescribe every intermediate step for GPT-5 reasoning models |
| Structured output (JSON, etc.) required | Output-format enforcement + schema | **Native structured-output / function-calling APIs** (where supported) are more reliable than prompt instructions |
| Combined with external tools/search | ReAct / tool calling | Agentic workflow; needs loop-cost and infinite-loop safeguards |
| Consistent role/policy | System Prompt / Persona | Fixed across the session; must not be overridden by user input |

**By model type:**

- **Claude**: When thinking is off, you can fall back on chain-of-thought prompting.
- **GPT-5 reasoning models**: OpenAI's guide says to give a clear goal, strong constraints, and an explicit output contract without prescribing every intermediate step.
- **Cost angle**: Few-shot examples and CoT increase input tokens. On high-frequency paths, minimize example count / reasoning length or use prompt caching.

:::note
Which technique is actually better must be **confirmed by evaluation**. A/B-measure accuracy, format-adherence, and token cost on a representative input set, then continue with the [improvement loop](#prompt-improvement-loop) below.
:::

## Vendor-Specific Best Practices

| Vendor | Key Recommendation | Reference |
| --- | --- | --- |
| **AWS Bedrock (Claude)** | Structure with XML tags (`<context>...</context>`), clear and direct instructions | [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| **Microsoft Foundry (GPT)** | Put instructions in the system message; use few-shot examples | [Azure prompt engineering guide](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering) |
| **Google Cloud Gemini platform (Gemini)** | Clear instructions, explicit constraints, iterative experimentation | [Gemini platform Prompt strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies) |
| **OCI Enterprise AI (Cohere)** | Instructions in a system message; JSON Schema for tool use | [Cohere prompt guide](https://docs.cohere.com/docs/crafting-effective-prompts) · [Cohere tool use](https://docs.cohere.com/docs/tool-use-overview) |

## Prompt Improvement Loop

Anthropic's official guide emphasizes this workflow:

```mermaid
graph LR
    A[1. Define Success Criteria] --> B[2. Build Eval Set]
    B --> C[3. Draft Prompt]
    C --> D[4. Run Evaluation]
    D --> E{Meets Criteria?}
    E -->|No| F[5. Refine Prompt]
    F --> D
    E -->|Yes| G[Deploy]
```

A "good prompt" is never completed in one shot. Build an **eval set** of representative questions and compare evaluation scores on each prompt change.

## Common Mistakes

- **Too many instructions in one prompt** — Putting several tasks in one prompt makes them easy to miss.
- **Demanding complex formats without examples** — Few-shot examples are far more effective.
- **Testing only representative questions** — Quality can collapse on edge cases.
- **Not re-evaluating prompts on model upgrades** — Same prompt may produce different output across model versions.

## References

### AWS
- [Bedrock Prompt Engineering Guidelines](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-engineering-guidelines.html)

### Azure
- [Microsoft Foundry — Prompt engineering techniques](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering)
- [Microsoft — Generative AI for Beginners](https://learn.microsoft.com/shows/generative-ai-for-beginners/)

### Google Cloud
- [Google Cloud Gemini platform — Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)

### Standards & Community
- [Anthropic — Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
- [Cohere — Crafting effective prompts](https://docs.cohere.com/docs/crafting-effective-prompts)
- [OpenAI — Reasoning models](https://developers.openai.com/api/docs/guides/reasoning)
- [Wei et al., 2022 — Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)
- [Yao et al., 2022 — ReAct](https://arxiv.org/abs/2210.03629)
- [Brown et al., 2020 — GPT-3 (Few-shot learning)](https://arxiv.org/abs/2005.14165)
- [Anthropic — Interactive Prompt Engineering Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)
