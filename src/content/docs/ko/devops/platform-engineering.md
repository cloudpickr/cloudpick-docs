---
title: "플랫폼 엔지니어링"
description: "플랫폼 엔지니어링과 IDP(Internal Developer Platform)의 개념, 도구, 멀티클라우드 표준화를 설명합니다."
---

> 문서 기준: 2026년 12월

## 개요

:::note[선행 지식 및 연결 문서]
이 문서는 [DevOps 시작하기](../../devops/getting-started/)의 CI/CD·자동화 개념과 [쿠버네티스 운영](../../devops/kubernetes-operations/)을 전제로 하는 심화 주제입니다. 기본 파이프라인 개념은 해당 문서를 먼저 참고하세요. 이 문서는 개발자 셀프서비스를 위한 내부 개발자 플랫폼(IDP) 구축에 초점을 둡니다.
:::

[DevOps](../../devops/getting-started/)가 "개발과 운영의 협업"이라면, **플랫폼 엔지니어링**은 "개발자가 인프라를 의식하지 않고 셀프서비스로 배포할 수 있는 플랫폼을 만드는 것"입니다.

개발자가 Jira 티켓을 열어 인프라팀에 요청하는 대신, 플랫폼이 제공하는 Golden Path를 따라 스스로 환경을 프로비저닝합니다.

## 도입 판단 — 언제, 어떻게

플랫폼 엔지니어링은 모든 조직에 필요한 것이 아닙니다. 도구를 고르기 전에 **도입해야 하는가·언제·어떤 범위로**를 먼저 판단합니다.

| 판단 축 | 도입을 뒷받침하는 신호 | 아직 이른 신호 |
| --- | --- | --- |
| **조직 규모** | 여러 팀의 인프라 요청을 기존 운영 방식으로 처리하기 어려움 | 소수 팀이 직접 인프라를 다뤄도 충분 |
| **반복 업무** | 환경 프로비저닝·배포 요청이 반복되고 티켓 대기가 길어짐 | 요청 빈도가 낮고 표준화 이득이 작음 |
| **셀프서비스 수요** | 개발자가 인프라 세부를 몰라도 배포하길 원함, Golden Path 필요 | 팀별 요구가 제각각이라 표준 경로 합의가 어려움 |
| **운영 인력** | 플랫폼을 제품처럼 지속 운영·개선할 전담 인원 확보 가능 | 플랫폼을 만들 사람은 있으나 유지할 사람이 없음(도입 후 방치 위험) |

**구축 vs 구매:**

- **구매/조립(권장 출발점)** — Backstage(포털), Crossplane/Terraform(프로비저닝), Argo CD(배포)처럼 이미 제공되는 도구를 조합해 필요한 기능부터 구성하세요.
- **자체 구축** — 규제·보안·규모 요건이 기성 도구로 충족되지 않을 때만. 플랫폼 자체의 유지보수 비용을 감당할 수 있어야 합니다.

**중앙화 범위:** 전사 단일 플랫폼을 강제하기보다, **공통 기반(인증·정책·관측·비용 태깅)은 중앙화하고 팀별 자율성이 필요한 영역(언어·프레임워크 선택)은 위임**하는 절충이 현실적입니다. 초기에는 가장 반복적인 1–2개 Golden Path부터 좁게 시작해 점진 확장하는 것이 실패 위험이 낮습니다.

## IDP (Internal Developer Platform)

| 컴포넌트 | 역할 | 주요 도구 |
| --- | --- | --- |
| **개발자 포털** | 서비스 카탈로그, 소유자 추적, 온보딩 | Backstage (CNCF Incubating), Port, Cortex |
| **인프라 셀프서비스** | 환경 요청 → 자동 프로비저닝 | Crossplane v2, Terraform + Atlantis, Pulumi Kubernetes Operator |
| **Golden Path** | 권장 아키텍처 템플릿으로 빠른 시작 | Backstage Software Templates, Cookiecutter |
| **CI/CD 파이프라인 (공통)** | 빌드·검증 워크플로와 배포 표준화 | CI: Tekton, GitHub Actions reusable workflows / CD: Argo CD, Flux |
| **시크릿 관리** | 벤더 시크릿을 K8s/앱에 주입 | External Secrets Operator, HashiCorp Vault |
| **관측가능성 스택** | 메트릭, 로그, 트레이스 통합 수집 | OpenTelemetry, Prometheus, Grafana, Loki |
| **정책 엔진 (가드레일)** | 검증 단계의 IaC 검사와 배포 단계의 정책 적용 | OPA/Gatekeeper, Kyverno, Checkov, Trivy |
| **비용 가시성** | 팀·서비스별 비용 배분과 배포 전 비용 추정 | OpenCost, Kubecost(비용 배분), Infracost(비용 추정) |
| **환경 관리** | 임시 환경(Preview Env) 생성/삭제 | Argo CD ApplicationSet, vCluster |
| **내부 모듈 레지스트리** | 검증된 Terraform 모듈, Helm 차트 | HCP Terraform private registry(모듈), Harbor(OCI Helm 차트) |

