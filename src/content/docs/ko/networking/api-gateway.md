---
title: "API Gateway"
description: "API Gateway의 역할, 인증 연동, 배포 전략을 벤더별로 비교합니다."
---

> 문서 기준: 2026년 12월

## 개요

백엔드 서비스를 외부에 API로 노출할 때, 인증, 속도 제한, 요청 변환, 모니터링 등을 각 서비스마다 구현하면 중복이 발생합니다. **API Gateway**는 이러한 공통 관심사를 한 곳에서 처리하는 진입점(Front Door) 역할을 합니다.

온프레미스 리버스 프록시(Nginx, HAProxy)와 유사하게 요청을 전달합니다. 관리형 게이트웨이는 모니터링을 제공하며, Azure API Management와 Apigee는 개발자 포털도 제공합니다.

### 주요 기능

- **인증/인가** — OAuth, JWT, IAM 기반 접근 제어
- **속도 제한** (Throttling) — 초당 요청 수 제한으로 백엔드 보호
- **요청/응답 변환** — 헤더 추가, 본문 매핑, 프로토콜 변환
- **캐싱** — 반복 요청에 대한 응답 캐싱
- **모니터링** — 요청 수, 지연 시간, 에러율 자동 수집
- **개발자 포털** — API 문서 자동 생성, 키 발급

### 인증/인가 연동

API Gateway는 정책으로 JWT를 직접 검증하거나 외부 ID 공급자 또는 커스텀 인가 로직과 연동할 수 있습니다.

| 벤더 | 인증 서비스 | 비고 |
| --- | --- | --- |
| AWS | Cognito | 사용자 풀 + 소셜 로그인. API Gateway와 네이티브 연동 |
| AWS | Lambda Authorizer | 커스텀 인증 로직을 Lambda로 구현 |
| Azure | Entra ID (구 Azure AD) | OAuth 2.0 / OpenID Connect |
| Azure | APIM 정책 (`validate-azure-ad-token`, `validate-jwt`) | Microsoft Entra 토큰은 전용 정책으로, 다른 ID 공급자의 JWT는 범용 정책으로 검증 |
| Google Cloud | Firebase Auth / Identity Platform | 소셜 로그인, 멀티팩터 인증 |
| Google Cloud | Service Account + IAM | 서비스 간 인증 |
| OCI | OCI IAM / Identity Domains | OAuth 2.0, JWT 검증 |

### 추가 기능

| 기능 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **사용량 계획/쿼터** | Usage Plans + API Keys | Subscription + Quota Policy | Apigee Quota Policy | Usage Plans + Entitlements |
| **요청 검증** | Request Validator (모델 스키마) | APIM Policy (validate-content) | Apigee OAS Validation | Request Validation Policy |
| **커스텀 도메인** | Custom Domain + ACM 인증서 | Custom Domain + 인증서 | Apigee 환경 그룹 호스트 이름 + TLS | Custom Domain + TLS 인증서 |
| **WebSocket** | WebSocket API | WebSocket 패스스루(Consumption 제외) | Apigee WebSocket 패스스루 | OCI Load Balancer (별도 서비스) |
| **GraphQL** | AppSync GraphQL API | GraphQL API | Apigee GraphQL 정책 | GraphQL 백엔드로 라우팅 |

## 제품 비교

| 벤더 | 제품 | 비고 |
| --- | --- | --- |
| AWS | API Gateway (REST/HTTP/WebSocket) | Lambda 연동. REST API의 프록시 통합은 응답 스트리밍 지원 |
| AWS | AppSync | AppSync GraphQL 및 AppSync Events(Pub/Sub). 실시간 구독 지원 |
| AWS | Amazon Bedrock Gateway | 선택 고객 대상 gated preview. 모델 접근과 지출 한도를 관리합니다. |
| Azure | API Management (APIM) | 개발자 포털. Developer·Premium 클래식에 자체 호스팅 게이트웨이. 별도 Azure AI Gateway(GA)는 AI 모델과 MCP 도구 관리 |
| Google Cloud | Apigee | 분석·수익화. Apigee X의 LLM API 프록시(GA) |
| Google Cloud | API Gateway | Cloud Run 서비스·함수 연동. 모델 라우팅 공개 프리뷰(사전 배포된 Model Garden 모델 대상) |
| OCI | OCI API Gateway | OCI Functions 연동. 인증, 속도 제한, 요청 변환 지원 |

