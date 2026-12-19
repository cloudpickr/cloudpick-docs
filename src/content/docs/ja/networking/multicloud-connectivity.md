---
title: "マルチクラウドネットワークアーキテクチャ"
description: "Hub-and-Spokeなどのトランジットアーキテクチャ、Cross-Cloud Interconnect、Egressコスト最適化、マルチクラウドDNS統合戦略について説明します。"
---

> 文書基準: 2026年12月

:::note[前提知識と関連ドキュメント]
接続方式の概要とCIDR設計などの基礎は、[マルチクラウドネットワーク設計の基礎](../../networking/multicloud-networking/)を先に参照してください。本ドキュメントは、その上でHub-and-Spoke・トランジットアーキテクチャ、Cross-Cloud Interconnect、エグレスコスト最適化などの発展的な設計に焦点を当てます。
:::

## 概要

複数のクラウドにワークロードが分散すると、単純な1:1接続では管理・コスト・セキュリティが急激に複雑になります。本ドキュメントは、多数のクラウド・アカウント・リージョンをスケーラブルに接続するトランジットアーキテクチャと、それに伴うエグレスコスト・DNS統合戦略を扱います。

## トランジットアーキテクチャパターン

### Hub-and-Spoke

中央にハブを置き、各クラウドをスポークとして接続するパターンです。

```mermaid
flowchart TD
    Hub[Hub VPC · Transit] --> AWS[AWS Spoke]
    Hub --> Azure[Azure Spoke]
    Hub --> GCP[Google Cloud Spoke]
    Hub --> OCI[OCI Spoke]
```

- **ハブの配置:** 最もトラフィックが多いベンダーまたはオンプレミス
- **メリット:** セキュリティポリシーをハブで一元管理、ルーティングの単純化
- **デメリット:** ハブがボトルネック/単一障害点になり得る

### クラウド間接続方式別サービスマッピング

