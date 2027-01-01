---
title: "AI 플랫폼과 모델 비교"
description: "벤더별 AI 플랫폼, 모델 카탈로그, GPU/AI 칩, Applied AI 서비스를 비교합니다."
---

> 문서 기준: 2026년 12월 | 이 문서는 변동이 빠른 영역으로 분기별 리뷰 대상입니다.

## 개요

:::note
**AI가 처음이라면** [AI 시작하기](../../ai/getting-started/)를 먼저 읽어보시는 것을 권장합니다. 이 문서는 AI 서비스 비교에 초점을 둡니다.
:::

### 전통 ML에서 생성형 AI까지

| 세대 | 핵심 기술 | 특징 | 클라우드 서비스 예시 |
| --- | --- | --- | --- |
| **전통 ML** | 회귀, 분류, 클러스터링 | 정형 데이터 기반, 피처 엔지니어링 필요 | SageMaker, Azure ML, Gemini platform(구 Vertex AI) |
| **딥러닝** | CNN, RNN, Transformer | 비정형 데이터(이미지, 텍스트, 음성) 처리. GPU 필수 | GPU 인스턴스, 관리형 학습 플랫폼 |
| **생성형 AI** | 파운데이션 모델 (LLM, 멀티모달) | 텍스트/이미지/코드 생성. API 호출로 사용 | Bedrock, Microsoft Foundry, Gemini |
| **에이전틱 AI** | LLM + 도구 호출 + 자율 실행 | 목표 부여 시 스스로 계획·실행·검증 | AgentCore, Foundry Agents, [상세→](../../ai/agents/) |

**패러다임 전환:** 전통 ML은 "데이터를 모아 모델을 직접 학습"하는 방식이었습니다. 2017년 Google이 발표한 **Transformer 아키텍처** ("Attention Is All You Need")가 전환점이 되었습니다. 대규모 텍스트를 병렬로 학습할 수 있게 되면서 GPT, BERT 등 파운데이션 모델이 탄생했고, 이후 "이미 학습된 모델을 API로 호출"하는 생성형 AI 시대가 열렸습니다. 에이전틱 AI에서는 이 모델이 도구를 사용해 "스스로 작업을 완수"하는 단계로 진화하고 있습니다.

