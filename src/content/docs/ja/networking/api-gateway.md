---
title: "API Gateway"
description: "API Gatewayの役割、認証連携、デプロイ戦略をベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

バックエンドサービスを外部にAPIとして公開する際、認証、レート制限、リクエスト変換、モニタリングなどをサービスごとに実装すると重複が発生します。**API Gateway**は、こうした共通の関心事を一箇所で処理する入口(Front Door)の役割を果たします。

オンプレミスのリバースプロキシ（Nginx、HAProxy）と同様にリクエストを転送します。マネージドゲートウェイは監視機能を備え、Azure API Management と Apigee は開発者ポータルも提供します。

### 主な機能

- **認証/認可** — OAuth、JWT、IAMベースのアクセス制御
- **レート制限** (Throttling) — 秒間リクエスト数の制限によるバックエンド保護
- **リクエスト/レスポンス変換** — ヘッダー追加、ボディマッピング、プロトコル変換
- **キャッシング** — 繰り返しリクエストへのレスポンスキャッシング
- **モニタリング** — リクエスト数、レイテンシ、エラー率の自動収集
- **開発者ポータル** — APIドキュメントの自動生成、キー発行

### 認証/認可連携

API Gateway はポリシーで JWT を検証したり、外部の ID プロバイダーやカスタム認可ロジックと連携したりできます。

| ベンダー | 認証サービス | 備考 |
| --- | --- | --- |
| AWS | Cognito | ユーザープール + ソーシャルログイン。API Gatewayとネイティブ連携 |
| AWS | Lambda Authorizer | カスタム認証ロジックをLambdaで実装 |
| Azure | Entra ID(旧Azure AD) | OAuth 2.0 / OpenID Connect |
| Azure | APIM ポリシー（`validate-azure-ad-token`、`validate-jwt`） | Microsoft Entra トークンは専用ポリシー、他の ID プロバイダーが発行した JWT は汎用ポリシーで検証 |
| Google Cloud | Firebase Auth / Identity Platform | ソーシャルログイン、多要素認証 |
| Google Cloud | Service Account + IAM | サービス間認証 |
| OCI | OCI IAM / Identity Domains | OAuth 2.0、JWT検証 |

### 追加機能

| 機能 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **使用量プラン／クォータ** | Usage Plans + API Keys | Subscription + Quota Policy | Apigee Quota Policy | Usage Plans + Entitlements |
| **リクエスト検証** | Request Validator(モデルスキーマ) | APIM Policy (validate-content) | Apigee OAS Validation | Request Validation Policy |
| **カスタムドメイン** | Custom Domain + ACM 証明書 | Custom Domain + 証明書 | Apigee 環境グループのホスト名 + TLS | Custom Domain + TLS 証明書 |
| **WebSocket** | WebSocket API | WebSocket パススルー（Consumption を除く） | Apigee WebSocket パススルー | OCI Load Balancer（別サービス） |
| **GraphQL** | AppSync GraphQL API | GraphQL API | Apigee GraphQL ポリシー | GraphQL バックエンドへのルーティング |

## 製品比較

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | API Gateway (REST/HTTP/WebSocket) | Lambda 連携。REST API のプロキシ統合はレスポンスストリーミングに対応 |
| AWS | AppSync | AppSync GraphQL と AppSync Events（Pub/Sub）。リアルタイムサブスクリプションに対応 |
| AWS | Amazon Bedrock Gateway | 一部の顧客を対象とした gated preview。モデルへのアクセスと支出上限を管理します。 |
| Azure | API Management (APIM) | 開発者ポータル。クラシックの Developer と Premium ではセルフホステッドゲートウェイを提供。独立した Azure AI Gateway（GA）は AI モデルと MCP ツールを管理 |
| Google Cloud | Apigee | 分析・収益化。Apigee X の LLM API プロキシ（GA） |
| Google Cloud | API Gateway | Cloud Run のサービス・関数と連携。モデルルーティングはパブリックプレビュー（デプロイ済みの Model Garden モデルが対象） |
| OCI | OCI API Gateway | OCI Functions連携。認証、レート制限、リクエスト変換に対応 |

