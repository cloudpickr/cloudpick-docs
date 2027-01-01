---
title: "AI 에이전트"
description: "AI 에이전트의 개념, 아키텍처, 프로토콜, 벤더 플랫폼, 코딩/Desktop/자율 운영 에이전트를 비교합니다."
---

> 문서 기준: 2026년 10월

## 프롬프팅에서 에이전트로

:::note[선행 지식 및 연결 문서]
AI가 처음이라면 [AI 시작하기](../../ai/getting-started/)와 [프롬프트 엔지니어링](../../ai/prompt-engineering/)을 먼저 읽어보세요. 이 문서는 그 위에서 동작하는 자율 에이전트의 개념·아키텍처·벤더 플랫폼에 초점을 둡니다. 조직 도입 전략은 [에이전트 도입 가이드](../../ai/agent-adoption/)를 참고하세요.
:::

단일 프롬프트로 답을 받는 방식과 달리, AI 에이전트는 목표를 달성하기 위해 도구를 호출하고 그 결과에 따라 다음 단계를 결정할 수 있습니다.

| 구분 | LLM 프롬프팅 | AI 에이전트 |
| --- | --- | --- |
| 실행 방식 | 단일 요청-응답 | 다단계 루프 (관찰→사고→행동→반복) |
| 외부 연동 | 제한적 | 도구 호출 (API, DB, 파일시스템) |
| 자율성 | 다음 요청은 사용자가 지정 | 허용 범위와 승인 정책 안에서 후속 작업 선택 |

**에이전트가 불필요한 경우:** 단순 질의응답, 정형화된 파이프라인(Step Functions 등), 실시간 응답이 필요한 경우.

---

## 에이전트 유형

| 유형 | 대상 | 예시 | 특징 |
| --- | --- | --- | --- |
| **Desktop Agent** (업무) | 전 직원 | Claude Cowork, AWS Quick, ChatGPT Work, M365 Copilot, Gemini | 로컬 파일·앱 접근, Computer Use, MCP 커넥터 |
| **Coding Agent** (개발) | 엔지니어링 | Kiro, Claude Code, Codex, Grok Build, Copilot, Antigravity, OpenCode | 터미널/IDE/Git, 코드 생성·수정·테스트·PR |
| **자율 운영 에이전트** | DevOps/보안/FinOps | AWS Ops Agent / AWS Security Agent / AWS Ops Agent for FinOps, Security Copilot, Google SecOps Agents | 실행 시간과 승인 조건은 제품 및 작업별로 다름 |

### Desktop Agent — 왜 등장했는가

Desktop Agent는 제품에 따라 로컬 파일·앱, 브라우저, 외부 커넥터를 사용하고 여러 단계의 작업을 수행합니다.

| 구분 | 셀프호스팅 (OpenClaw, Hermes 등) | 관리형 (Claude Cowork, Quick, Copilot) |
| --- | --- | --- |
| 배포 | 설치·업데이트를 직접 관리 | 제품에 따라 MDM·SSO로 중앙 관리 |
| 모델 | 로컬/개인 API 키 | 벤더 호스팅 (프론티어 모델) |
| 데이터 통제 | 로컬과 연결 서비스의 정책을 직접 설정 | 제품·플랜에 따라 DLP, 커넥터 제한, 감사 로그 제공 |
| 장점 | 실행 환경과 도구 구성의 유연성 | 관리 기능과 기업 도구 연동을 활용 가능 |

[Claude Cowork](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)는 웹·데스크톱·모바일에서 쓸 수 있으며 세션은 클라우드에서 실행됩니다. 연결한 로컬 파일 작업에는 해당 컴퓨터의 Claude Desktop 앱이 열려 있어야 합니다.

:::note
도입 평가에서는 모델과 함께 데이터소스 연결 범위, 파일 접근 권한, 승인·감사 기능을 검토하세요. 조직 차원의 적용 절차는 [에이전트 도입 가이드](../../ai/agent-adoption/)를 참고하세요.
:::

