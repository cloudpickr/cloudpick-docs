---
title: "국내 파운데이션 모델 제공사 비교"
description: "네이버, LG AI연구원, 카카오, KT, 업스테이지, NC AI, SKT 등 국내 FM 제공사의 모델·라이선스·제공 채널을 비교합니다."
---

> 문서 기준: 2026년 9월

## 개요

한국에는 대기업 계열사부터 스타트업까지 다수의 파운데이션 모델(FM) 제공사가 있습니다. 이 문서는 주요 제공사의 최신 모델, 라이선스 구조, 제공 채널을 정리하고, 글로벌 모델 대비 국내 모델을 선택할 때 고려할 기준을 다룹니다.

:::note
모델 버전과 라이선스 조건은 빠르게 바뀝니다. 아래 표는 2027년 1월 기준이며, 도입 전 각 사의 공식 문서에서 최신 조건을 재확인하세요.
:::

## 제공사별 현황

| 제공사 | 대표 모델 | 최신 버전(2027.1 기준) | 라이선스 | 주요 제공 채널 |
| --- | --- | --- | --- | --- |
| 네이버(클라우드) | HyperCLOVA X | SEED(경량/오픈), THINK(추론 특화), DASH(경량·고속) 라인업. 2025.12 SEED 32B Think/8B Omni, 2026.6 SEED 4B 옴니모달(국방 특화) 공개 | SEED 시리즈(0.5B–32B Think·8B Omni)는 Hugging Face 공개(자체 라이선스: MAU 1,000만 초과·경쟁 서비스는 별도 허락 필요), 상위 모델은 API 전용 | Hugging Face, 네이버클라우드 CLOVA Studio API (Basic/Exclusive/Neurocloud for HyperCLOVA X) |
| LG AI연구원 | EXAONE | K-EXAONE 2.0(750B-A37B MoE, 2026.7), EXAONE 4.5(33B VLM, 2026.4), EXAONE 4.0(하이브리드 추론, 2025.7) | K-EXAONE 2.0은 **Apache 2.0**(상업적 이용 허용), EXAONE 4.0·4.5는 연구·교육용(NC)으로 **상업적 이용 시 별도 라이선스 계약 필요** | Hugging Face 모델 공개, LG AI Research 자체 API |
| 카카오 | Kanana | Kanana-2 시리즈(30B-A3B MoE 2026.1 업데이트, 1.3B/3B SLM 2026.7, 임베딩·오디오·비전·옴니 2026.10–12 공개) | Kanana-2는 Kanana License(자체 서비스 상업 이용 가능, 제3자 API·SI·온디바이스 재판매 및 MAU 1,000만 초과 시 별도 계약 필요); Kanana 1.5는 Apache 2.0 | Hugging Face 오픈소스 배포. 온디바이스 구동 최적화 |
| KT | 믿:음(Mi:dm) | 믿:음 K 2.5 Pro(32B·128K 컨텍스트, 2026.2 MWC26 공개). 이전 Mi:dm 2.0(2025.7)은 Base 11.5B + 온디바이스 Mini 2.3B 구성 | Mi:dm 2.0은 **MIT 라이선스**(상업적 이용 허용), 믿:음 K 2.5 Pro는 엔터프라이즈 B2B·B2G 공급 | Hugging Face(Mi:dm 2.0), KT 엔터프라이즈 AI 플랫폼·구축형(Self-host/VPC/On-Premise) B2B·B2G 공급 |
| 업스테이지 | Solar | Solar Pro 4(에이전트 특화, 512K 컨텍스트, 2026.8)가 현행 플래그십. 경량 Solar Mini 4.5(34B-A3B, 512K, 2026.12 Mini 4 대체) 및 오픈웨이트 Solar Open 2(250B-A15B MoE, 2026.7) 병행. 이전 Solar Pro 3(2026.1·3)는 2026.10 지원 중단 | Pro·Mini 계열은 폐쇄형 API, Solar Open 2는 Upstage Solar License(Apache 2.0 기반, 상업적 이용 허용·파생 모델 'Solar' 표기 의무) | Upstage Console API, OpenRouter, AWS Marketplace, Azure Marketplace, Snowflake Marketplace, 온프레미스 |
| NC AI | VARCO | VARCO-VISION 2.0(2025.7, 멀티모달 14B/1.7B/OCR·임베딩 공개), VARCO 3D 2.0, VARCO Sound(오디오·음향 생성) | VARCO-VISION 2.0은 **CC-BY-NC-4.0**(비상업적 이용 전용), 상업·버티컬 제품은 별도 계약 | Hugging Face(비상업 공개), AWS SageMaker JumpStart·자체 플랫폼(VARCO 3D·Sound) |
| SK텔레콤 | A.X | A.X K2(688B-A33B MoE, 2026.8), A.X K1(519B-A33B MoE, 2026.1), A.X 4.0(72B/7B, 2025.4 출시·7월 오픈소스 공개, Qwen2.5 기반 한국어 추가 학습) | A.X K2·K1·4.0 Light·3.1은 **Apache 2.0**(상업적 이용 허용), A.X 4.0(72B)은 Qwen License | GitHub/Hugging Face, SKT 자체 서비스('에이닷') 연동 |

