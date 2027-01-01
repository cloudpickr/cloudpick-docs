---
title: "싱가포르 개요"
description: "싱가포르 시장 특화 가이드 — MTCS 클라우드 보안 표준, PDPA 개인정보보호법"
---

> 문서 기준: 2026년 9월

## 개요

이 섹션은 싱가포르 시장에서 클라우드를 도입·운영할 때 마주치는 규제 환경을 다룹니다. 앞선 벤더 중립 문서들이 글로벌 공통 아키텍처를 다뤘다면, 이 가이드는 싱가포르 고유의 인증 제도와 법률에 초점을 맞춥니다.

싱가포르는 도시국가 특유의 작은 내수 시장에도 불구하고, AWS·Microsoft Azure·Google Cloud·Oracle Cloud Infrastructure가 싱가포르 리전을 운영하는 거점입니다. AWS는 Asia Pacific (Singapore) 리전(`ap-southeast-1`)을, Microsoft Azure는 Southeast Asia 리전(물리적 위치 싱가포르)을, Google Cloud는 `asia-southeast1` 리전(주롱 웨스트)을, Oracle Cloud Infrastructure는 Singapore(`ap-singapore-1`)와 Singapore West(`ap-singapore-2`) 리전을 제공합니다. 성숙한 법제도, 영어 기반 비즈니스 환경, ASEAN 디지털장관회의가 승인한 ASEAN 데이터 관리 프레임워크(DMF)와 국경 간 데이터 흐름을 위한 모델 계약 조항(MCCs) 등 역내 상호운용 도구가 있어, 많은 글로벌 기업이 아세안 시장 진출의 관문(gateway)으로 싱가포르를 택하는 사례가 많습니다. 다만 인도네시아는 공공 범위 전자시스템 운영자에게 시스템과 전자데이터의 국내 관리·처리·저장을 원칙적으로 요구하며, 국내에 저장 기술이 없으면 국외에서의 관리·처리·저장을 허용합니다. 베트남은 국내 기업에 베트남 내 데이터 저장을 요구하고, 일정 분야의 외국 기업에는 제공 서비스가 사이버보안법 위반에 이용되었다는 통보와 서면 협조 요청을 이행하지 않는 경우 데이터 저장과 지점 또는 대표사무소 설치를 요구합니다. 싱가포르 PDPA는 국외 이전 자체를 금지하지 않고, 이전받는 측이 PDPA에 상응하는 보호를 제공하도록 요구합니다. 리전 설계 시 국가별 규제 편차를 함께 고려해야 합니다.

## 다루는 주제

- **[MTCS (멀티티어 클라우드 보안 표준)](../singapore/mtcs/)** — SS 584 표준의 Level 1–3 등급 체계, IMDA 운영 체계, 하이퍼스케일러 인증 현황, 금융권 추가 요건(MAS TRM, OSPAR)을 정리합니다. 공공·금융 부문 진출 시 사실상의 게이트 역할을 합니다.
- **[PDPA (개인정보보호법)](../singapore/pdpa/)** — 국경 간 이전 제한(Transfer Limitation Obligation), 2026년 4월 14일 이전 가이드, 지정 인증(APEC·글로벌 CBPR/PRP), 글로벌 기업의 아세안 리전 설계 시사점, DNC(Do Not Call) 등 실무 유의점을 다룹니다.
- **[정부 클라우드 (GCC·IM8·SGTS)](../singapore/government-cloud/)** — GovTech가 운영하는 GCC(Government on Commercial Cloud)의 구조와 GCC+, IM8을 포함한 ICT&SS 정책 개혁, SG Tech Stack, 정부 조달 참여 요건을 정리합니다.
- **[AI 거버넌스](../singapore/ai-governance/)** — NAIS 2.0 국가 AI 전략, Model AI Governance Framework(생성형 AI판 및 2026년 1월 22일 에이전틱 AI판), AI Verify 테스팅 프레임워크, PDPA와의 관계, 아세안·동남아 지역 연계(SEA-LION 등)를 다룹니다.

:::note
이 섹션의 내용은 규제·인증 현황을 다룹니다. 각 문서 하단 "참고하기" 섹션의 출처를 통해 최신 공식 발표를 직접 확인하는 것을 권장합니다.
:::

## 관련 문서

- [컴플라이언스](../governance/compliance/)
- [데이터 보호와 워크로드 보안](../security/data-protection/)

## 참고하기

- 국제 인증·벤더 허브는 [규정 준수 (Compliance)](../governance/compliance/)를 참고하세요.
- [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html)
- [Azure regions list](https://learn.microsoft.com/en-us/azure/reliability/regions-list)
- [Google Cloud regions and zones](https://docs.cloud.google.com/compute/docs/regions-zones)
- [OCI Regions and Availability Domains](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm)
- [Guide to Cross-Border Data Transfers — PDPC](https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/guide-to-cross-border-data-transfers)
