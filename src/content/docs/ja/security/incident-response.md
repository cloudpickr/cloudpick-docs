---
title: "セキュリティインシデント対応"
description: "クラウド環境におけるセキュリティインシデント対応の手順、ベンダー別ツール、自動化パターンについて説明します。"
---

> 文書基準: 2026年12月

## 概要

[セキュリティ態勢管理](../../security/security-posture/)で予防・検知していても、セキュリティインシデントは発生し得ます。クラウド環境ではオンプレミスとは異なる対応手順が必要です — アカウント隔離、トークンの失効、APIベースの証拠保全、自動隔離など。

## 対応フロー

:::caution
セキュリティインシデント対応は**インシデント発生後に準備することはできません。** ランブック(対応手順書)、役割分担、連絡体制、隔離スクリプトを事前に作成し、定期的に訓練する必要があります。準備なくインシデントに直面すると、判断の遅れ、証拠の消失、被害拡大につながります。
:::

```mermaid
graph LR
    A[検知] --> B[分類·深刻度判定] --> C[隔離] --> D[証拠保全] --> E[除去·復旧] --> F[事後分析]
```

| 段階 | 活動 | クラウド特有のポイント |
| --- | --- | --- |
| **検知** | GuardDuty/Defender/SCCアラート、SIEM相関分析 | 自動検知サービスの活用 |
| **分類** | 深刻度判定 (Critical/High/Medium/Low)、影響範囲の把握 | どのアカウント/リージョン/サービスが影響を受けるか |
| **隔離** | 侵害されたリソースをネットワーク/権限から切り離す | SG変更、IAMキーの無効化、ロールセッションの遮断 |
| **証拠保全** | フォレンジック用データの確保 | ディスクスナップショット、メモリダンプ、監査ログの保存 |
| **除去·復旧** | 脅威除去後のサービス復旧 | 感染インスタンスの置き換え (Immutable)、鍵の交換 |
| **事後分析** | 根本原因分析、再発防止 | タイムラインの再構成、ポリシー改善 |

## クラウド隔離パターン

### IAMベースの隔離

| 状況 | 対応 | ベンダー別の方法 |
| --- | --- | --- |
| **API キー・認証情報の漏洩** | キーを無効化し、発行済みのセッションとトークンを別途失効させる | AWS: アクセスキーを無効化し、関連するロールセッションを取り消す。Azure: Microsoft Entra ID ユーザーのセッションを取り消す。Google Cloud: 漏洩したサービス アカウント キーを無効化し、発行済みの短期認証情報も失効させる必要がある場合はサービス アカウントを無効化 |
| **ロール・権限の侵害** | 侵害されたプリンシパルの権限を制限し、発行済みのセッションが遮断されたか確認 | AWS: ロールセッションを取り消すとともに、ロールの信頼ポリシーの修正または SCP・アクセス許可の境界で Deny を維持する(セッションの取り消しは取り消し時点より前の認証情報のみを遮断)。Azure: ユーザーのアクセスをブロックし、セッションを取り消す。Google Cloud: 侵害されたプリンシパルに付与した IAM ロールを確認し、取り消す |
| **アカウント全体の侵害** | アカウント・サブスクリプション・プロジェクト単位でアクセスを制限し、証拠収集と復旧の経路を確保 | 組織の管理アカウントとベンダーサポートを通じて対応。制限を適用する前に影響範囲と復旧権限を確認 |

### ネットワークベースの隔離

| 対応 | 方法 |
| --- | --- |
| **インスタンス隔離** | インバウンド・アウトバウンド通信を制限し、既存の接続が遮断されたか確認。Amazon EC2 でセキュリティグループを交換するだけでは、追跡済みの接続が維持される場合がある |
| **サブネット隔離** | ネットワーク ACL でサブネット境界を通る通信を制限し、実際に遮断された範囲を確認 |
| **DNSシンクホール** | 悪性ドメインを内部DNSでシンクホールにリダイレクト |

:::caution
**インスタンスを終了する前に揮発性の証拠を収集します。** メモリとアクティブな接続情報を収集し、ディスクのスナップショットは別途取得します。収集順序と隔離範囲は、インシデントが拡大するリスクに合わせて決めます。
:::

## 証拠保全

| 証拠の種類 | 収集方法 | 保存場所 |
| --- | --- | --- |
| **ディスク** | EBS/Managed Diskスナップショット | フォレンジック専用アカウントの暗号化されたストレージ |
| **メモリ** | 事前検証したツールで稼働中のインスタンスから収集 (例: AWS Systems Manager Run Command で収集ツールを実行) | S3/Blob (暗号化) |
| **ログ** | CloudTrail/Activity Log/Audit Logの保存期間延長 | 別のログアーカイブアカウント (改ざん防止) |
| **ネットワーク** | VPC Flow Logs、DNSクエリログ | 長期保存ストレージ |
| **タイムライン** | イベントの時系列整理 | インシデント対応ドキュメント |

