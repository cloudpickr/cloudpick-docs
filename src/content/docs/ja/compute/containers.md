---
title: "コンテナサービス"
description: "マネージドKubernetes、サーバーレスコンテナ、コンテナレジストリをベンダー別に比較し、コントロール/データプレーンを解説します。"
---

> 文書基準: 2026年10月

## 概要

VMは柔軟ですが、一つのアプリを展開するためにOS全体を含む重いイメージを管理する必要があります。アプリが10個あればVMも10個、OSパッチも10回です。環境間の「自分のPCでは動くのにサーバーでは動かない」問題も頻繁に発生します。

**コンテナ**は、アプリとその依存関係だけを軽量にパッケージ化し、どこでも同一に実行できるようにします。VMより軽く、起動が速く、環境差異の問題を解決します。

:::note
EKSをご存知の方向け: AzureはAKS、Google CloudはGKE、OCIはOKEです。
:::

コンテナが数十～数百個に増えると、これを管理するオーケストレーションが必要になります。自分でKubernetesをインストールして運用することもできますが、クラウドベンダーの**マネージドサービス**を使えば、コントロールプレーンの管理、アップグレード、セキュリティパッチをベンダーが担当します。ユーザーはアプリの展開だけに集中できます。

## 製品比較

### マネージドKubernetes

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | Amazon EKS (Elastic Kubernetes Service) | コントロールプレーンは有料。EKS Auto Modeはノードのライフサイクルを管理。[サポート対象バージョン](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html)を参照 |
| Azure | AKS (Azure Kubernetes Service) | Freeレベルは管理料金なし。Agent Grid (限定プレビュー、アクセス承認が必要)、Agent Sandbox拡張機能 (プレビュー、ACIクォータが必要)、自社AKS上のFoundryホスト型エージェント (プレビュー、専用ノードプールが必要)、Flex nodes (プレビュー、外部Linuxホストはユーザー管理) |
| Google Cloud | GKE (Google Kubernetes Engine) | Autopilotはノードを管理し、汎用ワークロードはPod単位で課金。[チャネル別サポート対象バージョン](https://docs.cloud.google.com/kubernetes-engine/versioning)を参照。Agent Sandbox (GA)、Agent Substrate (GA、Standard 1.37以降)、Agent Gateway (プレビュー、Rapidチャネル) |
| OCI | OKE (Oracle Kubernetes Engine) | Basicクラスターは管理料金なし。Virtual NodesにはEnhancedが必要 |

### サーバーレス/簡易コンテナ実行

サーバー(ノード)を直接管理せずにコンテナを実行するサービスです。AWS Fargate、Azure Container Apps、Google Cloud Cloud Run、OCI Container Instancesなどがあり、各製品の詳細比較は[サーバーレス](../../compute/serverless/#サーバーレスコンテナ)文書を参照してください。

| ベンダー | 代表製品 |
| --- | --- |
| AWS | AWS Fargate・[Amazon ECS Express Mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html)・[AWS App Runner](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html) (既存顧客のみ) |
| Azure | Container Apps · Container Instances (ACI) |
| Google Cloud | Cloud Run |
| OCI | OCI Container Instances |

### コンテナレジストリ

| ベンダー | 製品 | 備考 |
| --- | --- | --- |
| AWS | ECR (Elastic Container Registry) | [ECR Public プレミアムコンテンツ](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ecr-public-premium-content/)により AWS Marketplace 経由の有料イメージ購入・プルに対応（ギャラリーでの Amazon Inspector 脆弱性スキャン公開、IAM によるプル制御、プルスルーキャッシュ同期、プルごとのサブスクリプション権限検証） |
| Azure | ACR (Azure Container Registry) | |
| Google Cloud | Artifact Registry | コンテナ以外のパッケージもサポート |
| OCI | OCI Container Registry (OCIR) | |

## 主な違い

- **AWS** — ECSとEKSを提供します。ECSのCPU・メモリのターゲット追跡ポリシーは20秒間隔のメトリクスをサポートします。AWSのベンチマークでは、スケールアウト開始までの時間が363秒から86秒に短縮されました。
- **Azure** — Container AppsではKubernetesクラスターを直接運用せずにコンテナを実行できます。Container Apps Express (GA) はコンテナイメージからデプロイし、アイドル時に0まで縮小できます。
- **Google Cloud** — Cloud Runはコンテナイメージまたは対応するソースコードからデプロイできます。
- **OCI** — OKE Basicはクラスター管理料金がかかりません。EnhancedはVirtual NodesによるサーバーレスKubernetesをサポートします。

## 決定木

```mermaid
flowchart TD
    A[コンテナワークロード] --> B{K8sを直接運用できるチーム?}
    B -->|はい| C{マルチクラウド/オンプレミス移植性が必要?}
    B -->|いいえ| D{サーバーレスで十分?}
    C -->|はい| E[マネージドK8s<br/>EKS/GKE/AKS/OKE]
    C -->|いいえ| G[ベンダー特化型コンテナPaaS<br/>ECS/Container Apps]
    D -->|はい| F[サーバーレスコンテナ<br/>Fargate/Cloud Run/Container Apps]
    D -->|いいえ| E
```

## いつ何を選ぶべきか

| 状況 | 推奨 |
| --- | --- |
| Kubernetesなしでシンプルにコンテナを運用したいとき | AWS ECSまたはAzure Container Apps |
| 互換性のあるコンテナイメージをサーバーレスで実行したいとき | Google Cloud Cloud Run |
| Kubernetesクラスターの管理料金を抑えたいとき | AKS FreeまたはOKE Basic |
| ノードを管理せず、ワークロードの要求リソースに応じて課金されたいとき | GKE Autopilot (汎用Pod) またはAWS Fargate |
| サーバーレスKubernetesを希望するとき | OCI OKE Virtual Nodes |
| ソースコードから直接デプロイしたいとき | [Cloud Runのソースデプロイ](https://docs.cloud.google.com/run/docs/deploying-source-code) |

## Kubernetesコントロールプレーン vs データプレーン

マネージドKubernetesは2つの層で構成されます。

| 層 | 担当 | 管理主体 |
| --- | --- | --- |
| **コントロールプレーン** | APIサーバー、etcd、スケジューラー、コントローラーマネージャー | ベンダーが管理 |
| **データプレーン** | ワーカーノード(VM)、kubelet、コンテナランタイム | ユーザーが管理 (またはサーバーレスノードに委任) |

### コントロールプレーンのコスト

| ベンダー | コントロールプレーンコスト | 備考 |
| --- | --- | --- |
| AWS EKS | 有料 (クラスターごとの時間課金) | [EKS料金](https://aws.amazon.com/eks/pricing/) |
| Azure AKS | Freeレベルは管理料金なし | Uptime SLA付きのStandard・Premiumは有料 |
| Google Cloud GKE Standard | 有料 (クラスターごとの管理料金) | すべてのモードにクラスター管理料金。月次クレジットでzonal/Autopilot1つ相当を相殺可能。[GKE料金](https://cloud.google.com/kubernetes-engine/pricing) |
| Google Cloud GKE Autopilot | クラスター管理料金あり | 汎用Podは要求リソースに基づき課金。特定ハードウェアを選択したワークロードはノード単位で課金。無料枠クレジットは管理料金に適用。[GKE料金](https://cloud.google.com/kubernetes-engine/pricing) |
| OCI OKE | Basicは無料、Enhancedは有料 | Virtual NodesはEnhancedで使用可能 |

## ノード管理戦略

データプレーンのノードを管理する方法によって運用負担が変わります。

| 戦略 | 説明 | メリット | デメリット |
| --- | --- | --- | --- |
| **セルフマネージドノード** | ユーザーがノードAMI、パッチ、スケーリングを直接管理 | 完全な制御 | 運用負担が大きい |
| **マネージドノードグループ** | ベンダーがノードのプロビジョニング/アップグレードを管理 (AWS Managed Node Groups、AKS Node Pools、GKE Node Pools) | 自動アップグレード、ローリングアップデート | 依然としてノード数の管理が必要 |
| **サーバーレスノード (Fargate/Virtual Nodes/Autopilot)** | ノードの概念自体がない。Pod単位で実行 | 運用負担が最小限 | Podごとのオーバーヘッドコスト、一部制約(hostNetwork、DaemonSetなど) |

### ノードプール構成

単一のワークロードタイプではなく、多様な要件(GPU、Spot、ストレージタイプ)に応じて複数のノードプールを構成します。

- **汎用ノードプール** — ほとんどのアプリケーション
- **GPUノードプール** — ML推論/学習Pod
- **Spot/Preemptibleノードプール** — バッチジョブ、CI
- **ARMノードプール** — コスト最適化 (Graviton、Cobalt、Ampere、Axion)

:::note
GPUノードプールのdevice plugin・GPU共有（MIG/MPS/time-slicing）・クォータ・gang scheduling・可観測性は[GPUインフラ — GPU Kubernetesとスケジューリング](../../ai/gpu-infra/kubernetes-and-scheduling/)で詳しく扱います。
:::

## コンテナランタイムの移行

Kubernetes 1.24でDockershimが削除されて以降、**containerd**が事実上の標準ランタイムです。2025年8月のcontainerd 1.6 EOLを機に**containerd 2.x**への移行が本格化しました。

### containerd 2.xの主な変更点

| 変更 | 影響 | 対応 |
| --- | --- | --- |
| Docker Image Manifest Schema 1のデフォルト無効化 (2.0)、完全削除 (2.1) | 非常に古いイメージ(2017年以前のビルド)がPullに失敗。containerd 2.0は環境変数で再有効化できるが2.1で削除。マネージドK8sのノードイメージはベンダー・バージョンによって再有効化が制限される場合あり | `docker manifest inspect`でSchemaバージョンを確認。Schema 2またはOCIイメージで再ビルド。ベンダーのノードOS/ランタイムのリリースノートを確認 |
| CRIプラグイン設定構造の変更 | 既存の`containerd config.toml`との互換性がない可能性 | ノードアップグレード前に設定移行を検証 |
| 新しいサンドボックス(sandbox) API | Pod分離の強化 | マネージドK8s使用時はベンダーが処理 |

### ベンダー別ランタイムの現状

| ベンダー | デフォルトランタイム | 備考 |
| --- | --- | --- |
| AWS EKS | containerd | AMI自動更新でcontainerd 2.xへ移行 |
| Azure AKS | containerd (Azure Linux 3.0) | AKS 1.32+からAzure Linux 3.0がデフォルト。Azure Linux 2.0は2025.11 EOL |
| Google Cloud GKE | containerd | COS(Container-Optimized OS)自動管理 |
| OCI OKE | containerd (Oracle Linux 8/9) | ノードプールOSイメージのアップグレードで移行 |

:::caution
**Docker Schema 1イメージを使用している場合**、containerd 2.xでPullが失敗します。レジストリで`mediaType: "application/vnd.docker.distribution.manifest.v1+json"`イメージを検索し再ビルドしてください。
:::

## Kubernetes本番運用準備チェックリスト

- [ ] ノードをマルチAZに分散配置したか
- [ ] Podにリソースリクエスト(requests)と制限(limits)を設定したか
- [ ] Liveness/Readiness Probeを設定したか
- [ ] Horizontal Pod Autoscalerを構成したか
- [ ] Network PolicyでPod間通信を制限したか
- [ ] Workload IdentityでクラウドIAMと連携したか (Service Account Key未使用)
- [ ] イメージをプライベートレジストリからのみPullするよう制限したか
- [ ] ログ/メトリクス/トレースの収集を構成したか
- [ ] etcd/PVバックアップ戦略を策定したか (Veleroなど)
- [ ] クラスターアップグレード戦略を決定したか
- [ ] containerd 2.x互換性を確認したか (Docker Schema 1イメージ非対応)

:::note
Day-2運用の詳細は[Kubernetes運用](../../devops/kubernetes-operations/)を参照してください。
:::

## よくある間違い

- **K8sなしで済むものをK8sで** — シンプルなWebアプリや小規模サービスにKubernetesを導入すると運用の複雑さだけが増します。ECS、Cloud Run、Container Appsで十分かをまず検討してください。
- **リソース制限の未設定** — Podにrequests/limitsを設定しないと、一つのPodがノード全体のリソースを占有し、他のPodがOOMKillされたりスケジューリングに失敗したりします。
- **latestタグの使用** — イメージタグを`latest`にすると、どのバージョンがデプロイされたか追跡できず、ロールバックもできません。

## チェックリスト

- [ ] すべてのPodにリソースrequests/limitsを設定したか
- [ ] コンテナイメージタグをSHAまたはセマンティックバージョンで固定したか
- [ ] Liveness/Readiness Probe(ヘルスチェック)を設定したか
- [ ] ネームスペースを環境/チーム別に分離したか

## 関連ドキュメント

- [CI/CD](../../devops/cicd/)
- [IaC](../../devops/iac/)
- [サーバーレス](../../compute/serverless/)

## 参考資料

### AWS

- [Amazon EKS 文書](https://docs.aws.amazon.com/ko_kr/eks/)
- [Amazon ECS 文書](https://docs.aws.amazon.com/ko_kr/ecs/)
- [AWS Fargate 文書](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html)

### Azure

- [AKS 文書](https://learn.microsoft.com/ko-kr/azure/aks/)
- [Container Apps 文書](https://learn.microsoft.com/ko-kr/azure/container-apps/)
- [Container Instances 文書](https://learn.microsoft.com/ko-kr/azure/container-instances/)

### Google Cloud

- [Google Kubernetes Engine 文書](https://docs.cloud.google.com/kubernetes-engine/docs)
- [Google Cloud Run 文書](https://docs.cloud.google.com/run/docs)
- [Google Artifact Registry 文書](https://docs.cloud.google.com/artifact-registry/docs)

### OCI

- [OKE (Oracle Kubernetes Engine) 文書](https://docs.oracle.com/en-us/iaas/Content/ContEng/home.htm)
- [OCI Container Instances 文書](https://docs.oracle.com/en-us/iaas/Content/container-instances/home.htm)
- [OCI Container Registry 文書](https://docs.oracle.com/en-us/iaas/Content/Registry/home.htm)