## 한국어 성능과 벤치마크

한국어 LLM 평가에는 KMMLU(한국어 지식 이해), KoBEST, HAE-RAE 등이 사용됩니다. 예를 들어 SK텔레콤은 A.X 4.0이 KMMLU에서 78.3점을 기록해 GPT-4o(72.5점)를 상회했다고 발표했습니다. 다만 벤치마크 점수는 제공사 자체 발표에 기반한 경우가 많으므로, 도입 전 자사 업무 데이터 기반의 별도 평가(RAG 정확도, 도메인 용어 처리 등)를 병행하는 것을 권장합니다.

## 벤더 생태계 구도

이들 중 업스테이지, SK텔레콤, LG AI연구원은 정부의 「독자 AI 파운데이션 모델」 프로젝트 2차 단계평가(2026년 8월 18일 결과 발표)를 통과했습니다. 모티프테크놀로지스는 'Motif 3'로 글로벌 AAII Top 10에 진입했으나 종합 평가에서 탈락했고, 네이버클라우드와 NC AI는 1차 단계평가(2026년 1월)에서 탈락했습니다. 정부는 2026년 12월 30일 기존 독파모 사업을 투트랙(현장 활용성 강화 + 중소·스타트업 경량·특화 모델)으로 개편하고 별도로 민관 합작 프론티어AI 기업(2027년 7월 출범 목표)을 추진하기로 의결했습니다. NC AI는 이후 범용 LLM보다 3D·사운드 등 버티컬 생성 AI로 포지셔닝을 이동하는 모습을 보이고 있습니다. 자세한 선정 경과는 [소버린 AI·독자 파운데이션 모델 정책](../../../korea/ai/sovereign-fm-policy/) 문서를 참고하세요.

## 한국 엔터프라이즈 채널 선택

| 요구사항 | 권장 채널 |
| --- | --- |
| 한국어 특화 + 멀티클라우드 | Upstage Solar, LG EXAONE (1P 또는 AWS/Azure Marketplace) |
| 데이터 주권 / 망분리 | 온프레미스(Upstage, EXAONE, Llama) 또는 국내 리전 3P |
| 기존 AWS/Azure 커밋 소진 | 3P (Bedrock / Azure Foundry / Marketplace) |
| 최신 글로벌 FM 즉시 접근 | 1P (OpenAI, Anthropic 직접) |
| 금융/공공 컴플라이언스 | 3P (클라우드 인증 상속) + 온프레미스 하이브리드 |
| 독자파운데이션모델 정책 대응 | 정책 참여 모델 확인 후 채널 선택 (공공/금융 조달 시) |

글로벌 1P/3P 패턴 자체는 [1P vs 3P 모델 제공](../../../ai/1p-vs-3p/)을 참고하세요.

## 글로벌 모델 대비 선택 기준

국내 FM과 GPT·Gemini·Claude 등 글로벌 모델 중 무엇을 선택할지는 벤더 우열이 아니라 **워크로드 요건**에 따라 판단해야 합니다.

- **규제·주권 요건**: 망분리 규제([망분리와 네트워크 격리](../../../korea/security/network-isolation/) 참고)나 공공 조달([CSAP](../../../korea/security/csap/) 참고) 대상 워크로드는 국내 리전에서 서비스되는 모델이 유리한 경우가 많습니다. 데이터가 해외로 이전되면 안 되는 워크로드는 국내 제공사의 국내 데이터센터 기반 API를 우선 검토하세요.
- **한국어·도메인 특화 성능**: 일반 상식·추론은 글로벌 최상위 모델이 여전히 앞서는 경우가 많지만, 한국어 어휘·존댓말·업계 용어 처리에서는 국내 모델이 강점을 보이는 사례가 보고됩니다. 반드시 자체 벤치마크로 검증하세요.
- **라이선스와 커스터마이징**: SKT A.X(K2·K1·4.0 Light), LG K-EXAONE 2.0, KT Mi:dm 2.0, 업스테이지 Solar Open 2는 Apache 2.0 또는 MIT 기반 라이선스로 상업적 파인튜닝·배포가 가능합니다. 카카오 Kanana-2와 네이버 SEED는 자체 라이선스(MAU 1,000만 초과나 제3자 API·SI 재판매 등 별도 계약 조건)가 적용되며, EXAONE 4.0·4.5와 NC AI VARCO-VISION 2.0은 비상업(NC) 라이선스이므로 상업 이용 시 별도 계약이 필요합니다. 온프레미스·VPC 폐쇄망 배포가 필요하면 모델별 라이선스 원문을 가장 먼저 확인해야 합니다.
- **벤더 지속가능성**: 소버린 AI 프로젝트의 단계평가와 투트랙·프론티어AI 개편에서 보듯 국내 FM 생태계는 아직 유동적입니다. 특정 벤더에 장기 종속되는 아키텍처보다 API 게이트웨이를 통해 모델을 교체 가능하게 구성하는 것이 리스크를 줄입니다.
- **비용**: 업스테이지 Solar Pro 4는 정가 기준 100만 토큰당 입력 0.30달러 / 출력 1.20달러(경량 Solar Mini 4.5는 입력 0.03달러 / 출력 0.12달러) 수준으로 공개되는 등 국내 모델이 가격 경쟁력을 내세우는 경우가 있습니다. 다만 초당 처리량, 컨텍스트 길이 등 조건이 다르므로 단순 토큰 단가만으로 비교하지 마세요.
- **에이전틱·멀티모달 지원**: 카카오 Kanana-2, KT 믿:음 K, NC AI VARCO-VISION 등은 에이전틱 AI·멀티모달을 별도 라인업으로 강화하는 추세입니다. 단순 텍스트 생성을 넘어서는 유스케이스라면 해당 라인업의 성숙도를 별도로 확인하세요.

