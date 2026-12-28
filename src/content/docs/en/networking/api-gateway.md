---
title: "API Gateway"
description: "Compares the role of API Gateway, authentication integration, and deployment strategies across vendors."
---

> Last reviewed: December 2026

## Overview

When exposing backend services externally as APIs, implementing authentication, rate limiting, request transformation, and monitoring separately for every service creates duplication. **API Gateway** acts as a front door that handles these common concerns in one place.

Like an on-premises reverse proxy (Nginx, HAProxy), it forwards requests. Managed gateways provide monitoring, and Azure API Management and Apigee also provide developer portals.

### Key Features

- **Authentication/authorization** — Access control via OAuth, JWT, and IAM
- **Rate limiting (throttling)** — Protects the backend by limiting requests per second
- **Request/response transformation** — Adding headers, body mapping, protocol conversion
- **Caching** — Caches responses for repeated requests
- **Monitoring** — Automatically collects request counts, latency, error rates
- **Developer portal** — Auto-generated API documentation, key issuance

### Authentication/Authorization Integration

An API gateway can validate JWTs through a policy or integrate with an external identity provider or custom authorizer.

| Vendor | Authentication service | Notes |
| --- | --- | --- |
| AWS | Cognito | User pools + social login. Native integration with API Gateway |
| AWS | Lambda Authorizer | Implement custom authentication logic in Lambda |
| Azure | Entra ID (formerly Azure AD) | OAuth 2.0 / OpenID Connect |
| Azure | APIM policies (`validate-azure-ad-token`, `validate-jwt`) | Use the dedicated policy for Microsoft Entra tokens and the generic policy for JWTs from other identity providers |
| Google Cloud | Firebase Auth / Identity Platform | Social login, multi-factor authentication |
| Google Cloud | Service Account + IAM | Service-to-service authentication |
| OCI | OCI IAM / Identity Domains | OAuth 2.0, JWT validation |

### Additional Features

| Feature | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **Usage plans/quotas** | Usage Plans + API Keys | Subscription + Quota Policy | Apigee Quota Policy | Usage Plans + Entitlements |
| **Request validation** | Request Validator (model schema) | APIM Policy (validate-content) | Apigee OAS Validation | Request Validation Policy |
| **Custom domain** | Custom Domain + ACM certificate | Custom Domain + certificate | Apigee environment group hostname + TLS | Custom Domain + TLS certificate |
| **WebSocket** | WebSocket API | WebSocket passthrough (except Consumption) | Apigee WebSocket passthrough | OCI Load Balancer (separate service) |
| **GraphQL** | AppSync GraphQL API | GraphQL API | Apigee GraphQL policy | Routing to a GraphQL backend |

## Product Comparison

| Vendor | Product | Notes |
| --- | --- | --- |
| AWS | API Gateway (REST/HTTP/WebSocket) | Lambda integration. REST API proxy integrations support response streaming |
| AWS | AppSync | AppSync GraphQL and AppSync Events (Pub/Sub). Supports real-time subscriptions |
| AWS | Amazon Bedrock Gateway | Gated preview for select customers. Controls model access and spending limits. |
| Azure | API Management (APIM) | Developer portal. Self-hosted gateway in classic Developer and Premium. Separate Azure AI Gateway (GA) governs AI models and MCP tools |
| Google Cloud | Apigee | Analytics and monetization. LLM API proxies in Apigee X (GA) |
| Google Cloud | API Gateway | Integrates with Cloud Run services and functions. Model routing in public preview (for pre-deployed Model Garden models) |
| OCI | OCI API Gateway | OCI Functions integration. Supports authentication, rate limiting, request transformation |

## Key Differences

**AWS API Gateway** — Integrates with Lambda to expose serverless backends. It offers REST APIs, HTTP APIs, and WebSocket APIs. HTTP APIs can reduce costs. REST APIs support additional features such as caching, AWS WAF, usage plans, and request validation.

Amazon Bedrock Gateway and smart routing entered gated preview for select customers on December 1, 2026. Bedrock Gateway authenticates requests through an IdP such as Okta or Microsoft Entra ID, or through AWS IAM. It controls model access per user or group and enforces daily, weekly, or monthly dollar spending limits. It connects to Bedrock models and supported external providers, with configurable fallback models for when a model is unavailable.

