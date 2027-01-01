---
title: "ランディングゾーン"
description: "マルチアカウントクラウド基盤設定であるランディングゾーンの構成要素、ベンダー別比較、導入順序について説明します。"
---

> 文書基準: 2026年10月

## ランディングゾーンとは

ランディングゾーン（Landing Zone）は、マルチアカウントクラウド環境を安全かつ一貫して運用するための基盤設定です。一般的に次の要素を含みます:

:::note
アカウント/組織の基本概念、請求構造、クォータ管理については[アカウントと組織構造](../../about-cloud/accounts-and-organizations/)を参考にしてください。本ドキュメントは、その上に構築する**実装ガイド**です。
:::

- **ネットワーク**: 標準化されたVPC/VNet構造、ハブ・スポークトポロジー、接続ポリシー
- **セキュリティ**: アカウント間のセキュリティ境界、暗号化ポリシー、脅威検知
- **ロギング**: 中央集約型のログ収集、監査証跡、コンプライアンス証跡
- **ガードレール**: 予防的・検知的ポリシーにより組織全体に一貫したガバナンスを適用

ランディングゾーンを通じて、新しいワークロードアカウントを迅速かつ安全にプロビジョニングでき、組織のセキュリティ・コンプライアンス要件を自動的に適用できます。

:::note
ランディングゾーンは特定の製品一つではなく、アカウント構造、ネットワーク、セキュリティ、ロギング、ポリシーを併せて設計した運用基盤です。
:::

```mermaid
graph TB
    subgraph "ランディングゾーン構成要素"
        A[組織ルート] --> B[セキュリティOU]
        A --> C[共有サービスOU]
        A --> D[ワークロードOU]
        B --> B1[ログアーカイブアカウント]
        B --> B2[セキュリティ監査アカウント]
        C --> C1[ネットワークハブアカウント]
        C --> C2[共有サービスアカウント]
        D --> D1[本番アカウント]
        D --> D2[開発アカウント]
        D --> D3[テストアカウント]
    end
```

## 主要CSPランディングゾーン比較