:::note
위 표는 모델 선택·기술 특징 관점의 심화 설명입니다. 각 세대가 무엇이고 어떤 사용 방법으로 이어지는지에 대한 입문 개요는 [AI 시작하기 — 배경: AI 기술 계보](../../ai/getting-started/#배경-ai-기술-계보)를 참고하세요.
:::

### 이런 상황에서 유용합니다

- **챗봇/상담 자동화** — 고객 문의에 24시간 응답하고 싶을 때
- **문서 요약/분류** — 대량의 보고서, 이메일, 계약서를 빠르게 분석할 때
- **번역/콘텐츠 생성** — 다국어 지원, 마케팅 카피 생성, 제품 설명 자동화
- **코드 작성/리뷰** — 개발 생산성 향상, 보안 취약점 탐지
- **데이터 분석** — 자연어 질문으로 데이터 인사이트 얻기

온프레미스에서 AI/ML을 하려면 GPU 서버 구매, 프레임워크 설치, 학습 인프라 구성을 직접 해야 합니다. 클라우드에서는 GPU를 시간 단위로 빌리고, 관리형 플랫폼에서 모델을 학습·배포할 수 있습니다.

## 생성형 AI 모델 유형

| 유형 | 입력 → 출력 | 대표 서비스 | 사용 사례 |
| --- | --- | --- | --- |
| **텍스트 (LLM)** | 텍스트 → 텍스트 | GPT-6 계열, Claude Opus 5.6, Gemini 4 계열 | 챗봇, 요약, 코드 생성 |
| **이미지 생성** | 텍스트 → 이미지 | GPT Image 계열, MAI-Image, Gemini 이미지 모델(Nano Banana 3 GA 등) | 마케팅, 디자인 |
| **음성 (TTS/STT)** | 텍스트 ↔ 음성 | Polly, Nova Sonic, MAI-Voice, Azure Speech, Cloud TTS | 회의록, ARS, 접근성, 음성 에이전트 |
| **비디오 생성** | 텍스트 → 비디오 | Nova Reel(2026-09-30 EOL), Veo 3.1, Gemini Omni 1.2 Flash | 광고, 숏폼 |
| **비디오 이해** | 비디오 → 텍스트 | Bedrock(TwelveLabs Pegasus), Gemini platform(Gemini), Azure Content Understanding, OCI Generative AI(Video Understanding) | 영상 검색, 장면 분석, 자막·요약 |
| **멀티모달** | 텍스트+이미지(+음성 등은 모델별) → 텍스트 | GPT-6 계열, Gemini 4 계열, Claude Opus 5.6 | 문서 이해, 이미지 분석 |
| **임베딩** | 텍스트/이미지 → 벡터 | Titan Embeddings, Gemini Embedding, Cohere Embed | RAG, 유사도 검색 |

:::note
**비디오 이해**는 영상을 입력받아 텍스트로 설명·검색·요약하는 범주로, 영상을 벡터로 변환하는 임베딩(예: TwelveLabs Marengo)과는 역할이 다릅니다. 각 서비스의 가용성과 상태는 클라우드별로 다릅니다 — 리전·대상 고객이 제한되거나(예: Bedrock의 교차 리전 추론 전용 제공), Preview/GA 단계가 갈릴 수 있으므로 도입 전 각 벤더 공식 문서에서 현재 상태를 확인하세요.
:::

### 의사결정 모델 (System One·비생성형)

위 유형은 대부분 콘텐츠를 **생성**하지만, 텍스트를 생성하지 않고 **정해진 질문에 구조화된 판정을 반환**하는 모델 부류가 2026년 9월을 기점으로 빠르게 형성되고 있습니다. 벤더들은 이를 "의사결정 모델(decision model)" 또는 "System One 모델"로 부릅니다. 상태(state)와 타입이 정해진 질문을 받아 **선택지·점수·확률에 보정된 신뢰도(calibration)를 붙여** 반환하므로, 소프트웨어가 자유 텍스트를 파싱할 필요 없이 결과를 그대로 분기 조건으로 쓸 수 있습니다. 유연성을 포기하는 대신 **낮은 지연·높은 효율·항상 열거된 선택지 내 응답**을 얻으며, 복잡한 추론·생성(코딩·요약·챗봇)에는 부적합합니다.

| 모델 | 제공사 | 형태 | 특징 |
| --- | --- | --- | --- |
| **Jev** | TypeSafe AI | 호스티드 | TypeSafe가 "System One"으로 이름 붙여 2026년 9월 중순 공개한 모델. 타입 질문(Noul·Choice·Score)에 확률·신뢰도 판정. 컨텍스트 32,000토큰, 입력 100만 토큰당 $0.042·출력 과금 없음, zero data retention. [Cloudflare Workers AI](https://developers.cloudflare.com/ai/models/typesafe/jev/) 경유 제공 |
| **GLiNER2.5-Decide** | Fastino Labs | 오픈웨이트(Apache 2.0) | 2026년 9월 말 공개. 모델 카드 기준 340M 파라미터로 **GPU 없이 CPU에서도 실행**. DeBERTa-v3 인코더 기반, 라우팅·감성·yes/no 게이트·순위 점수 등 운영 판정에 특화. 확률 분포·신뢰도·제약 충족 메타데이터 반환. 오픈소스 [GLiNER2](https://github.com/fastino-ai/GLiNER2) 계열의 의사결정 파생 |
| **Strands Decider 2B** | Strands Labs | 오픈웨이트(Apache 2.0) | 2026년 10월 초 공개. 로컬(CPU·CUDA·MPS·MLX) 실행, 선택지 분포 기반 신뢰도 제공. 배포물은 어댑터·헤드이며 Qwen 베이스 가중치는 별도 다운로드 필요. [블로그](https://strandsagents.com/blog/introducing-strands-decider/) · [GitHub](https://github.com/strands-labs/strands-decider) |

Strands Decider 2B는 Qwen3.5-2B 디코더에서 생성 헤드를 제거하고 포인터 헤드(약 100만 파라미터)를 얹어 열거된 선택지 중 하나를 가리키는 방식이며, 지연은 자체 측정 기준으로 과제·하드웨어에 따라 편차가 큽니다(예: RTX 3090 전체 중앙값 약 115ms).

위 모델들은 비슷한 입출력 규약을 공유하면서도 **배포 형태**(호스티드 ↔ 오픈웨이트)와 **실행 환경**(관리형 API ↔ 로컬 CPU/GPU)이 갈립니다. 선택 축은 "어디서 돌릴 것인가(데이터 반출 제약·엣지 여부)"와 "요구 정확도·지연"입니다. 주요 클라우드 벤더도 이 영역에 진입하고 있으며, Google Cloud Gemini platform은 멀티모달 공유 입력에 출력 토큰 0으로 보정된 확률 판정을 반환하는 Decisions API와 Gemini Decision 2를 제공합니다(Preview, 2026.12; global·us·eu 엔드포인트 한정).

:::note
의사결정 모델은 분류·라우팅·정책 판정 등 **결정이 명확히 열거되는 태스크**에 적합합니다. 자유 서술·요약·생성이 필요하면 여전히 생성형 LLM이 적합하며, 둘은 대체재가 아니라 용도가 다릅니다. 이 범주는 2026년 9월 Jev 공개 직후 오픈소스 재구현을 포함해 벤더·커뮤니티 모델이 빠르게 늘고 있으므로, 도입 전 지원 질문 유형·평가 정확도·보정 품질을 자사 데이터로 검증하세요. 공개된 벤치마크 수치는 상당수가 벤더 자체 측정이므로 독립 검증 없이는 순위·우위 주장을 그대로 받아들이지 마세요.
:::

## 생성형 AI 서비스

### 파운데이션 모델 API

직접 모델을 학습하지 않고, 벤더가 호스팅하는 대규모 언어 모델(LLM)을 API로 호출합니다. 각 벤더는 자체 개발 모델과 파트너 모델을 함께 제공하며, 생태계가 빠르게 확장되고 있습니다.

| 모델 제공사 | 주요 모델 | 1P (직접) | 3P (클라우드 제공) |
| --- | --- | --- | --- |
| **OpenAI** | GPT-6 계열(GPT-6.3 Astra 플래그십 / GPT-6.2 Sol 범용 / GPT-6.1 Terra 시각·컴퓨터 사용 / GPT-6 Luna 저비용), GPT-5.6 | [api.openai.com](https://platform.openai.com/) | Azure Foundry, Bedrock |
| **Anthropic** | Claude Fable 5.2, Opus 5.6, Sonnet 5.6, Haiku 5.5 | [api.anthropic.com](https://platform.claude.com/) | Bedrock, Vertex AI, Foundry |
| **Google** | Gemini 4 계열(Carbon/Neon/Hydrogen/Argon)·Gemini Helium과 Gemini 3.x Flash 계열 (세대·변형·Preview/GA는 [공식 문서](https://ai.google.dev/) 확인), Gemini Omni | [Gemini API](https://ai.google.dev/) | Vertex AI (네이티브) |
| **SpaceXAI (구 xAI)** | Grok 4.7, Grok Imagine | [docs.grok.com](https://docs.grok.com/developers/models) | OCI, Vertex AI, Bedrock, Azure |
| **Moonshot AI** | Kimi K3.1 Pro, [Kimi K3.2 Flash](https://aws.amazon.com/about-aws/whats-new/2026/12/kimi-k3-2-flash-available-amazon-bedrock/)(오픈웨이트·네이티브 멀티모달, 1M 컨텍스트·명시적 프롬프트 캐싱, Bedrock 상용 리전 교차 리전 추론 제공, 2026.12), Kimi K3(오픈웨이트) | [platform.kimi.ai](https://platform.kimi.ai/) | Bedrock, Azure Foundry, OCI(임포트), 셀프호스팅 |
| **Meta** | Llama 4 (오픈웨이트), Muse 계열 | [dev.meta.ai](https://dev.meta.ai/) | Bedrock, Vertex, Azure, OCI (호스팅) |
| **Amazon** | Nova 1(Premier/Pro/Lite/Micro/Sonic 등) + **Nova 2**(Lite·2 Sonic·2.5 Sonic 음성 등, Bedrock Active), **Amazon Ergo-1.0**(오픈웨이트 MoE, 2026년 12월 GA) | — (Bedrock 전용) | Bedrock |
| **Microsoft** | MAI (Image/Voice/Transcribe) | — (Foundry 전용) | Azure Foundry |
| **Mistral** | Mistral 5 Flash, Mistral 5 Nano(오픈웨이트 MoE), Large 4, Small 4 (Codestral 25.08은 2026-12-31 종료) | [api.mistral.ai](https://docs.mistral.ai/) | Bedrock, Azure, Vertex |
| **Upstage** | Solar Pro 4, Solar Mini 4.5, Solar Open 2(오픈웨이트, API 서빙 2026-08-12 종료. Solar Pro 3 버전은 2026-10-30 폐기) | [console.upstage.ai](https://console.upstage.ai/) | AWS/Azure Marketplace |
| **LG AI Research** | EXAONE 4.x | 직접 계약 | 셀프호스팅(Hugging Face) |

:::note
**1P(직접)와 3P(클라우드 제공)의 차이** — 같은 모델이라도 채널에 따라 기능 범위, 쿼터, 빌링이 다릅니다. 채널 선택 기준은 [LLM 채널 선택 가이드](../../ai/1p-vs-3p/)를 참고하세요.
:::

:::note
**Anthropic 티어와 버전 번호** — Claude Fable 5.2는 Opus 5.6보다 상위(고난도) 티어입니다. 티어마다 개정 주기가 달라 하위 티어의 버전 번호가 상위 티어보다 클 수 있으므로(예: Opus 5.6과 Fable 5.2), 숫자만으로 티어나 세대 신구를 판단하지 마세요. Opus 5.6과 Sonnet 5.6은 2026년 12월 21일 출시되었습니다. Opus 5.6은 ZDR(zero data retention) 이용 자격이 없는 조직에 30일 데이터 보존을 요구하므로, 전환 전에 [데이터 보존 요건](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)을 확인하세요. Claude Mythos 5.2는 검증 프로그램에 참여한 조직에만 제공되므로 이 표에서 제외했습니다.
:::

### 클라우드 플랫폼별 특징

위 모델들을 호스팅하는 클라우드 플랫폼은 각각 고유한 부가 가치를 제공합니다:

| 플랫폼 | 강점 |
| --- | --- |
| [Amazon Bedrock](https://aws.amazon.com/bedrock/) | 멀티모델 단일 API, AgentCore, AWS IAM/VPC 통합 |
| [Microsoft Foundry](https://azure.microsoft.com/products/ai-foundry) | OpenAI 주력 채널, M365/GitHub 통합, Foundry Local(단절망), PTU |
| [Gemini platform (구 Vertex AI)](https://cloud.google.com/gemini/platform) | Gemini 네이티브, 1M 토큰 컨텍스트(Gemini 4), Model Garden 200+ 모델, ADK |
| [OCI Enterprise AI](https://docs.oracle.com/iaas/Content/generative-ai/home.htm) | Oracle DB 통합, 전용 GPU 클러스터(RDMA), 이그레스 10TB 무료 |

### AI 에이전트 / RAG

| 벤더 | 에이전트 플랫폼 | RAG |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | [Bedrock Knowledge Bases](https://aws.amazon.com/bedrock/knowledge-bases/) — Managed KB(Smart Parsing, Agentic Retriever), [Bedrock Web Search](https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html) |
| Azure | [Microsoft Foundry Agents](https://learn.microsoft.com/azure/foundry/agents/overview) | Azure AI Search |
| Google Cloud | [Gemini Enterprise Agent Platform](https://cloud.google.com/products/agent-builder) | RAG Engine |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/iaas/Content/generative-ai/agents.htm) | OCI Search 연동 |

### 코드 어시스턴트 / AI 에이전트

코딩 에이전트(Kiro, Claude Code, Codex, Copilot 등)와 에이전트 플랫폼(AgentCore, Foundry Agents 등)은 [AI 에이전트](../../ai/agents/)에서 다룹니다.

## ML 플랫폼

직접 모델을 학습하고 배포해야 하는 경우 사용합니다.

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | SageMaker AI | 학습, 튜닝, 배포, MLOps 통합 플랫폼 |
| Azure | Azure Machine Learning | 노트북, AutoML, 파이프라인, 모델 레지스트리 |
| Google Cloud | Gemini platform(구 Vertex AI) | 학습, 배포, 파이프라인, Feature store 통합 |
| OCI | OCI Data Science | 노트북, 모델 학습/배포, 파이프라인 |

### GPU / AI 가속기

모델 학습·추론에 쓰는 벤더별 GPU 인스턴스(Blackwell B200/GB200, Hopper H100/H200, A100)와 자체 AI 칩(AWS Trainium/Inferentia, Azure Maia, Google TPU), 예약·스팟 옵션은 [멀티클라우드 AI — GPU 가용성](../../ai/multicloud-ai/#gpu-가용성)에서 세대별 스펙·성능·리전 가용성과 함께 한곳에 정리했습니다.

GPU 인스턴스를 골랐다면, 이를 어떻게 클러스터로 묶어 학습·추론하는지(통신망·배치·분산 학습·쿠버네티스·용량·비용)는 [GPU 인프라](../../ai/gpu-infra/workload-and-architecture/) 문서군에서 다룹니다.

## 핵심 차이점

**Amazon Bedrock** — Amazon Nova(예: Nova 2 Lite, Nova 2.5 Sonic), 오픈웨이트 모델 Amazon Ergo-1.0(2026년 12월 GA), Anthropic Claude, OpenAI GPT 시리즈(플래그십 GPT-6.3 Astra 2026년 12월 GA 포함) 등을 Bedrock API로 이용할 수 있습니다. Nova의 세대와 제공 상태는 [공식 모델 목록](https://aws.amazon.com/nova/models/)에서 확인하세요. AI 에이전트 운영에는 AgentCore를 사용할 수 있습니다.

**Microsoft Foundry** — 구 Azure AI Foundry가 브랜드를 통합한 상위 플랫폼입니다. OpenAI 모델(GPT-6 계열 — GPT-6.3 Astra·GPT-6.2 Sol·GPT-6.1 Terra·GPT-6 Luna 등, GPT-5.6 계열)을 엔터프라이즈 환경에서 쓸 수 있는 주요 경로이며, Anthropic, Meta 등 타사 모델도 폭넓게 제공합니다. 자체 **MAI 모델군**(MAI-Image-2.6 GA·2.7 Preview, Voice, Transcribe — 상태는 [Foundry 모델 문서](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image) 확인)과 **Foundry Local**(로컬/단절망 실행)이 추가되었습니다. Microsoft 365, GitHub, Power Platform 등 기존 Microsoft 생태계와의 깊은 통합이 최대 강점입니다.

**Gemini Enterprise Agent Platform** — 구 Vertex AI가 에이전트 중심으로 전면 개편된 플랫폼입니다. Google 자체 **Gemini 4 계열**(Carbon/Neon/Hydrogen/Argon)과 **Gemini Helium**, Gemini 3.x Flash 계열(각 변형의 세대·Preview/GA·한도는 [공식 문서](https://cloud.google.com/vertex-ai/generative-ai/docs) 확인)의 네이티브 멀티모달 능력과 TPU 인프라가 강점입니다. 장문 컨텍스트·추론 모드·**Gemini Omni**(멀티모달)와 Agent Studio를 통한 로우코드 에이전트 개발, Google Search/BigQuery와의 결합이 차별점입니다. Gemini Helium(2026-12-18 GA)·Neon·Carbon은 검증된 엔터프라이즈 고객과 일부 리전에 한정해 제공되며, Gemini 4 Argon은 Gemini API(1P)에서는 2026-12-15 폐기되어 기존 프로젝트 요청이 Carbon으로 자동 라우팅되지만 Agent Platform에서는 GA로 제공됩니다. 이미지 생성·편집 모델인 Gemini Nano Banana 3는 정식 출시되었으나(GA, 2026.12), 글로벌 엔드포인트(`locations/global`) 전용이며 출시 시점 기준 데이터 레지던시와 CMEK는 미지원입니다.

**OCI Enterprise AI** — Cohere, Meta Llama, Grok 등의 모델과 전용 AI 클러스터(Dedicated AI Cluster)를 제공합니다. OCI는 RDMA 네트워킹을 지원하는 베어 메탈 GPU 인스턴스도 제공합니다. AI Guardrails는 콘텐츠 모더레이션, PII 탐지, 프롬프트 인젝션 탐지를 지원합니다. Enterprise AI Agents에서는 OCI Responses API 또는 관리형 호스팅으로 에이전트를 실행할 수 있으며, OCI Responses API는 전용 AI 클러스터에 호스팅한 임포트 모델(imported models) 호출도 지원합니다(2026년 12월 지원 모델 4종 추가). 미국 고객은 OCI Marketplace에서 OpenAI API와 Codex 이용권을 구매할 때 자격을 충족하는 Oracle Universal Credits를 적용할 수 있습니다. 2026년 12월에는 임포트 가능한 모델에 [Qwen3-Reranker-8B](https://docs.oracle.com/iaas/releasenotes/generative-ai/qwen3-reranker-8b.htm)와 [MiniMax-M3.1-Flash](https://docs.oracle.com/iaas/releasenotes/generative-ai/minimax-m3-1-flash.htm)가 추가되었고, FP8 양자화 GLM-5.3은 [H200_X8](https://docs.oracle.com/iaas/releasenotes/generative-ai/glm-5-3-fp8-h200.htm) 단위 셰이프도 지원합니다. [Smart model router](https://docs.oracle.com/iaas/Content/generative-ai/model-region-routing.htm)는 온디맨드 모델 호출을 허용된 OCI 리전 중 한 곳으로 보내며, 상용 리전(OC1)에서는 선호 리전을 프로필이나 요청 헤더로 지정할 수 있습니다(2026-12-18). 외부 호스팅 모델은 OCI 리전을 선택해도 모델 제공사의 처리 위치가 정해지지 않으므로 데이터 위치 요건을 따로 확인해야 합니다.

:::tip[AI 시스템 수명주기와 엔터프라이즈 도입 전략]
AI 시스템의 7단계 전 수명주기(AI System Life Cycle), 대상 페르소나 및 책임 경계별 4-Tier 도입 매트릭스, 기술 태스크별 선택 가이드, 그리고 MLOps vs LLMOps 운영 체계 위계는 **[AI 시스템 수명주기와 엔지니어링](../../ai/lifecycle/)** 문서에서 독립적으로 상세히 다룹니다.
:::

## AI 활용의 확장 방향

### Applied AI (산업별 완성형 서비스)

| 영역 | 벤더 서비스 | 트렌드 (2025-2026) |
| --- | --- | --- |
| 컨택센터 | Amazon Connect Customer, Dynamics 365 Contact Center, Google Cloud CCAI Platform | 상담원 지원 및 고객 응대 자동화 |
| 문서 처리 | Amazon Textract, Azure Document Intelligence, Google Cloud Document AI | OCR 및 구조화된 데이터 추출 |
| BI | AWS Quick, Copilot in Power BI, Gemini in Looker | 자연어 질의 및 데이터 분석 |
| 헬스케어 | Amazon Connect Health, Microsoft Healthcare agent service | 환자 응대와 의료진 업무 지원 |

### Physical AI (물리 세계 연결)

센서·로봇·설비 등 물리 세계와 AI를 연결하는 Physical AI(엣지 추론, 디지털 트윈·시뮬레이션, 로보틱스 파운데이션 모델)는 별도 문서 [Physical AI](../../ai/physical-ai/overview/)에서 벤더 중립 관점으로 자세히 다룹니다.

## 멀티클라우드 모델 접근의 변화 (2025-2026)

2025–2026년에는 모델 제공사가 클라우드 배포 채널을 확대했습니다. OpenAI와 Microsoft도 계약을 개정해 OpenAI가 여러 클라우드를 통해 제품을 제공할 수 있게 했습니다.

| 시기 | 이벤트 | 영향 |
| --- | --- | --- |
| 2026.04 | **OpenAI–Microsoft 계약 개정** | Microsoft의 라이선스가 비독점으로 전환됐으며, Azure 우선 출시 원칙은 유지 |
| 2026.04–06 | **OpenAI 모델의 Bedrock 제공** | 4월 제한 프리뷰를 시작했으며, 6월 GPT-5.5와 GPT-5.4를 정식 제공 |
| 2025–2026 | **Grok 멀티클라우드 제공** | Azure AI Foundry에서 Grok 4(2025.09), Google Cloud·OCI·Bedrock에서 Grok 4.7 제공(Bedrock의 AWS GovCloud(US)는 2026.10 추가) |
| 2025-2026 | **Anthropic Claude 채널 강화** | Bedrock/Vertex에 더해 Microsoft Foundry에서도 제공 |
| 2026.09 | **GPT-6 계열과 Claude Opus 5.5 출시** | GPT-6 Astra·Sol·Luna는 OpenAI API, Claude Opus 5.5는 Claude API·Bedrock·Google Cloud·Foundry에서 제공 |
| 2026.11 | **Gemini 4·Claude Fable 5.2 출시** | Gemini 4(Hydrogen·Carbon·Neon)가 Gemini Enterprise Agent Platform에서 GA, Fable 5.2가 API·Bedrock·Vertex·Foundry에서 제공 |
| 2026.12 | **Amazon Ergo-1.0 Bedrock GA** | AWS 자체 오픈웨이트 모델을 Bedrock에서 제공하며 가중치는 Hugging Face에서도 받을 수 있음 |

**운영 시사점:**

- 하나의 클라우드 벤더에 종속되지 않고 여러 경로로 동일 모델에 접근할 수 있게 되었습니다
- 모델 선택 시 "어떤 모델"뿐 아니라 "어떤 플랫폼에서 접근할 때 비용/SLA/리전이 유리한가"가 의사결정 기준이 됩니다
- [멀티클라우드 AI](../../ai/multicloud-ai/)에서 벤더 조합 전략을 상세히 다룹니다

## 추론 비용 최적화

생성형 AI의 주요 비용은 **추론(inference)** 에서 발생합니다. 2025-2026년 벤더들이 도입한 비용 절감 옵션입니다.

| 전략 | 설명 | 벤더 지원 |
| --- | --- | --- |
| **Flex/배치 추론** | 응답 지연을 허용하는 작업에 Flex 요금 계층 또는 비동기 배치로 비용 절감 | Amazon Bedrock Flex, Azure OpenAI Batch API, Gemini 배치 추론 |
| **모델 라우팅** | 요청의 복잡도에 따라 경량 모델과 고성능 모델로 분기 | Bedrock intelligent prompt routing, Bedrock smart routing(선정 고객 대상 프리뷰), 자체 구축 |
| **프롬프트 캐싱** | 반복되는 프롬프트 접두부나 컨텍스트를 재사용해 캐시 적중 시 입력 비용 절감 | Anthropic Prompt Caching, OpenAI Prompt Caching, Gemini Context Caching |
| **장기 컨텍스트 vs RAG** | 모델 컨텍스트 윈도우 확장(1M+ 토큰)으로 RAG 없이도 충분한 경우 발생 | Gemini 4 계열, Claude Opus 계열 |
| **GPU 인스턴스 비용 비교** | 필요한 GPU와 처리량을 기준으로 인스턴스 비용 비교 | 각 벤더의 공식 가격 페이지 확인 |

:::note
추론 비용은 모델별, 벤더별로 수시로 변경됩니다. 정확한 현재 가격은 각 벤더의 공식 가격 페이지를 확인하세요. 비용 추적과 예산 관리는 [LLMOps](../../ai/llmops/)에서 상세히 다룹니다.
:::

## 자주 하는 실수

- **Fine-tuning부터 시작** — RAG로 충분한 문제를 Fine-tuning으로 해결하려 하여 비용과 시간을 낭비. RAG를 먼저 시도해야 함
- **모델 버전을 고정하지 않음** — 벤더가 모델을 업데이트하면 기존 프롬프트의 동작이 달라져 프로덕션 품질이 갑자기 저하됨
- **단일 모델에 모든 워크로드를 처리** — 간단한 분류 작업에도 최대 모델을 사용하여 비용이 불필요하게 증가. 태스크별 모델 분리 필요

## 체크리스트

- [ ] 워크로드 특성(대화, 요약, 코드 생성 등)에 맞는 모델을 선택하고 비용/품질을 비교했는가
- [ ] 모델 ID/버전을 코드에 고정하고, 업그레이드 시 평가를 거쳐 전환하는가
- [ ] RAG → Fine-tuning → 직접 학습 순서로 단계적으로 접근하고 있는가

## 참고하기

### AWS

- [Amazon Bedrock 문서](https://docs.aws.amazon.com/ko_kr/bedrock/)
- [Amazon SageMaker AI 문서](https://docs.aws.amazon.com/ko_kr/sagemaker/)
- [Kiro](https://kiro.dev/)

### Azure

- [Microsoft Foundry 문서](https://learn.microsoft.com/ko-kr/azure/foundry/)
- [Azure Machine Learning 문서](https://learn.microsoft.com/ko-kr/azure/machine-learning/)

### Google Cloud

- [Google Cloud Gemini 플랫폼 문서](https://docs.cloud.google.com/gemini/platform)
- [Gemini API 문서](https://aistudio.google.com/docs)

### OCI

- [OCI AI Services 문서](https://www.oracle.com/artificial-intelligence/ai-services/)
- [OCI Data Science 문서](https://docs.oracle.com/en-us/iaas/Content/data-science/using/home.htm)
- [OCI Enterprise AI(구 OCI Generative AI) 문서](https://docs.oracle.com/en-us/iaas/Content/generative-ai/home.htm)