## 도입 체크리스트

- [ ] 워크로드가 망분리·CSAP 대상인지 확인했는가 (대상이면 국내 리전 API를 우선 검토)
- [ ] 자체 업무 데이터로 한국어·도메인 벤치마크를 재현했는가 (제공사 발표 수치만으로 판단하지 않음)
- [ ] 온프레미스/VPC 폐쇄망 배포가 필요한 경우, 해당 모델의 라이선스가 상업적 파인튜닝·재배포를 허용하는지 확인했는가
- [ ] 특정 벤더 API에 강결합되지 않도록 게이트웨이/추상화 계층을 두었는가
- [ ] 선택한 벤더가 소버린 AI 프로젝트 평가 등 정책 변수에 노출되어 있는지 확인했는가
- [ ] 토큰 단가뿐 아니라 컨텍스트 길이, 처리량(TPS), SLA를 함께 비교했는가

## 관련 문서

- [소버린 AI·독자 파운데이션 모델 정책](../../../korea/ai/sovereign-fm-policy/)
- [CSAP (클라우드 보안 인증)](../../../korea/security/csap/)
- [망분리와 네트워크 격리 (한국)](../../../korea/security/network-isolation/)
- [소버린 랜딩존](../../../governance/landing-zone/#소버린-랜딩존-sovereign-landing-zone)

## 참고하기

- [네이버, 최상급 언어 능력 갖춘 추론모델 'HyperCLOVA X' — 네이버클라우드](https://www.navercloudcorp.com/ko/media/pressrelease/view/?seq=33058)
- [CLOVA Studio 상품 안내 — 네이버 클로바](https://clova.ai/clova-studio)
- [차세대 하이브리드 AI, EXAONE 4.0 공개 — LG AI Research](https://www.lgresearch.ai/blog/view?seq=575)
- [LG AI Research Unveils K-EXAONE 2.0 — LG AI Research](https://www.lgresearch.ai/news/view?seq=678)
- [LG Reveals Next-Gen Multimodal AI 'EXAONE 4.5' — PR Newswire](https://www.prnewswire.com/news-releases/lg-reveals-next-gen-multimodal-ai-exaone-4-5-302736993.html)
- [카카오, 업데이트된 'Kanana-2' 모델 4종 오픈소스로 추가 공개 — 카카오](https://www.kakaocorp.com/page/detail/11904)
- [카카오, 경량 언어모델 4종 오픈소스로 공개... "글로벌 수준 성능" — 카카오](https://www.kakaocorp.com/page/detail/12089)
- [더 똑똑해진 카카오의 언어모델 Kanana 1.5, 상업 활용 가능한 오픈소스 공개 — tech.kakao.com](https://tech.kakao.com/posts/706)
- [믿:음 K 2.5 Pro — KT AX Biz Portal](https://ax.kt.com/ax/solution/midm-k-2-5-pro)
- [Hugging Face - K-intelligence/Midm-2.0-Base-Instruct](https://huggingface.co/K-intelligence/Midm-2.0-Base-Instruct)
- [Solar Pro 4: The Agentic Model That Finishes the Job — Upstage](https://www.upstage.ai/blog/en/solar-pro-4)
- [Solar Pro 4 / Solar Mini 4.5 모델 스펙 및 가격 — Upstage Console](https://console.upstage.ai/docs/models/solar-pro-4)
- [Hugging Face - NCSOFT/VARCO-VISION-2.0-14B](https://huggingface.co/NCSOFT/VARCO-VISION-2.0-14B)
- [SK텔레콤, 에이닷 엑스 4.0 지식형 모델 오픈소스로 공개 — SK텔레콤 뉴스룸](https://news.sktelecom.com/213534)
- [Hugging Face - skt/A.X-K2](https://huggingface.co/skt/A.X-K2)
- [GitHub - SKT-AI/A.X-4.0](https://github.com/SKT-AI/A.X-4.0)
