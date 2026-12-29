---
title: "コードで管理するインフラ（IaC）"
description: "IaCの概念、ベンダーネイティブ/マルチクラウドツールの比較、Terraformの状態管理とモジュール設計を扱います。"
---

> 文書基準: 2026年12月

## 概要

コンソールで直接変更すると、同じ環境の再現や変更意図の追跡が難しくなります。CLIスクリプトを安全に再実行するには、現在の状態の確認と繰り返し実行への対応を設計します。

**IaC**（Infrastructure as Code）は、インフラの望ましい状態をコードとして定義し、バージョン管理、コードレビュー、自動デプロイ、変更追跡を可能にします。オンプレミスでサーバー設定を文書で管理していたものを、実行可能なコードに置き換えるということです。

| 方式 | 問題 | IaCで解決 |
| --- | --- | --- |
| コンソール操作 | 手順の再現と変更意図の追跡が難しい | 実行可能な構成をバージョン管理 |
| CLIスクリプト | 状態確認と冪等性を別途実装する必要がある | 宣言型ツールが現在の構成と目標構成の差分から変更を計画 |
| 手動ドキュメント | 文書と実際のリソースが乖離することがある | 目標状態をコードで定義 |

### 命令型 vs 宣言型

- **命令型**（Imperative） — 「これを作れ、あれを削除しろ」と順序どおりに実行。CLIスクリプト。
- **宣言型** （Declarative）— 目標状態を定義します。ツールが実際の状態と比較し、必要な変更を計画します。

## 製品比較

### ベンダーネイティブIaC

| ベンダー | 製品 | 言語/形式 | 備考 |
| --- | --- | --- | --- |
| AWS | CloudFormation | YAML、JSON | AWS専用。スタック単位で管理 |
| AWS | AWS CDK（Cloud Development Kit） | TypeScript、JavaScript、Python、Java、Go、C# | コードから CloudFormation テンプレートを生成 |
| Azure | Bicep | Bicep DSL | ARM Templateの簡潔な代替 |
| Azure | ARM Templates | JSON | Azure Resource Manager の宣言型テンプレート |
| Google Cloud | Infrastructure Manager / Config Connector | HCL（Terraform） / K8s YAML | マネージドTerraform（サポート終了したDeployment Managerの後継）およびK8sベース管理 |
| OCI | OCI Resource Manager | HCL（Terraform） | Terraformベース。OCIネイティブの管理型サービス |

### マルチクラウドIaC

| 製品 | 言語 | 備考 |
| --- | --- | --- |
| Terraform / OpenTofu | HCL（HashiCorp Configuration Language） | プロバイダーで複数のクラウドを管理。安定版系列は Terraform 1.17 / OpenTofu 1.13 |
| Pulumi | TypeScript、JavaScript、Python、Go、.NET、Java、YAML | 汎用言語と YAML に対応。Pulumi Agents に組み込みエージェント Neo を提供 |
| Crossplane | Kubernetes YAML | Kubernetes API を拡張し、クラウドリソースと合成 API を管理 |

### 統合リソース管理API

IaC ツールはベンダーの管理 API を使ってリソースを参照・変更します。対応するリソース型には共通インターフェースを利用できます。

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | Cloud Control API | 対応する AWS・サードパーティーのリソース型に共通 CRUD-L を提供。Terraform AWSCC プロバイダーが使用 |
| Azure | Azure Resource Manager（ARM）REST API | Azure のリソース管理レイヤー。AzAPI Terraform プロバイダーから直接呼び出し |
| Google Cloud | Infrastructure Manager API / Kubernetes API | マネージド Terraform の実行、または Config Connector による Kubernetes リソースの調整 |
| OCI | OCI Resource Manager API | Terraform State管理＋リソースプロビジョニングAPI |

Terraform で AWSCC プロバイダーを使う場合は、そのリソース型が Cloud Control API に対応しているか確認してください。

## 主な違い

**AWS CloudFormation / CDK** — CDK は条件分岐、反復、抽象化などの言語機能を用いて CloudFormation テンプレートを生成します。2026年3月に一般提供された CDK Mixins で再利用可能な構成を合成できます。CDK v2 の Construct Library と CLI は別パッケージです。CloudFormation の[スタックエイリアス](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html)（2026年12月）を使うと、スタックやリソースを作り直さずに、既存のスタックへ新しい名前を1つ付けられます。元の名前も引き続き使えますが、スタックの作成と StackSets の操作ではエイリアスを使えません。

**Azure Bicep** — ARM Templateの複雑なJSONを簡潔なDSLに置き換えます。VS Code拡張機能によりオートコンプリートと検証を提供します。

**Terraform** — プロバイダーを使用し、HCL で AWS、Azure、Google Cloud などのリソースを管理します。構成と実リソースの対応関係を状態に保存します。

**OpenTofu** — Terraform の MPL-2.0 オープンソースフォークで、CNCF Sandbox プロジェクトです。状態の暗号化と変数の早期評価に対応します。移行前にモジュールとプロバイダーの互換性を確認してください。

**OCI Resource Manager** — Terraformベースの管理型IaCサービスで、状態ファイル管理とリソースプロビジョニングをOCIコンソールで統合運用できます。

## Terraformの状態管理

Terraform は構成したバックエンドに状態を保存します。既定のローカルバックエンドのファイル名は `terraform.tfstate` です。状態には以下の役割があります。

- **リソースマッピング** — コードのリソースと実際のクラウドリソースIDを紐付け
- **依存関係のメタデータ** — 構成からリソースを削除した後も、削除順序の判断に使用
- **属性キャッシュ** — 取得したリソース属性を状態に保存。既定の `plan` は実リソースから属性を再取得

