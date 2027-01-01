---
title: "FedRAMP"
description: "米国連邦機関のクラウド調達のためのセキュリティ認可制度FedRAMPの概要、2026年のFedRAMP 20x改編の現況、分離リージョン、CMMC・DoD SRGを整理します。"
---

> 文書基準: 2026年9月

## 概要

:::note[前提知識と関連ドキュメント]
米国のクラウド規制全般は[米国ガイド](../../us/)、共同責任モデル・コンプライアンスの一般原則は[コンプライアンス](../../governance/compliance/)を先に参照してください。本ドキュメントは、米国連邦機関のクラウド調達認可制度であるFedRAMPに焦点を当てます。
:::

FedRAMP(Federal Risk and Authorization Management Program)は、米国連邦機関がクラウドサービスを評価・認可する政府全体のプログラムです。GSAがFedRAMP PMOを運営します。2023年5月、FedRAMPはNIST SP 800-53 Revision 5に合わせたセキュリティベースラインを発表しました。公式案内は、セキュリティパッケージを一度審査して政府全体で再利用できると説明します。

FedRAMP要件は適用対象の連邦クラウドサービスに適用されます。民間企業に対する一般的な義務ではありません。

## Moderate/High基準(従来体系)

FIPS 199は、機密性・完全性・可用性の喪失による潜在的影響をLow、Moderate、Highに区分します。FedRAMP Rev5は、この影響度に合わせたベースラインを用いてきました。

| 区分 | 潜在的影響 | ベースライン |
| --- | --- | --- |
| **Low** | 限定的な悪影響 | LowおよびLI-SaaS |
| **Moderate** | 深刻な悪影響 | Moderate |
| **High** | 深刻または壊滅的な悪影響 | High |

Certification Classはこの影響度と緩やかに対応するだけで、Classと影響度の間に直接の対応はありません。

## 2026年のFedRAMP 20x改編現況(fedramp.gov公式基準)