## 핵심 차이점

**AWS API Gateway** — Lambda와 통합해 서버리스 백엔드를 API로 노출합니다. REST API, HTTP API, WebSocket API를 제공합니다. HTTP API는 비용을 줄일 수 있으며, REST API는 캐싱·AWS WAF·사용량 계획·요청 검증 등 추가 기능을 지원합니다.

Amazon Bedrock Gateway와 smart routing은 2026년 12월 1일부터 선택 고객에게 gated preview로 제공됩니다. Bedrock Gateway는 Okta·Microsoft Entra ID 같은 IdP 또는 AWS IAM으로 요청을 인증하고, 사용자·그룹별 모델 접근과 일·주·월 단위 달러 지출 한도를 적용합니다. Bedrock 모델과 지원되는 외부 제공자 모델에 연결하고, 모델을 사용할 수 없을 때 호출할 폴백 모델을 설정할 수 있습니다.

호출은 Amazon S3에 기록되며, Amazon CloudWatch와 OpenTelemetry로 관측하고 AWS CloudTrail로 지출 한도 변경을 감사할 수 있습니다. Smart routing은 요청에 맞는 모델을 선택하며, 전환 전에 섀도 모드로 선택 결과를 확인할 수 있습니다. Bedrock Gateway는 모델 추론 요청의 접근·한도·감사를 관리하며, AgentCore Gateway는 에이전트가 도구·MCP 도구·다른 에이전트를 호출하는 진입점을 제공합니다.

