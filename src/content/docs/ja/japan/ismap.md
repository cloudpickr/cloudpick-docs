---
title: "ISMAP（日本政府のクラウドセキュリティ評価）"
description: "政府情報システムのためのセキュリティ評価制度（ISMAP）の概要、登録プロセス、ISMAPとISMAP-LIUの区分、主要サービスの登録例と実務上の示唆をまとめます。"
---

> 文書基準: 2026年9月

## 概要

ISMAP（政府情報システムのためのセキュリティ評価制度、Information system Security Management and Assessment Program）は、日本の政府機関等が調達するクラウドサービスを事前に評価・登録する制度です。2020年6月に運用を開始しました。国家サイバー統括室（NCO）、デジタル庁、総務省、経済産業省が共管し、情報処理推進機構（IPA）が運用を支援します。NCOは2025年7月にNISCを改組して発足しました。

政府のクラウド利用に関する基本方針は、クラウド・バイ・デフォルト原則を採用しています。デジタル庁の2026年度ガバメントクラウド調達仕様書では、提供サービスにISMAPリストへの登録を求めています。

:::note
ISMAP登録には、制度に登録された監査機関による監査と、ISMAP運営委員会の決定が必要です。調達の原則と未登録サービスの利用に関する例外は、後述のセクションを参照してください。
:::

## 登録プロセス

ISMAPの登録は、おおむね以下の順序で進められます。

1. **対象サービスの決定** — 登録を申請するクラウドサービス（リージョン・サービス範囲を含む）を確定します。
2. **内部統制体制の構築・運用** — ISMAP管理基準（ガバナンス基準・マネジメント基準・管理策基準）に沿って社内のセキュリティ体制を構築し、実際に運用します。
3. **外部監査** — ISMAPに登録された監査機関から、管理基準への準拠状況について外部監査を受けます。
4. **登録申請** — 監査結果を含む書類をIPAに提出します。
5. **技術審査** — IPAが監査結果の内容を技術的に審査します。
6. **登録決定** — ISMAP運営委員会（ISMAP制度の最高意思決定機関）が最終的な登録の可否を決定します。申請受理から登録決定までは、原則として6か月以内を目標としています。

登録の維持には、有効期限までに更新申請を行う必要があります。期限内に申請すれば、運営委員会が更新を判断するまで登録は有効です。

### ISMAPとISMAP-LIU

ISMAP-LIU（ISMAP for Low-Impact Use）は、セキュリティリスクの小さい業務・情報を処理するSaaSを対象に、2022年11月に導入されました。

| 区分 | ISMAP | ISMAP-LIU |
| --- | --- | --- |
| **対象** | 主に機密性2情報を扱う政府情報システム向けクラウドサービス | 機密性2情報のうち影響度が低い用途で利用するSaaS |
| **審査項目** | ISMAP管理基準に沿ったセキュリティ統制と監査結果 | ISMAP管理基準に沿った統制と外部・内部監査の結果 |
| **監査範囲** | 適用される統制に対する登録監査機関の監査 | ガバナンス・マネジメント基準および重要な管理策の外部監査と、別途実施する内部監査 |
| **適合対象** | IaaS・PaaSおよび通常のISMAPを利用するSaaS | 業務と取扱情報の影響度が低いSaaS |

:::note
2025年4月1日にISMAP-LIUの事前申請が廃止されました。事業者は登録申請時に想定利用業務と取扱情報を届け出ます。また、2026年12月4日改定のISMAP・ISMAP-LIU登録規則では、登録・更新申請の様式1が改定され、旧様式に6か月間の経過措置が設けられました。
:::

## ハイパースケーラー・主要事業者の登録例

事業者が公表したサービス別の登録例です。現在の有効期間と対象範囲は、調達時に公式リストで確認してください。

| 事業者 | 登録例 | 備考 |
| --- | --- | --- |
| AWS | Amazon Web Services | サービスごとの対象範囲はAWSのコンプライアンス文書を参照 |
| Microsoft | Microsoft Azure, Dynamics 365, and Other Online Services | Office 365は別の登録例 |
| Google Cloud | Google Cloud Platform | Lookerは別の登録例 |
| Oracle | Oracle Cloud Infrastructure（OCI） | OracleはOCI PaaSとExadata Cloud@CustomerのISMAP対応も公表 |
| さくらインターネット | さくらのクラウド | 対象のリージョン・ゾーン・サービスはさくらの文書を参照 |
| Cloudflare | Cloudflareサービスの登録発表（2026年1月） | CDN・WAF・DDoS防御、Zero Trust、Workersなどを対象範囲として発表 |

:::caution
調達・設計時は [ISMAPクラウドサービスリスト](https://www.ismap.go.jp/csm?id=cloud_service_list) で対象サービス名と有効期間を確認し、登録時の言明対象範囲でリージョンと機能を確認してください。
:::

## 政府調達におけるISMAPリストの利用原則と例外

政府機関等は原則として、ISMAPまたはISMAP-LIUのリストからクラウドサービスを調達します。調達要件を満たすサービスがリストにないなど、やむを得ない場合には、調達機関の最高情報セキュリティ責任者の責任で制度の要求事項や管理基準を満たすことを確認する例外手続があります。

## 外資系企業・グローバルSaaSの日本公共調達における示唆

- **調達範囲の確認** — 発注機関、対象システム、利用目的に適用される条件を確認してください。
- **監査と審査の日程** — 申請受理後の審査期間とは別に、統制の運用と外部監査に必要な期間を計画してください。
- **ISMAP-LIUの活用** — 業務と取扱情報の影響度評価を確認し、低リスクSaaS向けの制度が該当するか判断してください。
- **申請言語と監査機関** — 提出書類、申請手続、運用支援機関との連絡には日本語が必要です。言明書の別添は日本語または英語で提出でき、英語の場合は参考和訳を求められることがあります。登録監査機関を選ぶ際にも言語対応を確認してください。
- **サービスごとの適用範囲** — 自社のSaaSと基盤となるIaaS・PaaSの登録範囲を、契約とアーキテクチャごとに確認してください。

## 参考資料

- [ISMAPポータル](https://www.ismap.go.jp/) — 登録サービス一覧・制度規程の原文
- [ISMAP制度概要（NISC・デジタル庁・総務省・経済産業省、2023年11月）](https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=4560318293da26102e57189dc7373c60)
- [ISMAP-LIU紹介資料（2025年4月1日）](https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=097c91ad8369fa10aa68c6a8beaad316)
- [内閣サイバーセキュリティセンター：政府情報システムのためのセキュリティ評価制度（ISMAP）](https://www.cyber.go.jp/policy/group/general/ismap.html)
- [AWS ISMAPコンプライアンスページ](https://aws.amazon.com/compliance/ismap/)
- [Microsoft ISMAPコンプライアンスページ](https://learn.microsoft.com/compliance/regulatory/offering-ismap)
- [Google Cloud ISMAP登録に関する発表](https://cloud.google.com/blog/ja/products/identity-security/google-cloud-completes-ismap-registration-for-looker)
- [Oracle Cloud Infrastructure ISMAP対応](https://www.oracle.com/jp/corporate/cloud-compliance/ismap/)
- [さくらのクラウド ISMAP案内](https://manual.sakura.ad.jp/cloud/ismap/index.html)
- [Cloudflare ISMAP登録発表（2026年1月）](https://www.cloudflare.com/press/press-releases/2026/cloudflare-successfully-completes-ismap-registration-to-support-japans/)