:::caution
FedRAMP 20xは2027年1月1日現在も進行中の改編であり、情報が急速に変化します。以下は[fedramp.gov](https://www.fedramp.gov/)の公式ページおよびお知らせを基準に確認した内容であり、実際の導入検討時には必ずfedramp.govの最新のお知らせを直接再確認する必要があります。
:::

FedRAMPは、既存のベースライン表示をCertification Classに変え、自動化ベースの**FedRAMP 20x**認証経路を拡大しているところです。

- **Certification Classシステム**: Class A/B/C/Dの4段階のCertification Classシステムが、2026年2月25日に公開されたNTC-0004(政策文書)に基づき導入されました。注意すべき点は、Classがセキュリティレベルの代替ではなく、**クラウドサービス提供者が供給する保証情報の水準を示す分類**であることです。FedRAMPの公式文書は、ベースラインが評価・認証の範囲を定義するものであり、クラウドサービス全体の品質やセキュリティを示すものではないと記しています。NTC-0004は、Rev5ではClass Cが既存のModerateベースラインを、Class Dが既存のHighベースラインを含むと記しています。
- **2026 Consolidated Rules (CR26)**: 2026年の統合規則です。2027年1月1日から、適用範囲と個別の発効日に従って義務適用されます。認証パッケージはWord・ExcelテンプレートからJSONまたは任意のOSCALへ移すよう案内されています。
- **現在の運用状況(2027年1月1日時点)**: Class Aパイプラインは2026年8月3日、Class B・Cは8月31日に開設されました。fedramp.govはMarketplaceの認証サービス581件、FedRAMP 20x認証サービス51件を表示しています。数値は集計時点により変わります。
- **Class D(High相当)**: 20xページはClass Dをまだ提供しておらず、Phase 4で開発中で、2027年8月までに提供すると記しています。NTC-0023はClass Dパイロットが2027年1月に公式開始し、2027年6月まで続く予定だと記しています。2027年1月1日時点ではパイロット開始前です。Oracleは2026年10月27日、Oracle AI Database@AWS、@Azure、@Google CloudのFedRAMP Class D認証取得計画を発表しました。
- **Rev5終了スケジュール**: 新規Rev5認証の申請は2027年6月11日に終了します。既存のRev5認証は、別段の指示がない限り少なくとも2028年12月31日まで維持されます。

:::note
つまり2027年1月1日時点でも、新しい20xシステムと従来のRev5システムが並存しています。調達対象の機関・サービスがどちらのシステムで認可を受けているかは、[FedRAMP Marketplace](https://marketplace.fedramp.gov/)で個別に確認する必要があります。
:::

## 分離リージョン: GovCloud、Azure Government、Assured Workloads、OCI Government

FedRAMP HighとDoD要件が必要なワークロードは、分離された政府リージョンまたは規制データ境界を検討します。

| リージョン | 特徴 |
| --- | --- |
| **AWS GovCloud (US)** | FedRAMP High、DoD SRG IL2/4/5、ITAR/EAR、CJISに対応。米国内の分離リージョンで、AWSの管理アクセスは米国市民権者に限定。アカウント所有者は米国内の事業体であり、US Person(市民または有効な永住権者)である必要あり |
| **Azure Government** | 商用Azureと物理的に分離。顧客データにアクセスできるスタッフは米国市民権の確認を受ける。FedRAMP High、DoD IL2/4/5、CJIS、ITARに対応 |
| **Google Assured Workloads** | 専用の物理インフラの代わりに、商用Google Cloud上でデータ所在・アクセス・人員統制を適用。規制データ境界としてFedRAMP Moderate・HighとIL2、IL4、IL5を提供 |
| **OCI Government Cloud** | US Gov East(Ashburn)とUS Gov West(Phoenix)でFedRAMP HighとDISA Impact Level 4の認可を取得。Oracleは2026年10月27日、マルチクラウドAI DatabaseサービスのFedRAMP Class D認証取得計画を発表しており、取得は確認されていない |

## CMMCおよびDoD SRG Impact Level

**CMMC**(Cybersecurity Maturity Model Certification)は、国防サプライチェーン契約業者によるFCI・CUIの保護を評価する制度です。32 CFR Part 170は2024年12月16日に発効し、Level 1自己評価、Level 2自己評価またはC3PAO評価、Level 3 DIBCAC評価を定めています。

- **Level 1**: FCI保護のためのFAR 52.204-21の15要件。現行案内は年1回の自己評価です。
- **Level 2**: CUI保護のためのNIST SP 800-171 Revision 2の110要件。現行案内は3年ごとの自己評価です。
- **Level 3**: NIST SP 800-172から選定した要件とDIBCAC評価。2027年1月1日現在、Phase 1で一時停止中のため契約要件ではありません。

DFARS 252.204-7021は2025年11月10日のDFARS変更で施行されました。Department of Warは2026年7月13日にPhase II要件を即時停止し、プログラムはPhase 1で一時停止され、Level 1・Level 2の自己評価のみを要求できます。**正確な施行段階は契約時点で必ず再確認が必要です。**

**DoD Cloud Computing SRG Impact Level**は、国防情報の機密度に応じてクラウド環境を区分します。2026年6月30日時点の概要はImpact Level 2、4、5、6を用います。

| Impact Level | 対象情報 | インフラ・人員要件 |
| --- | --- | --- |
| **IL2** | 非統制の非分類情報 | 非国家安全保障システムの最小基準はFedRAMP Moderate |
| **IL4** | 統制対象非分類情報(CUI) | 人員条件は現行のCloud Computing SRGで確認 |
| **IL5** | 追加保護が必要なCUI、非分類の国家安全保障システム | 人員条件は現行のCloud Computing SRGで確認 |
| **IL6** | Secret以下の機密情報 | DoW専用・コミュニティ、または連邦コミュニティクラウドのみ対象 |

FedRAMP Moderateは非国家安全保障システムの最小セキュリティ基準であり、公開済みの非分類情報はFedRAMP Moderate承認クラウドに置けます。

## 実務上の示唆

- 適用対象の連邦クラウドサービスを提供する場合は、FedRAMP Certificationの経路を確認します。2027年1月1日現在、Rev5と20xが並存するため、準備する経路はfedramp.govの最新案内で判断します。
- 提出経路、機関顧客の要件、政府リージョンごとのアカウント・人員条件は、契約とfedramp.govで個別に確認します。
- 直接認証を進める前に、すでにFedRAMP Certificationを受けたインフラ上の構成や、認証パートナーとの協力可否を検討します。
- 国防サプライチェーン契約では、FedRAMPとは別にCMMCが求められるかを契約時点で確認します。

## 参考資料

- [FedRAMP公式サイト](https://www.fedramp.gov/)
- [FedRAMP Marketplace](https://marketplace.fedramp.gov/)
- [FedRAMP 20xプログラム](https://www.fedramp.gov/20x/)
- [FedRAMPアップデートのお知らせ](https://www.fedramp.gov/blog/)
- [AWS GovCloud (US)コンプライアンス](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-compliance.html)
- [Azure Government公式ページ](https://azure.microsoft.com/en-us/explore/global-infrastructure/government/)
- [Google Cloud Assured Workloads概要](https://cloud.google.com/assured-workloads/docs/overview)
- [DoD Cloud Computing SRG文書ライブラリ](https://www.cyber.mil/dccs/dccs-documents/)
- [CMMC公式情報 (DoD CIO)](https://dodcio.defense.gov/CMMC/About/)
- [Oracle — Multicloud AI DatabaseサービスのFedRAMP Class D認証推進発表 (2026.10)](https://www.oracle.com/news/announcement/ai-world-oracle-plans-to-expand-multicloud-ai-database-services-to-us-government-and-public-sector-workloads-2026-10-27/)