**Azure API Management** — 개발자 포털, API 버전 관리, 정책 엔진이 내장된 풀 기능 플랫폼입니다. 단일 서비스에서 REST, WebSocket, GraphQL을 모두 처리합니다. 온프레미스 API와 클라우드 API를 하나의 게이트웨이로 통합할 수 있습니다. 별도 Azure AI Gateway(GA)는 AI 모델과 MCP 도구를 위한 게시·보안·거버넌스 기능을 제공합니다. v2 티어(Basic v2, Standard v2, Premium v2)가 모두 GA되어 유연한 가격/성능 선택이 가능합니다. Azure AI Gateway의 [무료 한도](https://azure.microsoft.com/updates?id=580080)는 구독당 월 10,000건의 게이트웨이 요청입니다.

Microsoft는 2026년 10월 14일부터 AI Gateway 리소스 유형을 `Microsoft.ApiManagement/aigateways`로 전환하고 있습니다. 기존 `AIGateway` SKU 리소스는 2027년 1월 15일 전에 마이그레이션해야 합니다.

기존 리소스는 리소스 유형을 제자리에서 바꿀 수 없으므로 새 리소스를 만들고 애플리케이션의 런타임 URL을 갱신하고 새 런타임 액세스 키 또는 Entra ID를 사용해야 합니다.

새 게이트웨이의 런타임 URL에 키로 연결할 때는 `Authorization: Bearer` 헤더를 사용합니다. 이전 리소스에 키로 연결할 때는 `api-key` 헤더를 사용합니다. 이 변경은 APIM의 다른 SKU에는 적용되지 않습니다. [Azure AI Gateway 마이그레이션 가이드](https://learn.microsoft.com/azure/ai-gateway/ai-gateway-resource)

**Google Cloud Apigee** — 사용량 분석, 수익화(monetization), 파트너 관리 기능을 제공하는 API 관리 플랫폼입니다. Gemini Code Assist로 자연어 기반 API 스펙을 생성하는 기능은 GA입니다. Apigee X의 LLM API 프록시(GA)는 모델 트래픽에 보안·쿼터·분석 정책을 적용합니다. API Hub는 A2A 에이전트 카드 등록을 공개 프리뷰로 지원합니다. API Hub는 플러그인을 통해 타사 게이트웨이의 API 메타데이터를 수집할 수 있습니다. Google Cloud는 리전 외부 또는 리전 내부 Application Load Balancer를 [Agent Gateway](https://docs.cloud.google.com/load-balancing/docs/agent-gateway)로 쓰는 구성을 Preview로 제공합니다. 핵심 게이트웨이 리소스는 동일한 프로젝트와 지원 리전에 배치해야 합니다. Apigee의 [DecisionCallout 정책](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decision-callout-policy)(Preview, 2026년 12월)은 요청·응답 텍스트를 Gemini platform Decisions API로 판정하고, 그 결과를 라우팅과 가드레일 조건에 쓸 수 있게 합니다. Preview에서는 global 엔드포인트만 지원합니다. Apigee에서는 [한 호스트 이름에 여러 MCP 서버](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/multiple-mcp-servers)를 서로 다른 기본 경로로 배포할 수 있고, Apigee hybrid는 호스트 이름당 하나만 지원합니다.

**OCI API Gateway** — OCI Functions와 네이티브 연동되며, 인증(JWT 검증), 속도 제한, 요청 변환을 정책 기반으로 설정할 수 있습니다. OAuth 2.0 로그인 백엔드는 ID 공급자의 OpenID Connect 콜백을 처리합니다.

## API 배포 단계와 버전 관리

API는 프로덕션에 배포되면 변경이 어렵기 때문에, 개발→스테이징→프로덕션의 단계적 배포와 버전 관리가 중요합니다.

| 기능 | AWS API Gateway | Azure APIM | Google Cloud Apigee | OCI API Gateway |
| --- | --- | --- | --- | --- |
| **Stage/Environment** | Stages (dev, staging, prod) | 별도 APIM 인스턴스 (예: test, prod) | Environments (test, prod) | Deployments |
| **Canary 배포** | REST API Canary Deployment (가중치) | 백엔드 풀 가중치 | TargetServer 가중치 | 요청 조건에 따른 백엔드 선택 |
| **버전 관리** | 별도 경로 (예: /v1, /v2) | API Revision + Version | 프록시 Revision + 별도 Base Path | Deployment별 경로 접두사 |
| **롤백** | 이전 Deployment로 전환 | 이전 Revision을 현재로 설정 | 이전 프록시 Revision 재배포 | 이전 명세로 Deployment 갱신 |

## 점진적 배포 전략

:::note
API를 외부에 공개한 뒤에는 **하위 호환성 유지**가 핵심입니다. 기존 소비자가 있는 엔드포인트는 삭제하거나 응답 형식을 바꾸지 말고, 새 버전(`/v2`)을 추가하는 방식으로 관리하세요.
:::

| 전략 | 설명 | 벤더별 구현 |
| --- | --- | --- |
| **Canary** | 새 버전에 소량 트래픽을 보내고 모니터링 후 확대 | AWS: REST API Canary Deployment (Stage 가중치), Azure APIM: 백엔드 풀 가중치, Apigee: TargetServer 가중치 |
| **Blue/Green** | 두 환경을 동시에 운영하고 트래픽을 전환. 문제가 있으면 이전 환경으로 복귀 | AWS: Stage에 매핑한 배포 전환, Azure APIM: 백엔드 풀, Apigee: 이전 프록시 Revision 유지 및 재배포 |
| **버전 분리** | `/v1`, `/v2` 별도 엔드포인트로 공존 | 모든 벤더 지원. 기존 소비자 영향 없이 새 버전 추가 |

:::caution
Amazon API Gateway의 REST API Canary는 새 API 배포로 트래픽 일부를 보냅니다. 백엔드 코드만 독립적으로 점진 배포하려면 Lambda Alias 가중치, 로드밸런서 Target Group 가중치 또는 서비스 메시를 사용할 수 있습니다.
:::

## OpenAPI(Swagger) 연동

온프레미스에서 Swagger로 API 스펙을 정의하던 팀은 클라우드에서도 동일한 워크플로우를 유지할 수 있습니다.

- **Import**: AWS API Gateway, Azure APIM, Apigee에서 OpenAPI 스펙으로 API를 구성합니다. Apigee는 API 프록시나 공유 흐름을 업로드할 때 [OpenAPI 3.1 스펙도 검증](https://docs.cloud.google.com/apigee/docs/release/release-notes)하며, 오류나 경고가 있으면 기본적으로 업로드를 거부합니다(2026년 12월, `northamerica-northeast1` 조직 제외). Google Cloud API Gateway는 OpenAPI 2.0, 3.0.x, 3.1.x를 지원합니다. OCI API Gateway는 OpenAPI 2.0 또는 3.0 스펙으로 배포 명세의 일부를 채웁니다.
- **Export**: API Gateway에서 OpenAPI 스펙을 추출하여 문서화
- **IaC 연동**: CloudFormation/Terraform에서 OpenAPI 스펙을 인라인으로 정의하여 API 구성을 코드로 관리
- **개발자 포털**: Azure APIM, Apigee는 OpenAPI 스펙 기반으로 인터랙티브 API 문서를 자동 생성

## API 테스트 도구

| 도구 | 역할 | API Gateway와의 관계 |
| --- | --- | --- |
| Postman | API 수동 테스트, 컬렉션 관리, 환경 변수 | Stage별 URL을 환경으로 관리, 인증 토큰 자동 갱신 |
| Swagger UI | OpenAPI 스펙 기반 인터랙티브 문서 | API Gateway에서 export한 스펙으로 자동 생성 |
| 벤더 콘솔 테스트 | AWS REST API 콘솔 Test 탭, Azure APIM 포털 Test 탭 | AWS REST API는 배포 전 메서드 테스트 가능. APIM은 게이트웨이로 요청을 보내며, 리비전 URL을 호출해 현재 리비전으로 전환하기 전에 테스트 가능 |
| curl / httpie | CLI 기반 빠른 테스트 | CI/CD 파이프라인에서 스모크 테스트 |

Postman 환경 변수로 dev/staging/prod URL을 전환하고 OAuth 토큰이나 IAM SigV4 서명 등 각 API의 인증 설정을 관리할 수 있습니다.

## 자주 하는 실수

- **REST API와 HTTP API의 기능 차이를 확인하지 않음** — AWS에서 캐싱, WAF, 사용량 계획, 요청 검증 등이 필요하면 REST API를 사용하세요. HTTP API의 기능으로 충분하면 요금을 비교하세요.
- **API 버전 관리 없이 기존 응답 형식을 변경** — 기존 소비자(클라이언트)가 즉시 깨집니다. 새 버전(`/v2`)을 추가하고 기존 버전을 유지하세요.
- **API 배포와 백엔드 코드 배포의 Canary 범위를 혼동** — API 배포와 백엔드 코드 배포를 각각 제어하려면 Lambda Alias 가중치나 로드밸런서 Target Group 가중치를 사용할 수 있습니다.

## 체크리스트

- [ ] 인증/인가(JWT, IAM 등)가 모든 엔드포인트에 적용되어 있는가?
- [ ] 속도 제한(Throttling)이 설정되어 백엔드 과부하를 방지하고 있는가?
- [ ] OpenAPI 스펙이 IaC와 동기화되어 API 구성이 코드로 관리되고 있는가?

## 관련 문서

- [로드밸런서](../../networking/load-balancer/) — L4/L7 트래픽 분배와 API 진입점 역할 분담
- [서버리스](../../compute/serverless/) — API 백엔드로 함수·컨테이너 연결
- [메시지 큐와 이벤트 스트리밍](../../database/messaging/) — 비동기 처리로의 오프로드
- [제로 트러스트](../../security/zero-trust/) — API 접근 통제와 ID 기반 검증
- [시크릿 관리](../../security/secrets/) — API 키·토큰 수명주기

## 참고하기

### AWS

- [Amazon API Gateway 문서](https://docs.aws.amazon.com/ko_kr/apigateway/)
- [API Gateway 인증/인가](https://docs.aws.amazon.com/ko_kr/apigateway/latest/developerguide/apigateway-control-access-to-api.html)
- [Amazon Cognito 문서](https://docs.aws.amazon.com/ko_kr/cognito/)
- [AWS AppSync 문서](https://docs.aws.amazon.com/ko_kr/appsync/)

### Azure

- [Azure API Management 문서](https://learn.microsoft.com/ko-kr/azure/api-management/)
- [APIM 인증 정책](https://learn.microsoft.com/ko-kr/azure/api-management/authentication-authorization-overview)
- [Microsoft Entra ID 문서](https://learn.microsoft.com/ko-kr/entra/identity/)

### Google Cloud

- [Apigee 문서](https://cloud.google.com/apigee/docs)
- [API Gateway 문서](https://cloud.google.com/api-gateway/docs)
- [Firebase Authentication 문서](https://firebase.google.com/docs/auth)
- [Identity Platform 문서](https://cloud.google.com/identity-platform/docs)

### OCI

- [OCI API Gateway 문서](https://docs.oracle.com/en-us/iaas/Content/APIGateway/home.htm)
