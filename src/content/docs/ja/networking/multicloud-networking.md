---
title: "マルチクラウドネットワーク設計の基礎"
description: "マルチクラウドネットワークを始めるためのCIDR計画、クラウド間接続方式の比較、選定基準について説明します。"
---

> 文書基準: 2026年12月

:::note
トランジットアーキテクチャ、Egressコスト、DNS統合などの発展的な内容は[マルチクラウドネットワークアーキテクチャ](../../networking/multicloud-connectivity/)を参照してください。
:::

## なぜクラウド間ネットワーキングが重要か

マルチクラウド環境で最初に直面する技術的課題は「**クラウドAのワークロードはクラウドBのワークロードとどう通信するのか?**」です。単一ベンダー内であればVPCピアリングやプライベートリンクで簡単に解決できますが、ベンダーの境界を越えると、ネットワーク設計、コスト、セキュリティすべてが複雑になります。

## CIDR計画 — IP競合の防止

マルチクラウドの第一原則: **すべてのクラウドのVPC/VNet CIDRが重複してはいけません。**

IPが重複するとルーティングが不可能になり、後から変更しようとするとワークロードの再デプロイが必要になります。最初から全体のIPスペースを計画してください。

### 分割の原則

CIDR分割で重要なのは、特定のベンダーに特定のアドレス帯を割り当てるルールではなく、次の原則です。

- **重複させない** — すべてのクラウド・オンプレミスのアドレス帯が互いに重複しないよう、IPスペース全体を事前に分割します。
- **拡張余地の確保** — リージョン・環境（prod/dev）・ワークロードの増加を見込み、各領域に余裕のあるブロックを残します。
- **オンプレミスを含める** — ハイブリッド接続がある、または予定している場合は、オンプレミスのアドレス帯も計画に含めます。
- **一貫したサイズ単位** — 例えばベンダーごとに`/16`を割り当て、その中で`/24`サブネットに分割すると、管理と拡張が簡潔になります。

RFC 1918のプライベートアドレス帯（`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`）を上記の原則に従って分割します。以下は**一つの配置例**にすぎず、どのアドレス帯をどのベンダーに割り当てるかは組織の状況に応じて決めます。

| アドレス帯（例） | 配置（例） | 詳細分割（例） |
| --- | --- | --- |
| `10.0.0.0/8` | ベンダーA | `10.0.0.0/16`（prod）、`10.1.0.0/16`（dev） |
| `172.16.0.0/12` | ベンダーB | `172.16.0.0/16`（prod）、`172.17.0.0/16`（dev） |
| `192.168.0.0/16` | ベンダーC / その他 | `192.168.0.0/20`、`192.168.16.0/20` |

:::note
アドレス帯はサイズが異なるため（`/8` > `/12` > `/16`）、最も多くのサブネット・リージョンが必要な領域に大きなアドレス帯を配置するよう調整してください。
:::

### 注意事項

- Google CloudはVPCがグローバルであるため、リージョンごとにサブネットが異なればよいだけです
- Azure VNetはリージョン単位であるため、リージョンごとに別々のCIDR割り当てが必要

## クラウド間接続方式

### Site-to-Site VPN

最も迅速に始められる方法です。インターネットを通じてIPsecトンネルを構成します。

| 項目 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **サービス名** | Site-to-Site VPN | VPN Gateway | Cloud VPN | Site-to-Site VPN |
| **最大帯域幅** | 5 Gbps（大容量トンネル、標準1.25 Gbps） | 10 Gbps（VpnGw5AZ） | 3 Gbps（HA VPN） | インターネット回線依存（複数トンネルECMP拡張） |
| **HA構成** | 2トンネルを標準提供 | Active-Activeモード | HA VPN（99.99% SLA） | 冗長トンネルを推奨 |
| **コスト（例）** | $0.05/h（標準、US基準） + Egress | 時間課金 + Egress（SKU・リージョンごとに異なる） | $0.05～$0.075/h（トンネルあたり） + Egress | VPN接続無料 + Egress（月10TB無料） |

> 上記の数値は文書作成時点のものであり、変更される可能性があります。最新の価格は各ベンダーの公式価格表をご確認ください。

**AWS ↔ Google Cloud接続例:**
1. AWSでCustomer Gateway（Google Cloudの外部IP） + VPN Connectionを作成
2. Google CloudでExternal VPN Gateway（AWSの外部IP） + HA VPNトンネルを作成
3. BGPで経路交換（AWS ASN: 64512、Google Cloud ASN: 65001など）

:::note
**使用場面:** 帯域幅1Gbps以下、迅速なPoC、コストに敏感な環境
:::

### 専用接続（Dedicated Interconnect）

物理的な専用回線で接続します。遅延が低く帯域幅も大きいですが、設置に数週間かかります。