| ベンダー | 内部トランジット | クラウド間直接接続 |
| --- | --- | --- |
| AWS | AWS Transit Gateway / AWS Cloud WAN | AWS Interconnect – multicloud |
| Azure | Virtual WAN / VNet Peering | [Azure Multicloud Interconnect](https://learn.microsoft.com/azure/multicloud-interconnect/overview)（AWS GA、Google Cloud プレビュー）、Oracle Interconnect for Azure |
| Google Cloud | Network Connectivity Center (NCC) | Cross-Cloud Interconnect / Partner Cross-Cloud Interconnect |
| OCI | DRG（Dynamic Routing Gateway） | Oracle Interconnect（Azure、Google Cloud、AWS） |

## ベンダー間直接接続（Cross-Cloud Interconnect）

主要CSPは競合関係にありながらも、顧客のマルチクラウド需要に対応するためベンダー間の専用ネットワークを提供しています。インターネットを経由せずにプライベートにクラウド同士を接続できます。

2025年12月のAWS re:Inventで、AWSとGoogle Cloudが**オープン相互運用仕様**に基づく共同マルチクラウドインターコネクトを発表しました。Microsoft Azureもこの仕様への参加を確認しており、Oracleも連携を発表しました（2026年4月）。この流れは単一ベンダーのイニシアチブではなく、業界全体でのマルチクラウド相互運用標準化の動きです。

| サービス | 接続区間 | ステータス |
| --- | --- | --- |
| [**AWS Interconnect – multicloud**](https://aws.amazon.com/interconnect/multicloud/) | AWS ↔ Google Cloud / OCI / Azure | GA。Google Cloud（2026年4月）、OCI（2026年7月、us-east-1）。Azure GA（2026年11月、AWS us-east-1・ap-southeast-2・eu-central-1） |
| [**Cross-Cloud Interconnect**](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/cci-overview) | Google Cloud ↔ AWS/Azure/OCI | 専用接続は GA。[Partner 接続](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/partner-cci-for-csp-overview)は AWS が GA（NCC 連携を含む）、Azure がパブリックプレビュー（1 Gbps） |
| [**Oracle Interconnect for Azure**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-azure.htm) | OCI ↔ Azure | GA。OCI の転送料金なし。Azure は ExpressRoute のプランによる |
| [**Oracle Interconnect for AWS**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-aws.htm) | OCI ↔ AWS | GA（2026年7月）。us-east-1 に対応。AWS は帯域幅とティアに応じた時間料金を適用 |
| [**Oracle Interconnect for Google Cloud**](https://docs.oracle.com/iaas/Content/multicloud/interconnect-gcp.htm) | OCI ↔ Google Cloud | GA。クロスクラウドデータ転送は無料 |

### 利用可能区間マトリクス

> ✅ GA = 正式リリース、🔶 プレビュー = プレビュー中、予定 = 未リリース

| | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **AWS** | — | ✅ GA | ✅ GA | ✅ GA |
| **Azure** | ✅ GA | — | ✅ 専用接続GA / 🔶 Partnerプレビュー | ✅ GA |
| **Google Cloud** | ✅ GA | ✅ 専用接続GA / 🔶 Partnerプレビュー | — | ✅ GA |
| **OCI** | ✅ GA | ✅ GA | ✅ GA | — |

### Cross-Cloud Interconnect vs 専用接続 + IX

| 比較項目 | Cross-Cloud Interconnect | 専用接続 + IX（Direct Connect + ExpressRouteなど） |
| --- | --- | --- |
| **経由地点** | ベンダー間のプライベート接続 | IX またはコロケーション施設を経由 |
| **設定の複雑さ** | マネージドパートナー接続はプロビジョニングを統合。専用接続では両社側の設定が必要 | 両側の専用接続 + IX ポート + BGP 設定 |
| **レイテンシ** | ベンダーの接続拠点と実際の経路による | IX 拠点と実際の経路による |
| **コスト構造** | ポート、回線、転送料金はサービスによって異なる | 両側の専用接続費用 + IX ポート費用 |
| **利用可能区間** | ベンダーが対応する区間のみ | IX 事業者と両ベンダーが対応する区間 |

**選定基準:**

- 対応するマネージドベンダー間接続を使うと、プロビジョニング手順を減らせる
- マネージド接続の対象外区間では IX 経由を検討。オンプレミスは IX または専用接続を検討

## Egressコスト比較

クラウド間の移動コストは、エグレス（アウトバウンド）とポート・回線料金を合わせて見積もります。

| 区間 | 料金体系または例 | 備考 |
| --- | --- | --- |
| AWS → インターネット | リージョンと使用量段階別の課金 | 月 100 GB 無料（中国・GovCloud を除き、サービスとリージョンを合算） |
| Azure → インターネット | $0.087/GB（北米・欧州、Premium Global Network、無料枠に続く 10 TB） | 最初の月 100 GB は無料（[Bandwidth の料金](https://azure.microsoft.com/pricing/details/bandwidth/)） |
| Google Cloud → インターネット | Standard Tier の例は $0.085/GiB（無料枠を超え 10,240 GiB まで） | Standard Tier はアカウントあたり最初の月 200 GiB が無料 |
| OCI → インターネット | 最初の月 10 TB は無料 | 超過分は送信元の地域別に課金 |
| AWS → Direct Connect | 送信元リージョンと Direct Connect 拠点別の課金 | ポート時間料金は別途 |
| Azure → ExpressRoute | Metered Data は送信量に応じて課金。Unlimited Data は転送を含む | 固定ポート料金は別途 |
| Google Cloud → Interconnect | 約 $0.05/GiB | 回線費別途 |
| OCI → FastConnect | データ転送量に応じた料金なし（プライベートピアリング） | ポート料金と回線費は別途 |

> Google Cloud Interconnect の転送料金は、接続拠点と VLAN アタッチメントのリージョンによって異なります。表はインドネシア国内の $0.0484/GiB を丸めた例です。回線または VLAN アタッチメントの料金は別途かかります。最新料金は各ベンダーの公式料金表を確認してください。

### コスト最適化のヒント

- **データローカリティ:** 頻繁に通信するワークロードは同一クラウドに配置
- **専用接続:** 転送量に応じた料金と固定回線費用を VPN の費用と比較
- **圧縮/キャッシング:** クラウド境界を越えるデータは圧縮してから転送
- **非同期バッチ:** リアルタイム性が不要なデータは夜間バッチで移動

## DNS統合戦略

マルチクラウドにおけるサービスディスカバリの核心はDNSです。各ベンダーのプライベートDNSは分離されているため、統合戦略が必要です。

### 各ベンダーのプライベートDNS

| ベンダー | サービス | 特徴 |
| --- | --- | --- |
| AWS | Route 53 Private Hosted Zone | VPC に関連付け。条件付きフォワーディングには Route 53 VPC Resolver のルールを使用 |
| Azure | Azure Private DNS Zone | VNetリンク |
| Google Cloud | Cloud DNS Private Zone | VPCバインディング |
| OCI | OCI DNS Private View | VCN接続 |

### 統合パターン: 条件付きフォワーディング

ドメインサフィックスに基づいて、各クラウドのプライベートDNSエンドポイントへフォワーディングします。

| ドメインパターン | フォワーディング先 |
| --- | --- |
| `*.aws.internal` | Route 53 VPC Resolver のインバウンドエンドポイント |
| `*.azure.internal` | Azure DNS Private Resolver のインバウンドエンドポイント |
| `*.gcp.internal` | Cloud DNS のインバウンドサーバーポリシーが作成したエントリポイント |
| `*.oci.internal` | OCI Private DNS Resolver のリスニングエンドポイント |
| `*.corp.internal` | オンプレミスDNS |

**実装方法:**
1. 各クラウドにインバウンドDNSエンドポイントを作成
2. 条件付きフォワーディングルールを設定（ドメインサフィックスベース）
3. オンプレミスDNSサーバーまたはハブVPCのDNSを中央フォワーダーとして使用

:::note
**ヒント:** Route 53 VPC Resolver のアウトバウンドエンドポイントをハブとして使用すると、AWS から Azure/Google Cloud のプライベートレコードを照会できます。
:::

## よくある間違い

- **Egressコストを事前に見積もらない** — クラウド間のデータ移動が月数千ドルに達することがあります。アーキテクチャ設計時にデータフローとコストを併せて計算してください。
- **DNS条件付きフォワーディングを設定せずクロスクラウドの名前解決が失敗** — 各クラウドのプライベートDNSはデフォルトで分離されています。インバウンドエンドポイント + フォワーディングルールを必ず構成してください。
- **ハブネットワークの冗長化なしに単一VPNトンネルのみ構成** — ハブ障害時にすべてのクラウド間通信が停止します。Active-Activeまたは代替経路を確保してください。

## チェックリスト

- [ ] クラウド間の月間Egressコストが見積もられており、しきい値アラートが設定されているか?
- [ ] DNS条件付きフォワーディングにより、すべてのクラウドのプライベートレコードが相互に解決可能か?
- [ ] ハブ障害時の代替経路（フェイルオーバー）がテストされているか?

## 参考資料

### AWS

- [AWS — Hybrid Connectivity](https://docs.aws.amazon.com/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html)
- [AWS Direct Connect](https://aws.amazon.com/ko/directconnect/)
- [AWS Interconnect](https://aws.amazon.com/interconnect/)

### Azure

- [Azure — Hub-spoke Network Topology](https://learn.microsoft.com/azure/architecture/networking/architecture/hub-spoke)
- [Azure ExpressRoute](https://azure.microsoft.com/ko-kr/products/expressroute/)

### Google Cloud

- [Google Cloud — Hybrid and Multi-cloud Network Architectures](https://cloud.google.com/architecture/network-hybrid-multicloud)
- [Google Cloud Interconnect](https://cloud.google.com/network-connectivity/docs/interconnect)

### OCI

- [OCI FastConnect](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/fastconnect.htm)
- [Oracle Interconnect for Azure](https://docs.oracle.com/iaas/Content/multicloud/interconnect-azure.htm)

### 標準とコミュニティ

- [Megaport](https://www.megaport.com/) — グローバル Cloud Exchange
- [Equinix Fabric](https://www.equinix.com/interconnection-services/equinix-fabric) — グローバル Cloud Exchange。国別のIXは各国ガイドを参照
- [NIST Multi-Cloud Security Public Working Group](https://csrc.nist.gov/projects/mcspwg)
- [RFC 1918 — Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)
