---
title: "FedRAMP"
description: "米国連邦機関のクラウド調達のためのセキュリティ認可制度FedRAMPの概要、2026年のFedRAMP 20x改編の現況、分離リージョン、CMMC・DoD SRGを整理します。"
---

> 文書基準: 2026年9月

## 概要

:::note[前提知識と関連ドキュメント]
米国のクラウド規制全般は[米国ガイド](../../us/)、共同責任モデル・コンプライアンスの一般原則は[コンプライアンス](../../governance/compliance/)を先に参照してください。本ドキュメントは、米国連邦機関のクラウド調達認可制度であるFedRAMPに焦点を当てます。
:::

FedRAMP(Federal Risk and Authorization Management Program)は、米国連邦機関がクラウドサービスを調達する際にセキュリティ性を検証する政府全体共通の認可制度です。GSA(連邦調達庁)傘下のFedRAMP PMOが運営し、NIST SP 800-53の統制体系に基づいてクラウドサービスプロバイダー(CSP)のセキュリティ統制を評価・認可します。核心的な趣旨は「一度認可を受ければ複数機関で再利用」(Do Once, Use Many Times)であり、個々の機関がそれぞれセキュリティ審査を繰り返すことなく、FedRAMP認可を受けたサービスを再利用できるようにすることです。

FedRAMPは法的に民間企業への義務事項ではありませんが、連邦機関にSaaS/PaaS/IaaSを納入しようとするほぼすべてのクラウドサービスプロバイダーにとって必須の参入要件です。

## Moderate/High基準(従来体系)

FedRAMPは、FIPS 199の影響度分類に基づき、データの機密性・完全性・可用性が損なわれた場合の被害規模に応じてセキュリティ統制レベルを区分してきました。

| 区分 | 対象 | 特徴 |
| --- | --- | --- |
| **Low** | 損傷時の影響が限定的な公開情報システム | 統制数が最小 |
| **Moderate** | ほとんどの連邦機関業務システム、CUI(統制対象非分類情報)を含む | 商用SaaS/PaaSの標準目標基準 |
| **High** | 法執行、緊急サービス、金融システムなど、損傷時に深刻な影響 | 認可の難易度・コストが最高 |

商用クラウドサービスの大半はModerate基準で認可を取得し、High基準は国土安全保障省・司法省など機密性の高い機関システムに主に要求されます。

## 2026年のFedRAMP 20x改編現況(fedramp.gov公式基準)

:::caution
FedRAMP 20xは2027年1月1日現在も進行中の改編であり、情報が急速に変化します。以下は[fedramp.gov](https://www.fedramp.gov/)の公式ページおよびお知らせを基準に確認した内容であり、実際の導入検討時には必ずfedramp.govの最新のお知らせを直接再確認する必要があります。
:::

FedRAMPは、既存のLow/Moderate/High 3段階体系を自動化ベースの**FedRAMP 20x**プログラムへ移行中です。

- **Certification Classシステム**: Class A/B/C/Dの4段階のCertification Classシステムが、2026年2月25日に公開されたNTC-0004(政策文書)に基づき導入されました。注意すべき点は、Classがセキュリティレベルの代替ではなく、**評価・認証の範囲(提出資料・証拠共有・審査方式)を定義する分類**であることです — FedRAMPの公式文書は「ベースラインは評価・認証の範囲を定義するものであり、クラウドサービス全体の品質やセキュリティレベルを示すものではない」と明記しています。既存のRev5 Moderateレベルのシステム(CUIなど非公開の連邦データを扱う)は、実務上Class Cの経路へ移行するものとして案内されています。
- **2026 Consolidated Rules (CR26)**: 2026年の統合規則です。2027年1月1日から、適用範囲と個別の発効日に従って義務適用されます。認証パッケージはWord・ExcelテンプレートからJSONまたは任意のOSCALへ移すよう案内されています。
- **現在の運用状況(2027年1月1日時点)**: Class Aパイプラインは2026年8月3日、Class B・Cは8月31日に開設されました。fedramp.govはMarketplaceの認証サービス581件、FedRAMP 20x認証サービス51件を表示しています。数値は集計時点により変わります。
- **Class D(High相当)**: 20xページはClass Dをまだ提供しておらず、Phase 4で開発中で、2027年8月までに提供すると記しています。NTC-0023はClass Dパイロットが2027年1月に公式開始し、2027年6月まで続く予定だと記しています。2027年1月1日時点ではパイロット開始前です。Oracleは2026年10月27日、Oracle AI Database@AWS、@Azure、@Google CloudのFedRAMP Class D認証取得計画を発表しました。
- **Rev5終了スケジュール**: 新規Rev5認証の申請は2027年6月11日に終了します。既存のRev5認証は、別段の指示がない限り少なくとも2028年12月31日まで維持されます。

:::note
つまり2027年1月1日時点でも、新しい20xシステムと従来のRev5システムが並存しています。調達対象の機関・サービスがどちらのシステムで認可を受けているかは、[FedRAMP Marketplace](https://marketplace.fedramp.gov/)で個別に確認する必要があります。
:::

## 分離リージョン: GovCloud、Azure Government、Assured Workloads、OCI Government

FedRAMP HighおよびDoD要件を満たそうとするワークロードは、分離された政府リージョンまたは規制データ境界を使用する場合が多くあります。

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
| **IL4** | 統制対象非分類情報(CUI) | IL2を超えるアクセス人員は米国市民、米国国民、またはUS Person |
| **IL5** | 追加保護が必要なCUI、非分類の国家安全保障システム | IL4と同じ人員の国籍要件 |
| **IL6** | Secret以下の機密情報 | DoW専用・コミュニティ、または連邦コミュニティクラウドのみ対象 |

FedRAMP Moderateは非国家安全保障システムの最小セキュリティ基準であり、公開済みの非分類情報はFedRAMP Moderate承認クラウドに置けます。

## 実務上の示唆

- 米連邦SaaS市場に参入するにはFedRAMP認可が事実上必須条件であり、認可取得には相当な時間とコストがかかります。FedRAMP 20xはこのプロセスを自動化・短縮しようとする試みですが、2027年1月1日現在まだ過渡期にあるため、新規参入企業はどちらのシステム(Rev5 vs 20x)で認可を準備すべきか、fedramp.govの最新ガイドラインに基づいて判断する必要があります。
- スポンサー機関(Sponsoring Agency)の確保、米国内の法人・運営組織の構成、米国人中心の運用スタッフなど、組織的な参入障壁が技術的統制と同様に大きな課題となります。
- 直接認可を推進するよりも、すでにFedRAMP認可を取得したインフラ(GovCloud、Azure Governmentなど)上にSaaSを構築するか、認可を受けたパートナーとリセラー/OEM形態で協力することが、初期参入戦略としてよく活用されます。
- 防衛・航空宇宙サプライチェーンに参加する場合、FedRAMPとは別にCMMC認証が要求されることがあるため、対象契約の種類に応じて別途確認が必要です。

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