### 자율 운영 에이전트

에이전트의 업무 범위와 실행 권한은 도메인 및 제품별로 확인하세요.

| 도메인 | AWS | Microsoft | Google Cloud |
| --- | --- | --- | --- |
| 보안 | AWS Security Agent (GA) | Security Copilot Phishing Triage (GA) | Google SecOps Triage and Investigation (GA) |
| DevOps/SRE | AWS Ops Agent (GA, 이전 AWS DevOps Agent) | Azure Copilot Troubleshooting Agent (GA) | Gemini Cloud Assist investigations (Preview, 지원 계약 또는 접근 승인 필요) |
| FinOps | [AWS Ops Agent for FinOps](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/) (Preview) | Azure Copilot 비용 최적화 | — |
| 코딩 | Kiro (IDE/CLI/Web) | GitHub Copilot | Antigravity |

- AWS DevOps/SRE: [네트워크 연결 문제 분석](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/) (Preview).
- AWS DevOps/SRE: [코드 변경 위험 분석 GA (2027-02-02까지 추가 요금 없음)](https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/).
- AWS DevOps/SRE: [constellations](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/) (팀 간 사고 조사 조율).
- AWS DevOps/SRE: [Slack 코드 채널과 Microsoft Teams 양방향 대화](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-devops-agent-slack-code-channels-teams-two-way/)를 지원한다(2026-11-19).

### 상시 가동 프로액티브 에이전트로의 전환

상시 가동 에이전트는 백그라운드에서 작업을 이어갈 수 있습니다. 프로액티브 에이전트는 일정이나 이벤트에 따라 작업을 제안하거나 실행할 수 있습니다.

제품을 비교할 때 다음 기능과 제약을 확인하세요.

- **백그라운드 실행** — 앱을 닫거나 기기가 꺼진 상태에서 계속 실행할 수 있는지 확인합니다.
- **실행 환경** — 클라우드 실행과 로컬 기기 접근에 필요한 조건을 확인합니다.
- **선제적 점검** — 연결 앱의 이벤트나 예약 일정으로 실행을 시작할 수 있는지 확인합니다.
- **민감 행동 통제** — 발송·결제·삭제에 적용할 수 있는 승인 및 감사 기능을 확인합니다.

아래는 각 벤더의 대표 제품입니다. "구분"은 소비자용인지 기업용인지를 나타냅니다.