| 項目 | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **サービス名** | Direct Connect | ExpressRoute | Cloud Interconnect | FastConnect |
| **最大帯域幅** | 400 Gbps（一部ロケーション） | 400 Gbps（ExpressRoute Direct、一部ロケーション） | 400 Gbps（バンドル最大3.2 Tbps） | 400 Gbps |
| **接続拠点（PoP）** | ベンダー別IX/コロケーション。国ガイドを参照 | 同一 | 同一 | 同一 |
| **最小契約期間** | なし（ポート時間課金） | なし（月額従量課金、パートナー契約は別途） | なし | なし（ポート時間課金） |
| **Egress割引** | 通常インターネット比割引（リージョンごとに異なる） | Metered/Unlimited選択（Unlimited・Local込み） | 通常比割引 | プライベートVCのデータ転送無料（$0） |

> 上記の数値は文書作成時点のものであり、変更される可能性があります。最新の価格は各ベンダーの公式価格表をご確認ください。

:::note
**Azure ExpressRouteの特異点:** Unlimited DataプランまたはLocal回線を選択するとEgress料金が回線料金に含まれるため、大量のデータ移動時にコスト予測の面で有利な場合があります。
:::

### Cloud Exchange（Megaport、Equinix Fabric）

Cloud Exchangeは1本の物理接続で複数のクラウドに同時接続できるサービスです。複数のクラウドを同時に接続する際に運用効率が高い方式です。

```mermaid
graph LR
    AWS[AWS DX] --> IX[Cloud Exchange · IX]
    Azure[Azure ER] --> IX
    GCP[Google Cloud CI] --> IX
    OCI[OCI FC] --> IX
```

**Cloud Exchangeの選択肢（グローバル）:**
- **Megaport**、**Equinix Fabric** — 多数のリージョンにPoP。対象国のローカルPoPの有無は国ガイドで確認
- 国別ローカルIXは各国ガイドを参照してください

:::note
**使用場面:** 3つ以上のクラウドを接続する場合、オンプレミスも併せて接続する場合
:::

### 接続方式の選定ガイド

| 基準 | Site-to-Site VPN | 専用接続（DX/ER/CI/FC） | Cloud Exchange |
| --- | --- | --- | --- |
| **帯域幅** | 1～5 Gbps（トンネルあたり） | 10～400 Gbps | 1～10 Gbps |
| **レイテンシ** | インターネット経由（変動あり） | 専用回線（安定） | 専用回線（安定） |
| **構築時間** | 数分～数時間 | 数週間～数か月 | 数日～数週間 |
| **初期コスト** | 低い | 高い（ポート費、回線費） | 中程度 |
| **月間データ転送量** | < 1TB | > 5TB | 1～5TB |
| **接続対象** | 1:1（クラウド2つ） | 1:1 | 1:N（複数クラウド同時） |
| **適した状況** | PoC、小規模、迅速な開始 | 大容量、安定性必須、本番環境 | 3つ以上のクラウド接続、柔軟性 |

## 設計時のチェックリスト

- [ ] すべてのクラウド/オンプレミスのCIDRが重複していないか?
- [ ] 接続方式（VPN vs 専用接続 vs Cloud Exchange）を帯域幅/コスト基準で選択したか?
- [ ] Egressコストを月単位で見積もったか?
- [ ] DNS条件付きフォワーディングによりクロスクラウドの名前解決が可能か?
- [ ] ハブ障害時の代替経路（フェイルオーバー）はあるか?
- [ ] セキュリティグループ/ファイアウォールルールがクラウド間トラフィックを許可しているか?

## よくある間違い

- **CIDR計画なしに各クラウドでデフォルトVPCを使用** — IPアドレス帯が重複し、後から接続できなくなります。最初から全体のIPスペースをベンダー別に分割計画してください。
- **PoCで使用したVPNをそのまま本番環境に使用** — 帯域幅不足やインターネット経由の遅延変動により障害が発生します。月1TB以上であれば専用接続を検討してください。
- **セキュリティグループ/ファイアウォールでクラウド間トラフィックを許可していない** — VPN/専用接続を構成しても、両側のファイアウォールルールがなければ通信できません。

## 関連ドキュメント

トランジットアーキテクチャパターン、Egressコストの詳細比較、DNS統合戦略については以下の文書で扱います。

- [マルチクラウドコネクティビティ（発展編）](../../networking/multicloud-connectivity/)

## 参考資料

### AWS

- [AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html)

### Azure

- [Azure ExpressRoute](https://learn.microsoft.com/azure/expressroute/expressroute-introduction)

### Google Cloud

- [Google Cloud Interconnect](https://cloud.google.com/network-connectivity/docs/interconnect/concepts/overview)

### OCI

- [OCI FastConnect](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/fastconnect.htm)

### 標準・相互接続

- [RFC 1918 — Address Allocation for Private Internets](https://datatracker.ietf.org/doc/html/rfc1918)
- [Megaport](https://www.megaport.com/) — グローバル Cloud Exchange
- [Equinix Fabric](https://www.equinix.com/product-solutions/connectivity/fabric) — グローバル Cloud Exchange。国別IXは各国ガイドを参照