### ローカル vs リモートバックエンド

:::caution
`terraform.tfstate`ファイルには、リソースID、IPなどが含まれており、シークレットが**平文で保存**される可能性があります。ローカルに保存せず、必ず**リモートバックエンドを使用**し、状態ファイルへのアクセス権限を最小化してください。
:::

| 方式 | 長所 | 短所 |
| --- | --- | --- |
| **ローカル状態** | 設定が簡単 | 共有と復旧は別途管理。シークレットが平文で保存される場合がある |
| **リモートバックエンド** | 状態の共有。ロック、暗号化、バージョン管理はバックエンドと設定による | 初期設定が必要 |

### リモートバックエンドのオプション

| バックエンド | ユースケース |
| --- | --- |
| **Amazon S3** | 状態を保存し、`use_lockfile` でロック。DynamoDB ベースのロックは非推奨 |
| **Azure Storage** | Azure環境。Blob Storage + Leaseベースのロック |
| **GCS** | Google Cloud環境。オブジェクトバージョン管理で履歴追跡 |
| **OCI Resource Manager** | OCI で Terraform の状態とジョブ実行を管理するサービス |
| **HCP Terraform** | マルチクラウド。UI、ポリシー、チーム管理を統合 |

## モジュール設計のベストプラクティス

Terraformモジュールは再利用可能なインフラ単位です。

### 階層構造

```text
environments/
├── dev/
│   └── main.tf       # モジュール呼び出し
├── staging/
│   └── main.tf
└── prod/
    └── main.tf

modules/
├── vpc/              # 汎用VPCモジュール
├── eks-cluster/      # EKSクラスタモジュール
└── rds-instance/     # RDSモジュール
```

### ベストプラクティス

- **小さく分割する** — 1つのモジュールが多くのリソースを管理しすぎると再利用が難しくなる
- **入力変数で柔軟性を確保** — ハードコーディングを避け、`variables.tf`で公開する
- **出力（outputs）で依存関係を明示** — 他のモジュールが参照できるように
- **バージョン固定** — Gitタグまたは Terraform Registry のバージョンで固定
- **デフォルト値は慎重に** — プロダクションに不適切なデフォルト値（例: `deletion_protection = false`）は避ける

## ドリフト（Drift）管理

IaCの外部でリソースが手動変更されると、コードと実際の状態が不一致になります（ドリフト）。

| ベンダー | ドリフト検知ツール |
| --- | --- |
| AWS | CloudFormation Drift Detection とドリフト対応変更セット、AWS Config Rules |
| Azure | Azure Policy によるコンプライアンス評価 |
| Google Cloud | Config Connector（対応リソースの状態を宣言と調整） |
| OCI | Resource Manager Drift Detection |
| Terraform | `terraform plan`（現在の状態とコードを比較） |

IaC パイプラインを標準の変更経路とし、IAM 権限と組織ポリシーで直接変更できる範囲を制限します。IaC コード自体のセキュリティ検証（Checkov、tfsec など）は [DevSecOps](../../devops/devsecops/) を参照してください。

## よくある間違い

- **コンソールを直接修正してdriftを放置** — コンソールでリソースを手動変更すると、コードと実際の状態が不一致（drift）になります。これを放置すると、次の`apply`時に予期しない変更が発生します。
- **状態ファイルのローカル保存** — チームで作業する場合は、状態の共有と復旧のためにリモートバックエンドを使用します。
- **モジュール化せずコピー＆ペースト** — 同一のコードを複数の環境にコピーすると、変更のたびにすべての箇所を手動で修正する必要があり、不整合が発生します。
- **Azure でユーザーアカウントを使って IaC を実行** — ユーザー ID には Azure CLI などの管理ツールで MFA 要件が適用されます。無人の CI/CD には、マネージド ID またはワークロード ID フェデレーションを構成したサービスプリンシパルを使用してください。詳細は [IAM — Azure MFA 義務化](../../security/iam/) を参照してください。

## チェックリスト

- [ ] リモート状態ストア（Amazon S3、Azure Storage、GCS など）を使用しているか
- [ ] drift検知を定期的に実施しているか（`terraform plan`、Config Rulesなど）
- [ ] 共通インフラをモジュールとして分離し再利用しているか
- [ ] `plan`の結果をコードレビューで確認するプロセスがあるか

## 関連ドキュメント

- [CI/CD](../../devops/cicd/)
- [クラウド管理ツール（コンソール、CLI、SDK）](../../about-cloud/console-cli-sdk/)

## 参考資料

### AWS

- [AWS CloudFormationドキュメント](https://docs.aws.amazon.com/ko_kr/cloudformation/)
- [AWS CDKドキュメント](https://docs.aws.amazon.com/ko_kr/cdk/)

### Azure

- [Bicepドキュメント](https://learn.microsoft.com/ko-kr/azure/azure-resource-manager/bicep/)
- [ARM Templatesドキュメント](https://learn.microsoft.com/ko-kr/azure/azure-resource-manager/templates/)

### Google Cloud

- [Config Connectorドキュメント](https://docs.cloud.google.com/config-connector/docs)

### OCI

- [OCI Resource Managerドキュメント](https://docs.oracle.com/en-us/iaas/Content/ResourceManager/home.htm)
- [OCI Terraform Provider](https://registry.terraform.io/providers/oracle/oci/latest/docs)

### マルチクラウド

- [Terraformドキュメント](https://developer.hashicorp.com/terraform/docs)
- [OpenTofuドキュメント](https://opentofu.org/docs/)
- [Pulumiドキュメント](https://www.pulumi.com/docs/)
