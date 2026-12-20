---
title: "リモートアクセス管理"
description: "対象インスタンスにパブリックIPを割り当てずにアクセスできるマネージドサービスをベンダー別に比較します。"
---

> 文書基準: 2026年12月

## 概要

:::note[前提知識と関連ドキュメント]
ネットワーク分離・サブネット設計は[VPCとサブネット](../../networking/vpc-subnet/)、ID・権限制御は[IAM](../../security/iam/)を先に参照してください。本ドキュメントは、パブリックIPを露出せずにインスタンスへアクセスするマネージドリモートアクセスに焦点を当てます。
:::

サーバー管理にはSSHやRDPが使われます。インターネットから直接接続する場合は、管理ポートの公開とSSHキーの管理に注意が必要です。

クラウドベンダーは**エージェントベースまたはプロキシベース**のマネージドアクセスサービスを提供し、パブリックIPなしでもプライベートサブネットのインスタンスに安全にアクセスできるようにしています。

## 伝統的アクセス vs マネージドアクセス

| 項目 | 伝統的(SSH/RDP直接) | マネージドサービス |
| --- | --- | --- |
| **対象のパブリックIP** | インターネットから直接接続する場合に必要 | 不要 |
| **ポート開放** | クライアントから対象のSSH/RDPポートへのアクセスを許可 | エージェントはアウトバウンドで接続、プロキシは対象ポートへの限定的なインバウンド許可が必要 |
| **認証情報の管理** | ホストの認証情報を直接管理 | IAMなどでサービスへのアクセスを制御。ホストの認証は接続方式によって異なる |
| **監査ログ** | ホストのログを構成 | サービスの機能に応じてアクセス監査とセッションの記録を構成 |
| **ネットワーク経路** | クライアント → 対象 | サービスチャネルまたはマネージドプロキシ → 対象 |

## ベンダー別サービス比較