## ベンダー別インシデント対応ツール

| 領域 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **検知** | GuardDuty | Defender for Cloud | Security Command Center | Cloud Guard |
| **調査** | Amazon Detective、AWS Security Incident Response | Microsoft Sentinel (Defender ポータル) | Google Security Operations (Google Unified Security の構成要素) | Oracle Log Analytics |
| **自動対応** | EventBridge → Lambda/Step Functions | Microsoft Sentinel プレイブック (Logic Apps) | Cloud Run functions / Workflows | Events → Functions |
| **フォレンジック** | スナップショット + SSM + Athena (ログクエリ) | Disk Snapshot + Log Analytics | Disk Snapshot + BigQuery | Block Volume Backup + Logging |
| **ログの長期保持** | Amazon S3 (Object Lock) | Azure Blob Storage (不変ストレージ) | Cloud Storage (Bucket Lock) | Object Storage (Retention Rules) |

## 事前準備事項

インシデントが発生する**前に**準備しておくべきもの:

- [ ] **フォレンジック専用アカウント** — 証拠を隔離保存するための別アカウント/サブスクリプション/プロジェクト
- [ ] **緊急アクセス (Break-glass) アカウント** — 日常業務では使用せず、通常の認証経路に障害が起きてもアクセスできることを定期的に確認。使用時は監査を実施
- [ ] **ログ保存ポリシー** — 監査ログ(CloudTrail/Activity Log/Audit Log/OCI Audit)を最低1年以上保存 (改ざん防止設定)
- [ ] **連絡体制** — セキュリティチーム、経営陣、法務、ベンダーサポートの連絡先
- [ ] **Runbook** — インシデント種類別の対応手順の文書化 (IAMキー漏洩、データ漏洩、ランサムウェアなど)
- [ ] **定期訓練** — Tabletop Exercise (シナリオベースの模擬訓練) を四半期に1回

## 継続的に行うべきこと

- **定期訓練(テーブルトップ演習)** — 四半期に1回以上シナリオベースの模擬訓練を実施し、対応能力を維持します。
- **プレイブックの更新** — 実際のインシデントや訓練後に発見された改善点を直ちにプレイブックへ反映します。
- **事後分析(Post-mortem)の反映** — インシデント後の根本原因分析の結果を検知ルールと対応手順にフィードバックします。

## よくある間違い

- **インシデント発生後になってからランブックを作成** — 事前準備なくインシデントに直面すると、判断の遅れ、証拠の消失、被害拡大につながります
- **侵害されたインスタンスを直ちに終了する** — メモリやアクティブな接続情報などの揮発性の証拠が失われるおそれがあります。終了前に必要なデータを収集してください。
- **監査ログのデフォルト保持期間に依存する** — ログの種類ごとにデフォルト保持期間を確認し、調査に必要な期間に合わせてエクスポートや別途保持を設定してください。

## チェックリスト

- [ ] インシデント種類別のランブック(IAMキー漏洩、データ漏洩、ランサムウェア)を事前に作成し、定期訓練を実施しているか
- [ ] フォレンジック専用アカウントを分離し、監査ログを最低1年以上改ざん防止設定で保存しているか
- [ ] Break-glass(緊急アクセス)アカウントを準備し、使用時の事後監査手順が定義されているか

## 参考資料

### AWS

- [AWS Security Incident Response ユーザーガイド](https://docs.aws.amazon.com/security-ir/latest/userguide/)
- [AWS Security Incident Response サービス](https://aws.amazon.com/security-incident-response/) — 検出結果の自動モニタリングとトリアージ、AI を活用した調査、封じ込め支援、24 時間の対応エンジニア支援を提供するマネージドサービス

### Azure

- [Azure Security Incident Response](https://learn.microsoft.com/azure/security/fundamentals/incident-response-overview)

### Google Cloud

- [Google Cloud Responding to Security Incidents](https://docs.cloud.google.com/docs/security/incident-response)

### OCI

- [OCI Security Best Practices](https://docs.oracle.com/en-us/iaas/Content/Security/Concepts/security_guide.htm)

### 標準とコミュニティ

- [NIST SP 800-61 Rev.3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management (CSF 2.0 Community Profile)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [SANS Incident Handler's Handbook](https://www.sans.org/white-papers/33901/)

:::note
NIST SP 800-61は2025年4月にRev.3が最終公開されました。Rev.3はRev.2に代わり、従来の「コンピューターセキュリティインシデントハンドリングガイド」から、NIST CSF 2.0と連携した「サイバーセキュリティリスク管理のためのインシデント対応推奨事項」へと移行しています。新しいフレームワークに合わせて対応手順を見直してください。
:::