## 主な違い

**AWS API Gateway** — Lambda と統合してサーバーレスバックエンドを公開します。REST API、HTTP API、WebSocket API を提供します。HTTP API でコストを抑えられます。REST API はキャッシュ、AWS WAF、使用量プラン、リクエスト検証などの追加機能に対応します。

Amazon Bedrock Gateway と smart routing は、2026年12月1日から一部の顧客を対象に gated preview で提供されています。Bedrock Gateway は、Okta や Microsoft Entra ID などの IdP、または AWS IAM でリクエストを認証し、ユーザーやグループごとにモデルへのアクセスと日次・週次・月次のドル建て支出上限を制御します。Bedrock のモデルと対応する外部プロバイダーのモデルに接続でき、モデルが利用できない場合のフォールバックモデルを指定できます。

呼び出しは Amazon S3 に記録され、Amazon CloudWatch と OpenTelemetry で観測し、AWS CloudTrail で支出上限の変更を監査できます。Smart routing はリクエストに応じてモデルを選択し、切り替え前にシャドーモードで選択結果を確認できます。Bedrock Gateway はモデル推論リクエストのアクセス・上限・監査を管理し、AgentCore Gateway はエージェントがツール、MCP ツール、他のエージェントを呼び出すための入口を提供します。

**Azure API Management** — 開発者ポータル、APIバージョン管理、ポリシーエンジンが内蔵されたフル機能プラットフォームです。単一サービスでREST、WebSocket、GraphQLすべてを処理します。オンプレミスAPIとクラウドAPIを1つのゲートウェイに統合できます。独立した Azure AI Gateway サービス（GA）は、AIモデルとMCPツールの公開・セキュリティ・ガバナンス機能を提供します。v2ティア（Basic v2、Standard v2、Premium v2）がすべてGAとなり、柔軟な価格/性能選択が可能です。 Azure AI Gateway の[無料枠](https://azure.microsoft.com/updates?id=580080)は、サブスクリプションごとに月10,000件のゲートウェイリクエストです。

Microsoftは2026年10月14日からAI Gatewayをリソースタイプ `Microsoft.ApiManagement/aigateways` に移行しています。既存の `AIGateway` SKUリソースは2027年1月15日より前に移行してください。

既存リソースの種類は直接変更できません。新しいリソースを作成し、アプリケーションのランタイムURLを更新し、新しいランタイムアクセスキーまたは Entra ID を使用してください。

新しいゲートウェイのランタイム URL にキーで接続する場合は、`Authorization: Bearer` ヘッダーを使用します。旧リソースにキーで接続する場合は、`api-key` ヘッダーを使用します。他のAPIM SKUには影響しません。 [Azure AI Gateway 移行ガイド](https://learn.microsoft.com/azure/ai-gateway/ai-gateway-resource)

**Google Cloud Apigee** — 使用量分析、収益化、パートナー管理を備えた API 管理プラットフォームです。Gemini Code Assist による自然言語での API 仕様生成は GA です。Apigee X の LLM API プロキシ（GA）はモデルのトラフィックにセキュリティ・割り当て・分析ポリシーを適用します。API Hub は A2A エージェントカードによる登録をパブリックプレビューでサポートします。API Hub はプラグインを通じてサードパーティのゲートウェイから API メタデータを収集できます。 Google Cloud では、リージョン外部またはリージョン内部の Application Load Balancer を [Agent Gateway](https://docs.cloud.google.com/load-balancing/docs/agent-gateway) として使う構成を Preview で提供しています。ゲートウェイの主要リソースは、同じプロジェクトと対応リージョンに配置する必要があります。Apigee の [DecisionCallout ポリシー](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/decision-callout-policy)（Preview、2026年12月）は、リクエストやレスポンスのテキストを Gemini platform の Decisions API で判定し、その結果をルーティングやガードレールの条件に使えるようにします。Preview では global エンドポイントのみに対応します。Apigee では [1つのホスト名に複数の MCP サーバー](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/multiple-mcp-servers)を異なるベースパスでデプロイでき、Apigee hybrid はホスト名ごとに1つのみ対応します。

**OCI API Gateway** — OCI Functions とネイティブ連携し、認証（JWT 検証）、レート制限、リクエスト変換をポリシーで設定できます。OAuth 2.0 ログインバックエンドは ID プロバイダーからの OpenID Connect コールバックを処理します。

## APIデプロイ段階とバージョン管理

APIは本番にデプロイされると変更が難しいため、開発→ステージング→本番の段階的デプロイとバージョン管理が重要です。

| 機能 | AWS API Gateway | Azure APIM | Google Cloud Apigee | OCI API Gateway |
| --- | --- | --- | --- | --- |
| **Stage/Environment** | Stages（dev、staging、prod） | APIM インスタンスを分離（例: test、prod） | Environments（test、prod） | Deployments |
| **カナリアデプロイ** | REST API Canary Deployment（重み付け） | バックエンドプールの重み付け | TargetServer の重み付け | リクエスト条件に基づくバックエンド選択 |
| **バージョン管理** | パスを分離（例: /v1、/v2） | API Revision + Version | プロキシの Revision + ベースパスの分離 | デプロイごとのパスプレフィックス |
| **ロールバック** | 以前の Deployment に切り替え | 以前の Revision を現在に設定 | 以前のプロキシ Revision を再デプロイ | 以前の仕様で Deployment を更新 |

## 段階的デプロイ戦略

:::note
APIを外部に公開した後は、**後方互換性の維持**が重要です。既存の利用者がいるエンドポイントは削除したり応答形式を変更したりせず、新バージョン(`/v2`)を追加する方式で管理してください。
:::

| 戦略 | 説明 | ベンダー別実装 |
| --- | --- | --- |
| **カナリア** | 新バージョンに少量のトラフィックを送り、監視後に拡大 | AWS: REST API Canary Deployment（Stage の重み付け）、Azure APIM: バックエンドプールの重み付け、Apigee: TargetServer の重み付け |
| **Blue/Green** | 2 つの環境を並行稼働し、トラフィックを切り替え。問題があれば以前の環境に戻す | AWS: Stage にマッピングしたデプロイを切り替え、Azure APIM: バックエンドプール、Apigee: 以前のプロキシ Revision を保持して再デプロイ |
| **バージョン分離** | `/v1`、`/v2`別エンドポイントで共存 | 全ベンダー対応。既存利用者への影響なく新バージョンを追加 |

:::caution
Amazon API Gateway の REST API カナリアは、新しい API デプロイにトラフィックの一部を送ります。バックエンドコードを独立して段階的に展開するには、Lambda エイリアスやロードバランサーのターゲットグループの重み付け、サービスメッシュを利用できます。
:::

## OpenAPI(Swagger)連携

オンプレミスでSwaggerによりAPIスペックを定義していたチームは、クラウドでも同じワークフローを維持できます。

- **Import**: AWS API Gateway、Azure APIM、Apigee では OpenAPI 仕様から API を構成できます。Apigee は API プロキシや共有フローのアップロード時に [OpenAPI 3.1 仕様も検証](https://docs.cloud.google.com/apigee/docs/release/release-notes)し、エラーや警告があれば既定でアップロードを拒否します（2026年12月、`northamerica-northeast1` の組織を除く）。Google Cloud API Gateway は OpenAPI 2.0、3.0.x、3.1.x に対応します。OCI API Gateway は OpenAPI 2.0 または 3.0 の仕様を使ってデプロイメント仕様の一部を設定します。
- **Export**: API GatewayからOpenAPIスペックを抽出してドキュメント化
- **IaC連携**: CloudFormation/TerraformでOpenAPIスペックをインラインで定義し、API構成をコードとして管理
- **開発者ポータル**: Azure APIM、ApigeeはOpenAPIスペックベースでインタラクティブなAPIドキュメントを自動生成

## APIテストツール

| ツール | 役割 | API Gatewayとの関係 |
| --- | --- | --- |
| Postman | API手動テスト、コレクション管理、環境変数 | Stage別URLを環境として管理、認証トークンの自動更新 |
| Swagger UI | OpenAPIスペックベースのインタラクティブドキュメント | API Gatewayからexportしたスペックで自動生成 |
| ベンダーコンソールテスト | AWS REST API コンソールの Test タブ、Azure APIM ポータルの Test タブ | AWS REST API はデプロイ前にメソッドをテスト可能。APIM はゲートウェイにリクエストを送信し、リビジョン URL を呼び出せば現行リビジョンに切り替える前にテスト可能 |
| curl / httpie | CLIベースの迅速なテスト | CI/CDパイプラインでのスモークテスト |

Postman の環境変数で dev/staging/prod の URL を切り替え、OAuth トークンや IAM SigV4 署名など API ごとの認証設定を管理できます。

## よくある間違い

- **REST API と HTTP API の機能差を確認しない** — キャッシュ、WAF、使用量プラン、リクエスト検証などが必要な場合は AWS の REST API を使用します。HTTP API で要件を満たせる場合は料金を比較します。
- **APIバージョン管理なしに既存の応答形式を変更** — 既存の利用者(クライアント)が即座に壊れます。新バージョン(`/v2`)を追加し既存バージョンを維持してください。
- **API デプロイとバックエンドのカナリア範囲を混同する** — API とバックエンドコードの展開を個別に制御するには、Lambda エイリアスやロードバランサーのターゲットグループの重み付けを利用できます。

## チェックリスト

- [ ] 認証/認可（JWT、IAMなど）がすべてのエンドポイントに適用されているか?
- [ ] レート制限(Throttling)が設定されバックエンドの過負荷を防いでいるか?
- [ ] OpenAPIスペックがIaCと同期され、API構成がコードとして管理されているか?

## 関連ドキュメント

- [ロードバランサー](../../networking/load-balancer/) — L4/L7トラフィック分散とAPI入口の役割分担
- [サーバーレス](../../compute/serverless/) — APIバックエンドとして関数・コンテナを接続
- [メッセージキューとイベントストリーミング](../../database/messaging/) — 非同期処理へのオフロード
- [ゼロトラスト](../../security/zero-trust/) — APIアクセス制御とID基盤の検証
- [シークレット管理](../../security/secrets/) — APIキー・トークンのライフサイクル

## 参考資料

### AWS

- [Amazon API Gatewayドキュメント](https://docs.aws.amazon.com/ko_kr/apigateway/)
- [API Gateway認証/認可](https://docs.aws.amazon.com/ko_kr/apigateway/latest/developerguide/apigateway-control-access-to-api.html)
- [Amazon Cognitoドキュメント](https://docs.aws.amazon.com/ko_kr/cognito/)
- [AWS AppSyncドキュメント](https://docs.aws.amazon.com/ko_kr/appsync/)

### Azure

- [Azure API Managementドキュメント](https://learn.microsoft.com/ko-kr/azure/api-management/)
- [APIM認証ポリシー](https://learn.microsoft.com/ko-kr/azure/api-management/authentication-authorization-overview)
- [Microsoft Entra IDドキュメント](https://learn.microsoft.com/ko-kr/entra/identity/)

### Google Cloud

- [Apigeeドキュメント](https://cloud.google.com/apigee/docs)
- [API Gatewayドキュメント](https://cloud.google.com/api-gateway/docs)
- [Firebase Authenticationドキュメント](https://firebase.google.com/docs/auth)
- [Identity Platformドキュメント](https://cloud.google.com/identity-platform/docs)

### OCI

- [OCI API Gatewayドキュメント](https://docs.oracle.com/en-us/iaas/Content/APIGateway/home.htm)