| 項目 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **サービス名** | [Systems Manager Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html) | [Azure Bastion](https://learn.microsoft.com/azure/bastion/bastion-overview) | [Identity-Aware Proxy (IAP)](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding) | [OCI Bastion](https://docs.oracle.com/en-us/iaas/Content/Bastion/home.htm) |
| **方式** | エージェントベース(SSM Agent) | プロキシベース(PaaS) | プロキシベース(TCPフォワーディング) | プロキシベース(マネージドBastion) |
| **対象のパブリックIP** | 不要 | 不要 | 不要 | 不要 |
| **対象のインバウンドポート** | Session Manager用は不要(サービスエンドポイントへアウトバウンドHTTPS) | Bastionから対象のSSH/RDPポートを許可 | IAPから対象のTCPポートを許可 | Bastionのプライベートエンドポイントから対象ポートを許可 |
| **認証・権限** | IAMポリシー | Azure RBAC + VMのログイン認証情報 | IAMでトンネルへのアクセスを制御 + VMのログイン認証情報 | IAMでセッションを制御 + セッションのSSHキー |
| **アクセス監査・セッション記録** | CloudTrail / S3・CloudWatch Logs | Bastion診断ログ / Premiumセッション録画 | Cloud Audit Logs | OCI Audit |
| **ファイル転送** | SSHセッション経由のSCP | StandardまたはPremiumでネイティブクライアントを使用 | IAPトンネル経由のSCP | SSHトンネル経由 |
| **コスト** | EC2セッションに追加サービス料金なし | Developerは無料、専用SKUは時間とデータ転送で課金 | Google Cloudリソース向けの基本機能は無料 | Bastion自体は無料 |

## 主な違い

**AWS Systems Manager Session Manager** — マネージドノードにSSM Agent、必要なIAM権限、サービスエンドポイントへの接続を設定します。ポートフォワーディングで、RDSなどマネージドノードから到達できるリソースにもアクセスできます。従来のSession Managerコンソールページは2026年12月31日に廃止予定です。セッションの開始、履歴の表示、設定の管理はSystems Managerの統合コンソールで行えます。

**Azure Bastion** — Azure PortalからブラウザーでSSH/RDPセッションを開けます。Premium SKUではBastion自体にもパブリックIPを割り当てないプライベート専用デプロイに対応します。

**Google Cloud Identity-Aware Proxy (IAP)** — TCPフォワーディングで、SSH/RDPなど対象VMで許可されたTCPポートに接続します。Webアプリケーションへのアクセス制御にもIAPを使用できます。

**OCI Bastion** — セッション作成時にTTL(最大3時間)を指定します。その期間が過ぎるとセッションは失効します。

:::note
**VPN依存度の低減:** AWS Verified AccessがHTTP(S)に加えてTCP/SSH/RDP/DBプロトコルまで対応したことで、対応プロトコルについてはVPN依存度を大幅に減らせます。各ベンダーのZTNAサービス比較は[ゼロトラスト](../../security/zero-trust/)を参照してください。
:::

## 実務推奨事項

### アクセス頻度と運用成熟度

インスタンスへの直接アクセス(シェルログイン)の頻度は、運用成熟度の指標です。アクセスが頻繁であるほど自動化が不足しているシグナルです。

| 成熟度段階 | シェルアクセス頻度 | 特徴 |
| --- | --- | --- |
| **Level 1 — 手動運用** | 毎日、随時 | ログ確認・設定変更・デプロイを手動で実施。サーバーに常駐するパターン |
| **Level 2 — 部分自動化** | 週数回 | CI/CDでデプロイを自動化、モニタリングダッシュボードを構築。障害時のみアクセス |
| **Level 3 — 可観測性ベース** | 月数回 | ログ/メトリクス/トレースが中央化され、ほとんどコンソールで解決。例外的なデバッグのみアクセス |
| **Level 4 — Immutable/Serverless** | ほぼなし | インスタンスの置き換えで問題を解決。シェルアクセス自体がセキュリティイベントとみなされる |

シェルアクセスを減らすには、次を自動化する必要があります(目標: Level 3以上):

| シェルで行っていたこと | 代替方法 |
| --- | --- |
| ログ確認(`tail -f`) | [モニタリング](../../devops/monitoring/)の中央化(CloudWatch Logs / Azure Monitor / Cloud Logging) |
| 設定ファイルの修正 | [構成管理サービス](../../security/secrets/)(Parameter Store, App Configuration) + 動的リロード |
| パッケージのインストール/更新 | [Patch Manager](../../devops/patch-and-vulnerability/) + ゴールデンイメージパイプライン |
| サービスの再起動 | Run CommandまたはAuto Scalingのインスタンス置き換え |
| ディスク整理 | CloudWatch Agentアラート + 自動スクリプト(EventBridge → Lambda) |
| デバッグ(strace, tcpdump) | [可観測性](../../devops/observability/)ツールでほとんど解決。避けられない場合のみセッションアクセス |

:::note
「**サーバーに入る必要が生じたら、それは自動化の機会**」と捉えましょう。アクセスログを定期的にレビューして繰り返されるアクセス理由を把握し、その作業を自動化すればアクセス頻度は自然に減少します。
:::

### アクセス制御ポリシー設計

シェルアクセスを完全になくすことはできないため、**誰が、いつ、どのような条件で**アクセスできるかポリシーを設計します。

| ポリシー項目 | 推奨 |
| --- | --- |
| **常時アクセス権限** | 付与しない。Just-In-Time (JIT)方式で必要時にリクエスト → 承認 → 時間制限付き付与 |
| **本番アクセス** | 最低2人承認(Dual Control)。セッション録画必須 |
| **開発/テストアクセス** | チーム単位で自律、ただしログ記録は必須 |
| **緊急アクセス(Break-glass)** | 事前定義された緊急ロール。事後監査必須。24時間以内の理由記録 |
| **アクセスレビュー** | 月1回のアクセスログレビュー。不要なアクセスパターンの識別 → 自動化 |

**JITアクセス実装例:**

- **AWS** — Systems Manager Just-in-time node accessでノードへのアクセス申請と承認ポリシーを構成
- **Azure** — Privileged Identity Management (PIM)でロールの有効化期間を制限し、必要に応じて承認を要求
- **Google Cloud** — PAM (Privileged Access Manager) — Just-In-Timeのアクセスリクエスト/承認
- **OCI** — IAMポリシーでBastionセッションを作成できるユーザーを制限し、セッションTTL(最大3時間)を指定

### アクセス方式の選定基準

| 状況 | 推奨 |
| --- | --- |
| 日常的な運用(ログ確認、設定変更) | マネージドサービスを使用 |
| 緊急障害対応 | マネージドサービス + 事前権限設定(break-glass) |
| 大量サーバーへのコマンド実行 | AWS Run Command / Azure Run Command |
| 開発/テスト環境への一時アクセス | IAPトンネルまたはSession Managerポートフォワーディング |
| 規定上SSHキーの使用が必須 | OCI Bastion(SSHキーベースのセッション) |

### セキュリティ強化のヒント

- **MFA強制** — セッション開始時にMFAを要求するようIAMポリシーを設定
- **セッション時間制限** — アイドルタイムアウトと最大セッション時間を設定
- **ログの中央化** — すべてのセッションログをSIEMに送信し、異常アクセスを検知
- **最小権限** — 特定のインスタンス/タグにのみアクセス可能となるようポリシー範囲を制限
- **ネットワーク分離** — マネージドサービスを使用してもプライベートサブネットを維持

### セッションログと監査証跡

シェルアクセスは、**誰が、いつ、どのインスタンスで、何を実行したか**を記録する必要があります。監査対応とインシデント分析の重要な証拠です。

**2つのレイヤーのログが必要です:**

1. **API/管理レイヤー** — 「セッションを開始/終了した行為」自体の記録(誰が、いつ、どこで)
2. **セッションレイヤー** — 「セッション内で実行したコマンドと出力」の記録(何をしたか)

| ベンダー | API/管理ログ | セッション内容ログ | 保存先 |
| --- | --- | --- | --- |
| AWS | **CloudTrail** (`StartSession`, `TerminateSession`, `SendCommand`) | Session Managerシェルの入出力(設定が必要) | CloudTrail → S3、セッションログ → S3/CloudWatch Logs |
| Azure | Bastion診断ログ(接続メタデータ) | Premiumで対応するグラフィカルセッションの録画 | 診断ログ → Log Analyticsなど、録画 → Blob Storage |
| Google Cloud | **Cloud Audit Logs** (IAPアクセス認可の記録) | 必要に応じて対象OSで設定 | 監査ログ → Cloud Logging |
| OCI | **OCI Audit** (Bastion API呼び出し) | 必要に応じて対象OSで設定 | API監査ログ → OCI Audit |

**CloudTrail連携(AWS例):**

CloudTrailはセッションアクセスの「管理行為」を自動的に記録します:

- `StartSession` — 誰がどのインスタンスにセッションを開いたか(ユーザーARN、インスタンスID、時刻)
- `TerminateSession` — セッション終了APIの呼び出し時刻
- `SendCommand` (Run Command) — リモートコマンドの実行リクエスト
- 異常なアクセスを検知するには、監査ログを[セキュリティポスチャー管理](../../security/security-posture/)に使う監視ツールに転送し、検知ルールを設定してください。

**ロギング設定チェックリスト:**

- [ ] サービスごとに必要なAPI監査ログとアクセスイベントが収集されていることを確認
- [ ] セッション内容ロギングの有効化(AWS: Session Manager PreferencesでS3/CloudWatchを設定)
- [ ] コマンド入出力記録の有効化(AWSは既定で無効、明示的に有効化が必要)
- [ ] 適用される規定と組織のポリシーに従ってログの保存期間を設定
- [ ] ログの暗号化(KMS/Key Vaultで保存時暗号化)
- [ ] 改ざん防止設定が記録サービスと互換性を持つことを確認
- [ ] SIEM連携(異常パターン検知: 異常な時間帯のアクセス、大量コマンド実行、未承認インスタンスへのアクセス)

:::caution
**AWS Session Managerでシェルの入出力を残すには、ロギングを設定してください。** セッション設定でS3またはCloudWatch Logsを指定します。Session ManagerではSSHセッションやポートフォワーディングセッションの内容を記録できません。
:::

## よくある間違い

- **SSHの22番ポートを0.0.0.0/0に開放** — 管理ポートをインターネットに公開しないでください。プロキシ方式では、ベンダーが指定する接続元に対象ポートへのアクセスを制限します。
- **共用SSHキーを複数のチームメンバーで共有** — 誰が接続したかの識別が不可能になります。IAMベースの認証で個人ごとのアクセスを追跡しましょう。
- **セッションロギングを有効化しない** — インシデント調査に使えるよう、対応するセッションタイプの記録を有効化し、収集されていることを確認してください。

## チェックリスト

- [ ] 本番インスタンスにパブリックIPなしでマネージドサービス(Session Manager/Bastion/IAP)のみでアクセスしているか?
- [ ] 本番アクセス時にJIT(Just-In-Time)承認ワークフローが適用されているか?
- [ ] コマンド入出力の記録が必要なアクセス方式で記録を検証し、保存期間がコンプライアンス要件を満たしているか?

## 参考資料

### AWS

- [AWS Systems Manager Session Managerドキュメント](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html)
- [AWS Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html)

### Azure

- [Azure Bastionドキュメント](https://learn.microsoft.com/azure/bastion/bastion-overview)
- [Azure Run Command](https://learn.microsoft.com/azure/virtual-machines/run-command-overview)

### Google Cloud

- [Google Cloud IAP TCPフォワーディングドキュメント](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)

### OCI

- [OCI Bastionドキュメント](https://docs.oracle.com/en-us/iaas/Content/Bastion/home.htm)
- [OCI BastionのIAMポリシー](https://docs.oracle.com/en-us/iaas/Content/Bastion/Reference/bastionpolicyreference.htm)