| 제품 | 벤더 | 공개 | 구분 | 거버넌스·보안 특징 |
| --- | --- | --- | --- | --- |
| [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) | Meta | 2026.09 | 소비자 | 전용 Secure VM에서 동작. 별도 Sentinel 에이전트가 외부 송신을 승인하고, 자격증명을 노출하지 않고 사용 |
| [Autopilot](https://learn.microsoft.com/copilot/autopilot/requirements) (이전 Scout) | Microsoft | 2026.06–09 | 기업 | 별도 에이전트 ID와 승인 제어. Frontier Preview에서 제공 |
| [Quick 상시 에이전트](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) | AWS | 2026.09 | 기업 | 스케줄·모니터링 에이전트가 클라우드에서 상시 실행. 관리자 제어(MDM·권한), Purview DLP 연동 |
| [Gemini Spark / Daily Brief](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) | Google | 2026.05 (I/O) | 소비자 | 클라우드 백그라운드 실행. Mac 앱에서 권한을 부여한 로컬 파일 사용 가능 |
| [dots](https://openai.com/index/introducing-dots/) | OpenAI | 2026.09 (DevDay) | 소비자/기업 | 상시 가동 클라우드 실행. ChatGPT Plus·Pro·Business·Enterprise 지원 |
| [Claude Duet](https://claude.com/resources/articles/claude-duet) | Anthropic | 2026.10 | 소비자/팀 | 민감 행동 전에 사용자 확인. 지원 국가의 Pro·Max·Ultra·Team에서 대기 명단 없이 제공 |

:::note
조직 도입 시 에이전트 ID, DLP 적용 지점, 민감 행동 승인, 감사 로그를 확인하세요. 적용할 정책과 비인간 ID 관리 방법은 [에이전트 도입 가이드](../../ai/agent-adoption/)를 참고하세요.
:::

:::caution
상시 가동 에이전트는 두 가지 리스크가 큽니다. 첫째, 장시간 자율 실행으로 **비용이 급증**할 수 있습니다. 둘째, 외부 입력을 통한 **크로스 앱 프롬프트 인젝션**에 노출될 수 있습니다. 세션 예산·자동 중단, 커넥터 허용 목록, 발송·결제 전 승인 게이트를 함께 적용하세요. 상세 리스크는 아래 [Desktop Agent 고유 리스크](#desktop-agent-고유-리스크)를 참고하세요.
:::

---

## 아키텍처 패턴

| 패턴 | 설명 | 적합한 경우 |
| --- | --- | --- |
| **ReAct** | 추론과 행동을 번갈아 수행 | 단일 에이전트, 단순 도구 호출 |
| **Plan-and-Execute** | 전체 계획 후 순차 실행 | 복잡한 다단계 작업 |
| **멀티에이전트** | 역할별 전문 에이전트 협업 | 대규모 워크플로, 도메인 분리 |
| **Human-in-the-Loop** | 위험한 행동 전 사람 승인 | 프로덕션, 고위험 작업 |

---

## 에이전트 프로토콜 — MCP, A2A

| 프로토콜 | 역할 | 핵심 |
| --- | --- | --- |
| [MCP](https://modelcontextprotocol.io/) | 에이전트 → 도구/데이터 | 2026-07-28 스펙. 스테이트리스 코어와 확장 프레임워크 |
| [A2A](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/) | 에이전트 → 에이전트 (크로스 벤더) | v1.0 (2026.03 안정판). 멀티프로토콜 바인딩과 서명된 Agent Card |

MCP와 A2A는 [Agentic AI Foundation](https://aaif.io/blog/where-a2a-fits-in-the-open-agent-ecosystem)의 프로젝트입니다.

### MCP 2026-07-28 주요 변경

2026-07-28 개정판의 주요 변경입니다.

- **스테이트리스 코어** — 프로토콜 수준 세션(`Mcp-Session-Id`)과 `initialize` 핸드셰이크 제거. 서버리스/엣지 배포 가능
- **Extensions 프레임워크** — 역방향 DNS 식별자로 확장을 구분하고 코어 스펙과 독립적으로 버전 관리
- **Tasks** — 실험 기능을 코어에서 공식 확장으로 이동. 장기 실행 작업의 상태 확인을 지원
- **MCP Apps** — 호스트가 서버에서 받은 인터랙티브 UI를 샌드박스에서 렌더링
- **인증 강화** — OAuth 2.1 기반 권한 부여 개선
- **공식 폐기 정책** — Roots, Sampling, Logging이 deprecated 표시

AgentCore Gateway는 2026-07-28 개정판을 지원합니다. 도입 시 클라이언트·서버의 지원 버전과 확장을 각각 확인하세요.

---

## 벤더별 에이전트 플랫폼

| 벤더 | 플랫폼 | 특징 |
| --- | --- | --- |
| AWS | [Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | 프레임워크 비종속, Harness(관리형, 오픈소스 Strands harness와 별개), Memory, Gateway(도구 연결·호출), MCP |
| Azure | [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview) | 프롬프트·음성·호스팅 에이전트, MCP, [Agent 365](https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753) 거버넌스 |
| Google | [Gemini platform](https://cloud.google.com/gemini/platform) (이전 Gemini Enterprise Agent Platform) | 오픈소스 ADK, A2A 지원, Agent runtime |
| OCI | [OCI Enterprise AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm) | Responses API와 호스팅 에이전트, MCP 도구. [Autonomous AI Database Serverless](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-11-support-mcp-server.htm) — A2A 서버와 MCP 서버를 내장 도구로 지원 (2026-11-10 출시). MCP 서버는 [외부 IdP 로그인](https://docs.oracle.com/en-us/iaas/releasenotes/autonomous-database-serverless/2026-12-extauth-support-mcp.htm)을 지원한다(2026-12-10). |

- Bedrock AgentCore: [Payments](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/) (2026-08-18 GA), [2026-11-29 전자상거래 결제 추가](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/).
- Bedrock AgentCore: [Connections](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/) (Preview, Harness 외부 도구 연동), [에이전트·플릿 비용 가시성](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/) (Preview).
- Amazon Bedrock: [Claude Managed Agents](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) (Preview, 도구 실행에 고객 AWS 계정 사용), [Managed Agents for OpenAI](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai.html) (Preview, 로컬 도구를 고객 실행 환경에서 구동 가능).
- Gemini platform: [IAM Agent Identity](https://docs.cloud.google.com/iam/docs/release-notes#November_23_2026) (GA, 에이전트 자체 ID로 외부 서비스 및 Cloud Run·GKE 워크로드 인증). [리전·멀티리전 엔드포인트](https://docs.cloud.google.com/iam/docs/release-notes#December_08_2026)는 GA(2026-12-08).
- Gemini platform: [GKE](https://docs.cloud.google.com/kubernetes-engine/docs/release-notes-new-features) — Agent Sandbox (GA), Agent Substrate (GA, GKE Standard), Agent Identity for GKE (GA), Agent Gateway (Preview, Rapid 채널).
- Gemini platform: [CEL 정책](https://docs.cloud.google.com/gemini/platform/govern/policies/configure-cel-policies) (Preview, MCP 도구 호출의 인수를 규칙으로 검사해 허용·거부).

### 에이전트 레지스트리와 게이트웨이

조직에서 에이전트와 도구가 늘어나면, 팀마다 같은 기능을 중복 제작하고 "누가 무엇을 만들었는지" 추적하기 어려워집니다. 이를 다루는 두 계층이 등장했습니다 — **레지스트리(Registry)** 는 무엇이 존재하는지 찾는 카탈로그이고, **게이트웨이(Gateway)** 는 도구 호출이 실제로 지나가는 런타임 진입점입니다. 둘은 대체재가 아니라 보완재입니다.

| 구분 | 에이전트 레지스트리 | 에이전트 게이트웨이 |
| --- | --- | --- |
| 역할 | 발견·메타데이터 카탈로그·거버넌스 | 도구 호출 중계·프로토콜 변환·런타임 인증 |
| 다루는 것 | 에이전트·도구·스킬·MCP 서버의 레코드(소유자, 프로토콜, 노출 기능, 호출 방법) | REST·Lambda·Smithy·MCP를 호출 가능한 MCP 도구로 변환 |
| 주 작업 | 검색, 게시 승인(큐레이션), 소유권 추적 | ingress·egress 인증, 라우팅, 감사 로깅 |

:::note
레지스트리 등록은 "무엇이 존재하는가"를 식별하는 것이지 실행 권한을 부여하는 것이 아닙니다. 호출 시점의 권한·격리는 게이트웨이와 런타임 가드레일이 별도로 담당합니다. 전사 에이전트 거버넌스 구축 절차는 [에이전트 도입 가이드](../../ai/agent-adoption/)를 참고하세요.
:::

주요 벤더가 레지스트리/디렉터리 서비스를 제공하며, 다수는 자사뿐 아니라 타 공급자·온프레미스 에이전트까지 등록 범위를 넓히고 있습니다. 다만 강조점은 벤더마다 다릅니다.

| 벤더 | 서비스 | 상태·초점 |
| --- | --- | --- |
| AWS | [Agent Registry](https://aws.amazon.com/bedrock/agentcore/) (Bedrock AgentCore) | 2026.08 GA. 에이전트·도구·스킬·MCP 서버 카탈로그, 큐레이터 승인, IAM·OAuth(JWT) |
| Google Cloud | [Agent Registry](https://docs.cloud.google.com/agent-registry/overview) (Gemini Enterprise Agent Platform) | GA. MCP 서버·도구·에이전트 카탈로그, 런타임 자동 등록(일부 Preview) |
| Microsoft | [Entra Agent Registry](https://learn.microsoft.com/entra/agent-id/identity-platform/what-is-agent-registry) (Entra Agent ID) | Preview. ID·디렉터리 관점 — 타사 빌더·멀티플랫폼 에이전트 인벤토리 가시성 |

:::note[누구에게 맞나]
- **에이전트를 만드는 사용자(개발자·비개발자)** — 필요한 기능이 이미 있는지 검색해 재사용하고, 설치 전에 그 에이전트·도구가 무엇을 하는지 레코드로 확인합니다. 자신이 만든 것을 등록하면 조직 내에서 발견·재사용되는 자산이 됩니다. 승인(큐레이션)이 켜진 레지스트리에서는 게시가 검토를 거친 뒤 검색에 노출됩니다.
- **IT·플랫폼 관리** — 조직 전역 에이전트·도구·MCP 서버의 인벤토리와 게시 승인 절차를 운영하고, IAM·OAuth 인증과 암호화·감사로 접근을 통제합니다. 가시성의 범위는 등록·수집 대상에 따라 달라지므로, 실행 통제는 게이트웨이·런타임 정책으로 별도 적용합니다.
:::

### 오픈소스 프레임워크

| 프레임워크 | 특징 |
| --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 상태 머신 기반 멀티에이전트 |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 역할 기반 협업 |
| [Strands Agents](https://strandsagents.com/) | AWS 오픈소스, 모델 비종속. SDK(부품 직접 조립) + harness(조합 계층, `create_harness()`로 완성형 에이전트 반환, 공개 2026-09-21) |
| [AG2](https://ag2.ai/) (구 AutoGen) | 커뮤니티 포크, 오픈소스 AgentOS |
| [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/) | AutoGen 후속, 2026.04 GA |

:::note[Strands 3계층 구분]
- **SDK** — 에이전트 구성 요소(부품)를 직접 조립하는 라이브러리.
- **harness** — SDK 위의 얇은 조합 계층. 도구·컨텍스트·세션·메모리·훅과 시스템 프롬프트를 구성한 표준 Strands Agent를 반환하며, 모든 기본값은 변경할 수 있습니다.
- **Bedrock AgentCore** — 에이전트를 관리형 환경에서 호스팅하는 별도 런타임 계층.

harness는 로컬이나 어느 클라우드에서나 실행할 수 있습니다.
:::

---

## 코딩 에이전트

| 제품 | 제공사 | 특징 |
| --- | --- | --- |
| [Kiro](https://kiro.dev/) | AWS | Spec-driven, Hooks, IDE/CLI/Web |
| [Claude Code](https://github.com/anthropics/claude-code) | Anthropic | Agent Teams, 29 hooks, 플러그인 |
| [Codex](https://openai.com/codex/) | OpenAI | 병렬 에이전트, Computer Use |
| [Grok Build](https://x.ai/news/grok-build-cli) | xAI | 8 병렬 서브에이전트, Git worktree 격리 |
| [GitHub Copilot](https://github.com/features/copilot) | Microsoft | Agent Mode, Agent Merge, Cloud Sessions |
| [Antigravity](https://antigravity.google/) | Google | Agent-first IDE, Managed Agents, [`/swarm`](https://antigravity.google/docs/swarm/) (Preview, 여러 에이전트가 프롬프트 하나의 작업을 나눠 수행) |
| [OpenCode](https://opencode.ai/) | Anomaly | 오픈소스, 모델 비종속 |

:::note
Claude Code는 100만(1M) 토큰 컨텍스트를 지원합니다(2026년 3월 GA). Max·Team·Enterprise 플랜에서 대형 코드베이스 전체를 한 세션에서 다루는 데 활용할 수 있으며, 지원 모델·조건은 [공식 문서](https://claude.com/blog/1m-context-ga)에서 확인하세요.
:::

---

## 배포와 운영

| 항목 | 내용 |
| --- | --- |
| **비용** | 모델과 도구를 반복 호출하므로 태스크별 비용을 계측하고 예산·반복 횟수 상한을 설정 |
| **평가** | 태스크 성공률, 도구 선택 정확도, 환각률. 벤더별 평가 서비스 활용 |
| **관측** | OpenTelemetry 기반 트레이싱. 에이전트 특화 지표는 [LLMOps](../../ai/llmops/) 참고 |
| **보안** | 프롬프트 인젝션, 권한 상승, 데이터 유출, 무한 루프. 상세는 [AI 보안](../../security/ai-security/) 참고 |

### Desktop Agent 고유 리스크

| 리스크 | 대응 |
| --- | --- |
| 장시간 실행 비용 급증 | 세션 예산, 자동 중단 |
| 크로스 앱 인젝션 | 커넥터 허용 목록, 입력 정화 |
| 자율 에이전트 드리프트 | 체크포인트, kill switch, diff 리뷰 |
| 섀도 AI | 공식 Desktop Agent로 동등 경험 제공 |

---

## 체크리스트

- [ ] 에이전트가 필요한 작업인지 판단 (단순 프롬프트로 충분한지)
- [ ] 도구별 최소 권한 + 화이트리스트
- [ ] 가드레일 (입력/출력/실행 제한)
- [ ] Human-in-the-Loop 정책
- [ ] 트레이싱·모니터링 (OpenTelemetry)
- [ ] 비용 예산 및 서킷 브레이커
- [ ] 다수 에이전트 운영 시: 에이전트·도구·MCP 서버 인벤토리(레지스트리)와 게시 승인 절차 — 실행 통제는 게이트웨이·런타임 정책으로 별도 적용
- [ ] 도입 전략은 [에이전트 도입 가이드](../../ai/agent-adoption/) 참고

## 관련 문서

- [에이전트 도입 가이드](../../ai/agent-adoption/) — AX 전략, 롤아웃, 거버넌스
- [AI 플랫폼과 모델 비교](../../ai/ai-ml/) — 모델 카탈로그
- [LLMOps](../../ai/llmops/) — 에이전트 관측, 평가, 비용
- [AI 보안](../../security/ai-security/) — 가드레일, 프롬프트 인젝션
- [LLM 채널 선택 가이드](../../ai/1p-vs-3p/) — Seat vs API, 채널 패턴
- [현장 배포 (Field Deployment)](../../about-cloud/field-deployment/) — 고객 환경에서 에이전트를 프로덕션에 안착시키고 고라이브·Human-in-the-Loop를 판단하는 역할

## 참고하기

- [Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/)
- [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-get-started.html) · [Google Agent Registry](https://docs.cloud.google.com/agent-registry/overview) · [Microsoft Entra Agent Registry](https://learn.microsoft.com/entra/agent-id/identity-platform/what-is-agent-registry)
- [Microsoft Foundry Agents](https://learn.microsoft.com/azure/ai-foundry/agents/)
- [Gemini Agent Platform](https://cloud.google.com/products/agent-builder)
- [MCP](https://modelcontextprotocol.io/) · [MCP 2026-07-28 Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) · [A2A](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/)
- [Kiro](https://kiro.dev/) · [Claude Code](https://github.com/anthropics/claude-code) · [Codex](https://openai.com/codex/)
- 프로액티브 에이전트: [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [Microsoft Scout](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) · [Microsoft Copilot (Home·Code·Autopilot)](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) · [AWS Quick](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/) · [Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [OpenAI DevDay 2026](https://openai.com/devday/2026/) · [Claude Duet](https://claude.com/resources/articles/claude-duet)