| 項目 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| サービス名 | [AWS Control Tower](https://aws.amazon.com/controltower/) | [Azure Landing Zone](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/) | [Google Cloud Enterprise Foundations Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations) | [OCI Core Landing Zone](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/oci-core-landing-zone.htm) |
| アカウント構造 | AWS Organizations + OU | Management Group + Subscription。[Azure Service Groups](https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/azure-governance--management--microsoft-ignite-2026/4571751) は既存の階層を維持しながらリソースを論理的にグループ化します。グループの作成と階層・メンバーシップの管理はGAです。 | Organization + Folder + Project | Tenancy + Compartment |
| ガードレール | Controls（予防的/検知的/事前予防的） | Azure Policy | Organization Policy | CIS Benchmarkベースのポリシー |
| ネットワーク構成例 | VPC + Transit Gateway | Hub-Spoke VNet + Azure Firewall | Shared VPC + Cloud Interconnect | Hub-Spoke VCN + DRG |
| IaC提供 | Account Factory Customization (CloudFormation), [Account Factory for Terraform](https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html) (AFT) | [Azure Landing Zones IaC Accelerator](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/implementation-options) (Bicep / Terraform) | Terraformモジュール | Terraformモジュール |
| ログとセキュリティ監視 | AWS CloudTrail + Config | Activity Log + Defender for Cloud | Cloud Audit Logs + Security Command Center | Audit + Cloud Guard |

- **ガードレール** — Azure Baseline Security Mode（当初はAzure StorageとKey Vaultが対象）、Azure Policy Enrollments（Enrollモードのポリシー割り当てに適用）、IPフィルタリング（リクエストのIPアドレスまたはCIDR範囲に基づく）、Custom Policy Versioning（カスタムポリシー定義とイニシアチブが対象）はパブリックプレビューです。
- **ガードレール** — Azure Resource Manager MCPサーバーもパブリックプレビューであり、サーバー経由のリクエストにもAzure Policyが適用されます。

## 設計チェックリスト

ランディングゾーンを設計する際は、次の項目をまず整理します。

- **組織構造** — アカウント、サブスクリプション、プロジェクト、コンパートメントをどのような基準で分けるかを決定します。
- **環境分離** — 本番、開発、テスト、セキュリティ、共有サービスアカウントを分離します。
- **ネットワーク境界** — ハブ・スポーク、インターネット入口点、オンプレミス接続方式を定めます。
- **ID連携** — 社内IdP、SSO、MFA、管理者権限付与方式を標準化します。
- **ロギングと監査** — すべてのアカウントの監査ログを中央リポジトリに収集します。
- **ガードレール** — 禁止リージョン、パブリックストレージの遮断、暗号化強制といったポリシーを自動適用します。

## 導入順序

| 段階 | 説明 |
| --- | --- |
| 1 | 最小限のアカウント構造と中央ログリポジトリを最初に構築します。 |
| 2 | ネットワーク、セキュリティ、IAM標準をIaCでテンプレート化します。 |
| 3 | 新規ワークロードアカウントの作成手順を自動化します。 |
| 4 | ポリシー違反の検知と例外承認プロセスを運用します。 |

:::caution
ランディングゾーンを一度に完璧に作ろうとすると、導入が遅延する可能性があります。中央ロギング、管理者権限の統制、必須のセキュリティガードレールから始め、反復的に拡張していくのが現実的です。
:::

## マルチアカウントVPC分離パターン

ランディングゾーンにおいてVPC設計は中核要素です。ワークロードごとにVPCを分離してセキュリティ境界を作り、共有サービスは中央VPCに配置します。

### ワークロード別分離

| 分離基準 | 例 | 理由 |
| --- | --- | --- |
| 環境別 | dev / staging / prod VPC | 本番の隔離、ミス防止 |
| チーム/サービス別 | チームA VPC / チームB VPC | セキュリティ境界、独立運用 |
| 規制別 | PCI VPC / 一般VPC | コンプライアンス対象範囲の最小化 |

### 共有サービスVPC

ロギング、セキュリティツール、DNS、プロキシなどを中央VPCに配置し、他のVPCからアクセスするパターンです。

### ベンダー別実装

| ベンダー | アカウント/プロジェクト分離 | VPC共有 | ハブ接続 |
| --- | --- | --- | --- |
| AWS | Organizations + OU | RAMでサブネット共有 | Transit Gateway |
| Azure | サブスクリプション別分離 | — | VNetピアリングまたはVirtual WAN |
| Google Cloud | Organization + Folder + Project | ホストプロジェクトでサブネット共有 | Network Connectivity Center (VPC spokes) |
| OCI | Compartment分離 | IAMポリシーによるサブネット利用 | DRGハブ |

### CIDR計画

アカウント/プロジェクト間のIPアドレス帯の衝突を防ぐため、事前にCIDRブロックを割り当てます。

- 既存のプライベートアドレス帯と今後接続する環境を確認し、アカウントや環境ごとに重複しないCIDRブロックを割り当てる
- AWS VPCピアリングは重複するCIDRを許可せず、Transit GatewayはCIDRが重複する新規VPCアタッチメントのルートを伝播しない
- 将来の拡張を考慮して余裕を持って割り当て（サブネット追加、新規アカウント作成）

ネットワーク設計の詳細は[VPCとサブネット](../../networking/vpc-subnet/)を参考にしてください。

## ランディングゾーン導入チェックリスト

- [ ] 組織構造（OU/フォルダ/コンパートメント）の設計を完了したか
- [ ] 環境分離戦略を決定したか（本番/ステージング/開発/セキュリティ/共有サービス）
- [ ] ネットワークトポロジーを決定したか（Hub-Spoke、中央エグレス）
- [ ] ガードレール（予防的/検知的ポリシー）を定義したか
- [ ] 中央ロギングアカウントを構成したか（CloudTrail/Activity Logの集約）
- [ ] セキュリティ監査アカウントを分離したか
- [ ] IDプロバイダー（IdP）を連携したか（SSO/SAML）
- [ ] コスト配分タグポリシーを定義したか
- [ ] 新規アカウントの自動プロビジョニングパイプラインを構成したか（IaC）
- [ ] Break-glass（緊急アクセス）手順を文書化したか

## よくある間違い

- **CIDR計画なしでVPCを作成** — アドレス範囲の重複によりピアリングや中央ハブとの接続が難しくなる
- **中央ロギングなしにワークロードアカウントから作成** — 監査ログが各アカウントに分散し、セキュリティインシデント発生時に統合調査が不可能
- **ガードレールなしにアカウントを展開** — 開発者が誤ってパブリックS3バケットを作成したり、禁止リージョンにリソースを作成する事故が発生

## 関連ドキュメント

- [IAM実務設計とセキュリティ運用](../../security/iam/)
- [VPCとサブネット](../../networking/vpc-subnet/)
- [FinOps](../../governance/finops/)

## 2025-2026年 ランディングゾーンの進化

### モジュール化: コントロール専用モデル

[AWS Control Tower Landing Zone 4.0](https://docs.aws.amazon.com/controltower/latest/userguide/key-changes-lz-v4.html)は2025年11月にリリースされました。4.0ではセキュリティOU構成を自ら管理し、サービス統合を選択できます。

| 従来 | LZ 4.0以降 |
| --- | --- |
| Control TowerがセキュリティOUを作成 | セキュリティOUを自ら管理。統合アカウントは同じ親OUに配置 |
| ConfigとSecurityRolesの統合は暗黙的に有効 | ConfigとSecurityRolesの統合を有効にするか設定可能 |
| ランディングゾーンAPIでマニフェストが必須 | マニフェストを省略し、サービス統合なしで作成可能 |

AzureはBicep・Terraform用のAzure Verified Modulesを、Google CloudはEnterprise Foundations BlueprintのTerraformモジュールを提供します。

### ソブリンランディングゾーン (Sovereign Landing Zone)

データ主権（Data Sovereignty）の要求が強化される中、データの保存だけでなく**処理まで管轄権内で実行**するランディングゾーンが登場しました。

| ベンダー | ソリューション | 主要機能 | 時期 |
| --- | --- | --- | --- |
| Microsoft | [Sovereign Public Cloud](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/public/overview-sovereign-public-cloud) | データレジデンシー、機密コンピューティング、Data Guardian | Data Guardianを段階的に展開 |
| Google Cloud | [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview) | データ所在地、鍵管理、担当者アクセス制御 | フォルダ方式GA（2020年9月） |
| AWS | [AWS European Sovereign Cloud](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud/) | 既存のAWSリージョンから独立して運用されるEUインフラ | 2026年1月GA |
| OCI | [EU Sovereign Cloud](https://docs.oracle.com/en/solutions/learn-about-eusc/index.html) | 他のOCIレルムと分離されたEUリージョンと運用 | 既存 |

:::note
ワークロードごとに、データ所在地、処理、鍵管理、運用者アクセスの要件を確認してください。欧州監督当局の[2026年DORA重要ICTサードパーティプロバイダー一覧](https://www.eiopa.europa.eu/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation-2026-12-16_en)にはAWS EMEA、Microsoft Ireland、Google Cloud EMEAが含まれます。Oracleグループの指定法人は2027年からOracle EMEA Holdings Limitedです。指定の対象はICTリスク監督であり、所在地の制約は適用法、契約、社内ポリシーで個別に確認します。
:::

### EU規制連携

| 規制 | ランディングゾーンへの影響 |
| --- | --- |
| **[DORA](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng)** （2025年1月17日適用） | 金融機関はICTサードパーティリスクを管理し、重要または不可欠な機能を支えるICTサービスの出口戦略を策定する |
| **[NIS2](https://eur-lex.europa.eu/eli/dir/2022/2555/oj)** | 各国の国内法が対象となる必須・重要事業体に求めるサイバーセキュリティリスク管理措置を確認し、ランディングゾーンの統制と証跡に対応付ける |
| **[EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng)** （第50条の透明性義務は2026年8月2日から適用） | 高リスクAIに関する第III章第1～3節は、附属書III対象に2027年12月2日、附属書I対象に2028年8月2日から適用（第6条第5項を除く）。該当する第10条のデータガバナンス要件を分類・アクセスポリシーに反映する。 |

## 参考資料

### AWS

- [AWS Control Tower ドキュメント](https://docs.aws.amazon.com/controltower/)
- [AWS Organizations ドキュメント](https://docs.aws.amazon.com/organizations/)

### Azure

- [Azure Landing Zone アーキテクチャ](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/)
- [Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/)

### Google Cloud

- [Google Cloud Terraformブループリント](https://docs.cloud.google.com/docs/terraform/blueprints/terraform-blueprints)
- [Enterprise Foundations Blueprint](https://docs.cloud.google.com/architecture/blueprints/security-foundations)

### OCI

- [OCI Landing Zone ドキュメント](https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework/oci-landing-zones-overview.htm)
- [CIS OCI Benchmark](https://docs.oracle.com/en/solutions/cis-oci-benchmark/)
