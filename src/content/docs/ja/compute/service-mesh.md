---
title: "サービスメッシュ"
description: "サービスメッシュの概念、サイドカー vs サイドカーレスモデル、ベンダー別マネージドサービスを比較します。"
---

> 文書基準: 2026年12月

## 概要

:::note[前提知識と関連ドキュメント]
このドキュメントは、[コンテナサービス](../../compute/containers/)と[Kubernetes運用](../../devops/kubernetes-operations/)でマイクロサービスを運用している環境を前提とします。コンテナ・オーケストレーションの基本概念は、それらのドキュメントを先に参照してください。本ドキュメントは、サービス間通信をインフラ層で扱うサービスメッシュに焦点を当てます。
:::

[コンテナサービス](../../compute/containers/)でマイクロサービスを運用すると、サービス間通信が複雑になります。**サービスメッシュ** (Service Mesh)は、この通信をインフラ層で管理し、アプリケーションコードの変更なしにセキュリティ、可観測性、トラフィック制御を提供します。

### サービスメッシュが解決する課題

| 課題 | サービスメッシュによる解決 |
| --- | --- |
| サービス間の暗号化 (mTLS) | 証明書の自動発行/更新、すべての通信を暗号化 |
| トラフィックルーティング | Canaryデプロイ、A/Bテスト、トラフィック分割 |
| サーキットブレーカー | 障害サービスの自動隔離、リトライ/タイムアウト |
| 可観測性 | サービス間の遅延/エラー率を自動収集(コード変更なし) |
| アクセス制御 | サービス間通信ポリシー(どのサービスがどのサービスを呼び出せるか) |

## サイドカー vs サイドカーレス

| モデル | 方式 | 利点 | 欠点 |
| --- | --- | --- | --- |
| **サイドカー** (Sidecar) | 各Podにプロキシコンテナ(Envoyなど)を注入 | 成熟したエコシステム、機能が豊富 | リソースオーバーヘッド(メモリ/CPU)、レイテンシ増加 |
| **サイドカーレス** (Sidecarless) | ノードレベルまたはカーネルレベルで処理 | リソース節約、レイテンシ最小 | L7機能拡張には別プロキシ(Waypoint・Envoy)が必要、一部マネージドアドオンは未対応 |

代表的な実装:
- サイドカー: Istio (Envoy)、Linkerd (linkerd2-proxy)
- サイドカーレス: Istio Ambient Mesh (ztunnel)、Cilium Service Mesh (eBPF)

## 主要ソリューション比較

| ソリューション | プロキシ | 特徴 |
| --- | --- | --- |
| [Istio](https://istio.io/) | Envoy | 豊富な機能と広いエコシステム。Ambientモード(GA)でサイドカーレスをサポート。複雑度は高い |
| [Linkerd](https://linkerd.io/) | linkerd2-proxy (Rust) | 軽量、シンプル。リソースオーバーヘッド最小。機能はIstioに比べ限定的 |
| [Consul service mesh](https://developer.hashicorp.com/consul/docs/connect) | Envoy | HashiCorpエコシステム統合(旧Consul Connect)。マルチプラットフォーム(K8s + VM) |

## ベンダーマネージドサービス

| ベンダー | サービス | 基盤 | 特徴 |
| --- | --- | --- | --- |
| AWS | [ECS Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) (旧[App Mesh](https://docs.aws.amazon.com/app-mesh/latest/userguide/what-is-app-mesh.html)はサポート終了) | Envoy | App Meshは2026年9月30日にサポート終了。ECSはService Connect、EKS/マルチサービスはVPC LatticeまたはIstioを推奨。[FIPSモード](https://aws.amazon.com/about-aws/whats-new/2026/12/ecs-service-connect-fipsmode/)はTLS 1.3でFIPS承認のAES-GCM暗号スイートのみを許可（2026.12；EC2は対応全リージョン、Fargate・Managed InstancesはAWS GovCloud (US)限定） |
| AWS | [VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/what-is-vpc-lattice.html) | AWSネイティブ | サービス間接続をVPCレベルで管理。サイドカー不要 |
| Azure | [Istio add-on for AKS](https://learn.microsoft.com/azure/aks/istio-about) | Istio | AKSネイティブ統合。コントロールプレーンはマネージド(Ambientモード未対応) |
| Google Cloud | [Cloud Service Mesh](https://docs.cloud.google.com/service-mesh/docs) | Istioベース | GKE統合。マネージドコントロールプレーン + データプレーン |
| OCI | マネージド終了([OCI Service Mesh](https://docs.oracle.com/en-us/iaas/Content/service-mesh/home.htm) 2025年5月EOL) | — | OKEでオープンソースのIstio/Linkerdを直接インストール |

## いつ導入すべきか

| 基準 | 導入推奨 | 導入不要 |
| --- | --- | --- |
| サービス数 | 10個以上、チーム間の境界が存在 | モノリスまたはサービス3～5個 |
| セキュリティ要件 | サービス間mTLS必須(規制/監査) | 内部通信の暗号化不要 |
| トラフィック制御 | Canary/A-Bデプロイ、きめ細かなルーティングが必要 | シンプルなローリングデプロイで十分 |
| 可観測性 | サービス間の遅延/エラー追跡が必要 | APMで十分 |

:::note
**サービスメッシュは複雑さを追加します。** サービス数が少ないか、チームが小さい場合は、サービスメッシュなしでネイティブ機能(Security Group、IAM、ALBルーティング)で十分な場合があります。「必要なとき」に導入してください。
:::

## よくある間違い

- **サービス数が少ないのにサービスメッシュを導入** — サービス3～5個規模では複雑さが増すだけです。ネイティブ機能(Security Group、IAM、ALBルーティング)で十分かをまず検討してください。
- **サイドカーのリソースオーバーヘッドを無視** — Envoyプロキシが Podごとに追加されると、メモリ/CPU使用量がかなり増えます。リソースリクエスト/制限を設定しないとノードのリソースが不足します。
- **mTLS導入後のデバッグの難しさに備えない** — すべての通信が暗号化されると、既存のパケットキャプチャツールが機能しません。メッシュレベルのロギングと分散トレーシングを併せて構成してください。

## チェックリスト

- [ ] サービスメッシュ導入が必要な明確な要件(mTLS、トラフィック分割、可観測性)があるか
- [ ] サイドカープロキシのリソースリクエスト/制限を設定し、ノード容量を確認したか
- [ ] メッシュコントロールプレーン障害時にデータプレーン(既存接続)が維持されるか確認したか

## 参考資料

### AWS

- [AWS VPC Lattice ドキュメント](https://docs.aws.amazon.com/vpc-lattice/latest/ug/what-is-vpc-lattice.html)

### Azure

- [Azure AKS Istio add-on](https://learn.microsoft.com/azure/aks/istio-about)

### Google Cloud

- [Google Cloud Cloud Service Mesh](https://docs.cloud.google.com/service-mesh/docs)

### 標準とコミュニティ

- [Istio ドキュメント](https://istio.io/latest/docs/)
- [Linkerd ドキュメント](https://linkerd.io/docs/overview/)
- [CNCF Service Mesh Landscape](https://landscape.cncf.io/card-mode?category=service-mesh)