Invocations are logged to Amazon S3. Amazon CloudWatch and OpenTelemetry provide observability, and AWS CloudTrail audits spending limit changes. Smart routing selects a model for each request, and shadow mode lets you inspect those choices before switching. Bedrock Gateway governs access, spending limits, and auditing for model inference requests, while AgentCore Gateway provides an entry point for agents to invoke tools, MCP tools, and other agents.

**Azure API Management** — A full-featured platform with a built-in developer portal, API versioning, and policy engine. A single service handles REST, WebSocket, and GraphQL. On-premises and cloud APIs can be unified under a single gateway. The standalone Azure AI Gateway service (GA) provides publishing, security, and governance for AI models and MCP tools. All v2 tiers (Basic v2, Standard v2, Premium v2) are now GA with flexible pricing and performance options. Azure AI Gateway’s [monthly free allowance](https://azure.microsoft.com/updates?id=580080) is 10,000 gateway requests per subscription.

Microsoft began moving AI Gateway to the `Microsoft.ApiManagement/aigateways` resource type on October 14, 2026. Migrate existing `AIGateway` SKU resources before January 15, 2027.

The resource type cannot be changed in place. Create a new resource and update the application runtime URL and use a new runtime access key or Entra identity.

When authenticating with a key at the new gateway runtime URL, use the `Authorization: Bearer` header. When authenticating with a key on the earlier resource, use the `api-key` header. Other APIM SKUs are unaffected. [Azure AI Gateway migration guide](https://learn.microsoft.com/azure/ai-gateway/ai-gateway-resource)

**Google Cloud Apigee** — An API management platform with usage analytics, monetization, and partner management. Natural-language API specification generation with Gemini Code Assist is generally available. Apigee X LLM API proxies (GA) apply security, quota, and analytics policies to model traffic. API Hub supports registration with A2A agent cards in public preview. API Hub can collect API metadata from third-party gateways through plugins. Google Cloud offers the use of a regional external or regional internal Application Load Balancer as an [Agent Gateway](https://docs.cloud.google.com/load-balancing/docs/agent-gateway) in Preview. Core gateway resources must be in the same project and supported region. The Apigee [DecisionCallout policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decision-callout-policy) (Preview, December 2026) evaluates request and response text with the Gemini platform Decisions API, and you can use the results in routing and guardrail conditions. During Preview, it supports only the global endpoint. Apigee can deploy [multiple MCP servers on one hostname](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/multiple-mcp-servers) at different basepaths, while Apigee hybrid supports only one per hostname.

**OCI API Gateway** — Integrates natively with OCI Functions and supports policies for authentication (JWT validation), rate limiting, and request transformation. The OAuth 2.0 login backend handles the identity provider's OpenID Connect callback.

## API Deployment Stages and Version Management

Since an API becomes hard to change once deployed to production, staged deployment (dev→staging→production) and version management are important.

| Feature | AWS API Gateway | Azure APIM | Google Cloud Apigee | OCI API Gateway |
| --- | --- | --- | --- | --- |
| **Stage/environment** | Stages (dev, staging, prod) | Separate APIM instances (e.g., test, prod) | Environments (test, prod) | Deployments |
| **Canary deployment** | REST API Canary Deployment (weighted) | Backend pool weighting | TargetServer weighting | Request-based backend selection |
| **Version management** | Separate paths (e.g., /v1, /v2) | API Revision + Version | Proxy revision + separate base path | Path prefixes per deployment |
| **Rollback** | Switch to a previous deployment | Set a previous revision as current | Redeploy a previous proxy revision | Update the deployment with its previous specification |

## Progressive Deployment Strategies

:::note
Once an API is exposed publicly, **maintaining backward compatibility** is essential. Don't delete or change the response format of an endpoint with existing consumers — instead, manage it by adding a new version (`/v2`).
:::

| Strategy | Description | Vendor implementation |
| --- | --- | --- |
| **Canary** | Send a small share of traffic to the new version, monitor, then expand | AWS: REST API Canary Deployment (stage weighting), Azure APIM: backend pool weighting, Apigee: TargetServer weighting |
| **Blue/Green** | Run two environments in parallel and switch traffic. Return to the previous environment if needed | AWS: switch the deployment mapped to the stage, Azure APIM: backend pools, Apigee: retain and redeploy the previous proxy revision |
| **Version separation** | Coexist as separate `/v1`, `/v2` endpoints | Supported by every vendor. New version added without affecting existing consumers |

:::caution
Amazon API Gateway REST API canaries send a share of traffic to a new API deployment. To roll out backend code independently, you can use Lambda alias weights, load balancer target group weights, or a service mesh.
:::

## OpenAPI (Swagger) Integration

Teams that defined API specs with Swagger on-premises can maintain the same workflow in the cloud.

- **Import**: Configure APIs from OpenAPI specs in AWS API Gateway, Azure APIM, and Apigee. Apigee also [validates OpenAPI 3.1 specs](https://docs.cloud.google.com/apigee/docs/release/release-notes) when you upload an API proxy or shared flow, and rejects the upload by default if there are errors or warnings (December 2026, except for organizations in `northamerica-northeast1`). Google Cloud API Gateway supports OpenAPI 2.0, 3.0.x, and 3.1.x. OCI API Gateway uses an OpenAPI 2.0 or 3.0 spec to populate parts of the deployment specification.
- **Export**: Extract the OpenAPI spec from the API Gateway for documentation
- **IaC integration**: Define the OpenAPI spec inline in CloudFormation/Terraform to manage the API configuration as code
- **Developer portal**: Azure APIM and Apigee automatically generate interactive API documentation from the OpenAPI spec

## API Testing Tools

| Tool | Role | Relationship with API Gateway |
| --- | --- | --- |
| Postman | Manual API testing, collection management, environment variables | Manage per-stage URLs as environments, auto-refresh auth tokens |
| Swagger UI | Interactive documentation based on the OpenAPI spec | Auto-generated from the spec exported by API Gateway |
| Vendor console testing | AWS REST API console Test tab, Azure APIM portal Test tab | AWS REST API methods can be tested before deployment. APIM sends requests to the gateway. Call a revision URL to test it before making it current |
| curl / httpie | Fast CLI-based testing | Smoke testing in a CI/CD pipeline |

Use Postman environment variables to switch dev/staging/prod URLs and manage API authentication settings such as OAuth tokens or IAM SigV4 signatures.

## Common Mistakes

- **Overlooking the differences between REST and HTTP APIs** — Use AWS REST APIs when you need caching, WAF, usage plans, or request validation. Compare pricing if HTTP API meets the requirements.
- **Changing an existing response format without API versioning** — Existing consumers (clients) break immediately. Add a new version (`/v2`) and keep the existing version running.
- **Confusing API and backend canary scopes** — To control API and backend code rollouts independently, you can use Lambda alias weights or load balancer target group weights.

## Checklist

- [ ] Is authentication/authorization (such as JWT or IAM) applied to every endpoint?
- [ ] Is rate limiting (throttling) configured to prevent backend overload?
- [ ] Is the OpenAPI spec synced with IaC so the API configuration is managed as code?

## Related Documents

- [Load Balancer](../../networking/load-balancer/) — L4/L7 traffic distribution and division of roles with the API entry point
- [Serverless](../../compute/serverless/) — Connecting functions and containers as API backends
- [Message Queues and Event Streaming](../../database/messaging/) — Offloading to asynchronous processing
- [Zero Trust](../../security/zero-trust/) — API access control and identity-based verification
- [Secrets Management](../../security/secrets/) — API key and token lifecycle

## References

### AWS

- [Amazon API Gateway Documentation](https://docs.aws.amazon.com/ko_kr/apigateway/)
- [API Gateway Authentication/Authorization](https://docs.aws.amazon.com/ko_kr/apigateway/latest/developerguide/apigateway-control-access-to-api.html)
- [Amazon Cognito Documentation](https://docs.aws.amazon.com/ko_kr/cognito/)
- [AWS AppSync Documentation](https://docs.aws.amazon.com/ko_kr/appsync/)

### Azure

- [Azure API Management Documentation](https://learn.microsoft.com/ko-kr/azure/api-management/)
- [APIM Authentication Policies](https://learn.microsoft.com/ko-kr/azure/api-management/authentication-authorization-overview)
- [Microsoft Entra ID Documentation](https://learn.microsoft.com/ko-kr/entra/identity/)

### Google Cloud

- [Apigee Documentation](https://cloud.google.com/apigee/docs)
- [API Gateway Documentation](https://cloud.google.com/api-gateway/docs)
- [Firebase Authentication Documentation](https://firebase.google.com/docs/auth)
- [Identity Platform Documentation](https://cloud.google.com/identity-platform/docs)

### OCI

- [OCI API Gateway Documentation](https://docs.oracle.com/en-us/iaas/Content/APIGateway/home.htm)