### 도구 생태계 맵

**포털 & 카탈로그:**
- Backstage (CNCF Incubating) — 플러그인 기반 포털
- Port — SaaS 개발자 포털
- Cortex — SaaS 개발자 포털, 스코어카드 제공

**GitOps & 배포:**
- Argo CD — Kubernetes용 GitOps 배포, 멀티 클러스터
- Flux — Kubernetes용 GitOps (CNCF Graduated)
- Tekton — K8s 네이티브 CI/CD 파이프라인

**인프라 추상화:**
- Crossplane v2 — Kubernetes API로 클라우드 리소스와 애플리케이션을 구성
- Terraform + Atlantis — PR 기반 plan/apply 자동화

**정책 & 거버넌스:**
- OPA/Gatekeeper — K8s Admission Control
- Kyverno — YAML로 선언하는 정책 리소스

**관측가능성:**
- OpenTelemetry — 벤더 중립 계측 표준 (CNCF Graduated)
- Prometheus + Grafana — 메트릭 수집 및 시각화

**시크릿:**
- HashiCorp Vault — 멀티클라우드 시크릿 관리
- External Secrets Operator — K8s에서 벤더 시크릿 매니저 연동

## 멀티클라우드 표준화

플랫폼 엔지니어링의 핵심 가치 중 하나는 **벤더 차이를 추상화**하는 것입니다.

| 추상화 계층 | 방법 | 도구 |
| --- | --- | --- |
| **인프라 프로비저닝** | 공통 인터페이스로 클라우드별 구현 캡슐화 | [Crossplane](https://www.crossplane.io/) (K8s 네이티브), Terraform 모듈 |
| **배포** | 통합 GitOps | Argo CD (멀티 클러스터) |
| **시크릿** | 통합 시크릿 관리 | External Secrets Operator |
| **관측** | 통합 메트릭/로그 | OpenTelemetry + Grafana |

## Platform as a Product

플랫폼 팀은 내부 개발자를 "고객"으로 보고, 플랫폼을 "제품"으로 운영합니다.

- **사용자 피드백** — 정기적으로 개발자 만족도 조사
- **SLO** — 플랫폼 자체의 가용성/응답 시간 목표 설정
- **로드맵** — 기능 우선순위를 사용자 요구 기반으로 결정
- **문서화** — 셀프서비스 가이드, API 문서, 트러블슈팅 가이드

## 자주 하는 실수

- **개발자 피드백 없이 플랫폼을 구축** — 아무도 사용하지 않는 내부 도구가 됩니다. 초기부터 개발자를 사용자로 참여시키고 피드백 루프를 만드세요.
- **Golden Path를 강제하여 모든 예외를 차단** — 유연성이 없으면 개발자가 우회합니다. 가드레일(금지 사항)과 Golden Path(권장 경로)를 구분하세요.
- **플랫폼 팀이 모든 인프라 요청을 직접 처리** — 티켓 큐가 병목이 됩니다. 셀프서비스 자동화가 플랫폼 엔지니어링의 핵심입니다.

## 체크리스트

- [ ] 개발자가 인프라 팀 티켓 없이 환경을 셀프서비스로 생성할 수 있는가?
- [ ] 플랫폼 자체의 SLO(가용성, 배포 파이프라인 성공률)가 정의되어 있는가?
- [ ] 정기적인 개발자 만족도 조사와 피드백 반영 프로세스가 있는가?

## 참고하기

### 표준 및 커뮤니티

- [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/)
- [Backstage 문서](https://backstage.io/docs/landing-page/doc-landing-page/)
- [Crossplane 문서](https://docs.crossplane.io/latest/)
- [Humanitec Platform Orchestrator](https://humanitec.com/)
- [Team Topologies — Platform Teams](https://teamtopologies.com/)
