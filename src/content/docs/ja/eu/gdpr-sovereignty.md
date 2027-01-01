---
title: "GDPRとデータ主権"
description: "GDPRの域外移転体系、EU Data Boundary、ソブリンクラウドオプションの比較とEUCS認証スキームの動向を整理します。"
---

> 文書基準: 2026年10月

## 概要

:::note[前提知識と関連ドキュメント]
EUのクラウド規制全般は[EUガイド](../../eu/)、データ保護の一般原則は[データ保護](../../security/data-protection/)を先に参照してください。本ドキュメントは、GDPRの域外移転体系とソブリンクラウドのオプションに焦点を当てます。
:::

GDPR（General Data Protection Regulation、EU一般データ保護規則）は、2018年の施行以降も進化を続けています。近年の変化は、法文自体よりも**「個人データが物理的にどこで、誰によって処理されるか」** という要求が強化される方向で現れています。本文書は、グローバル企業がEUへクラウドワークロードを拡張したり、EU顧客データを処理したりする際に直面する域外移転体系と、これを背景に登場した「ソブリンクラウド（Sovereign Cloud）」オプションについて整理します。

## GDPR域外移転体系

GDPR第5章（Chapter V）は、EU域外への個人データ移転に対して別途の保護措置を要求しています。実務で用いられる主なメカニズムは以下のとおりです。

| メカニズム | 説明 |
| --- | --- |
| **十分性認定（Adequacy Decision）** | EU欧州委員会が特定国の個人データ保護水準をGDPRと同等と認めた場合、その国への移転には追加の保護措置が不要 |
| **標準契約条項（SCC、Standard Contractual Clauses）** | 十分性認定のない国へ移転する際に契約当事者間で締結する、EU欧州委員会承認の標準条項。2021年改訂版が現行基準 |
| **BCR（Binding Corporate Rules）** | 多国籍企業グループ内部の移転に適用される拘束力のある社内規則 |

### 主な十分性認定の現況（日本、韓国、英国、米国DPFなど）

EU欧州委員会は日本（2019年）、韓国（2021年12月）、英国（2025年12月更新）、スイス、カナダ（商業組織）、米国（EU-US Data Privacy Framework、2023年）、ブラジル（2026年1月）など主要な貿易相手国に対して**十分性認定**を採択しています。

:::caution
**十分性認定は原則としてEU域内から当該国への移転（EU→対象国）方向に適用されます。** つまり、EUから十分性認定国へ個人データを移転する際にはSCCなどの別途の保護措置なしに移転が可能ですが、逆方向で非EU企業がEU居住者の個人データを直接収集・処理する場合（GDPR第3条の域外適用対象）には、GDPR自体の遵守義務が別途適用されます。十分性認定はGDPR遵守義務そのものを免除するものではありません。
:::

グローバル企業がEUリージョンのクラウドを利用してEU顧客データを処理したり海外へ転送したりする場合、移転方向にかかわらず、ベンダーとの契約（DPA、Data Processing Addendum）にSCCが含まれているか、そしてベンダーが提供するリージョン・ガバナンスオプションが自社のデータ分類要件を満たすかを確認する必要があります。

## EU Data Boundary

**EU Data Boundary**は、Microsoftが推進してきたデータレジデンシー強化のイニシアチブで、EU・EFTA顧客のデータをEU/EFTA域内でのみ保存・処理することを目標としています。

- **2023年1月**: 第1段階 — Microsoft 365、Dynamics 365、Power Platform、Azureなど中核クラウドサービスの顧客データをEU/EFTA域内で保存・処理
- **2024年1月**: 第2段階 — 仮名化された個人データ（pseudonymized personal data）までEU/EFTA域内の保存・処理に拡張
- **2025年2月26日**: 第3段階（完成） — サポートログ、ケースノートなど**プロフェッショナルサービスデータ**（Professional Services Data）までEU/EFTA域内保存に拡張完了を発表（ただし、グローバルセキュリティ対応など制限された例外転送は文書化された条件の下で残っています）

他のベンダーも同様の方向でリージョン内データ処理の保証を拡大していますが、「EU Data Boundary」という名称と範囲（プロフェッショナルサービスデータを含む）はMicrosoft固有のイニシアチブです。他ベンダーのEUリージョンデータレジデンシー保証範囲は、各ベンダーの契約文書（DPA）で個別に確認する必要があります。

## ソブリンクラウドオプションの比較

データ保存場所にとどまらず、**運用要員・管理アクセス・緊急時の法的管轄**までEU域内に制限しようとする需要に対応し、主要ベンダーは以下のような「ソブリンクラウド」オプションを運用・発表しています。

| ベンダー | オプション | 形態 | 現状 |
| --- | --- | --- | --- |
| **AWS** | European Sovereign Cloud | 独立リージョン（物理的・論理的に既存のAWSリージョンと分離） | 2026年1月15日に正式リリース（GA）、ドイツ・ブランデンブルクが最初のリージョン（78億ユーロ超の投資を発表）。2026年10月24日にEU域外インフラから遮断した独立運用演習を完了。ベルギー・オランダ・ポルトガルにソブリンLocal Zoneを拡張計画 |
| **Microsoft** | Microsoft Sovereign Cloud（Bleu・Delos Cloudを含む） | ソブリンパブリック・プライベートクラウドおよびパートナー運用ナショナルパートナークラウド | Bleu（フランス、Orange・Capgemini合弁）はSecNumCloud認証を目標、Delos Cloud（ドイツ、SAP子会社）は2026年10月に独自運用へ移行・Microsoftアクセス遮断およびISO/IEC 27001認証取得を完了。2025年11月に相互支援協定を締結。別途、Microsoftはスイスの安全な保管庫にコードバックアップを保管し、欧州パートナーにアクセス・利用の法的権利を提供すると約束（2025年4月 European Digital Commitments） |
| **OCI** | EU Sovereign Cloud | 物理的に分離されたEU専用リージョン | 2023年6月から運用中、フランクフルト・マドリードリージョン。EU法人・EU居住スタッフのみが運用、商用OCIと比べ追加料金なし |
| **Google Cloud** | 主権パートナーシップ（T-Systems・Thales/S3NS・Proximus） | パートナー企業運用リージョン | ドイツはT-Systems・Thales、フランスはThales子会社S3NS（PREMI3NS、SecNumCloud 3.2取得、2025年12月）、ベルギー・ルクセンブルクはProximusと協力。ドイツThales（Thales Secure Cloud Deutschland）とのGoogle Cloud Dedicatedは2026年12月にベルリン・ブランデンブルクで運用移管・アーリーアクセスを開始（2027年GA目標） |

:::note
「ソブリンクラウド」はベンダーごとに定義と範囲が異なります — データ保存場所のみを保証する水準から、運用要員・鍵管理・緊急時の法的アクセス権まで含む水準まで幅広くあります。導入前に、各ベンダーが具体的に何をEU域内に制限しているのか（保存 vs 処理 vs 運用アクセス vs ガバナンス）を契約文書で確認する必要があります。
:::

## EUCS認証スキームの流動性

**EUCS**（European Cybersecurity Certification Scheme for Cloud Services）は、ENISAが主導するクラウドサービス共通セキュリティ認証体系で、本来はクラウドベンダーのセキュリティ水準をEU全域で相互承認可能な等級（Basic/Substantial/High）に標準化することを目的としていました。

:::caution
**EUCSはまだ最終採択されていない候補スキーム（candidate scheme）であり、「主権性（Sovereignty）要件」の扱いも関連立法パッケージと連動して進行中です。**

- 初期草案は、最高等級（High+）認証にEU域外企業の持分・支配構造の排除（immunity）要件を含んでいました。
- 2023年の改訂草案はこれを緩和し、High+等級でのみデータローカライゼーションを要求し、「信頼できる域外クラウド提供者」認証の可能性を残しました。
- 2026年1月20日にEU欧州委員会が発表した**Cybersecurity Act 2（CSA2）改正案**は、認証を技術的サイバーセキュリティ保証の手段と位置づけ、主権性や非技術的リスクはICTサプライチェーンセキュリティ枠組みおよび今後の**Cloud and AI Development Act（CADA）** で補完する方向性を示しています。この立法文脈の下でEUCS・EU5Gスキームの作業が再開される見込みです。
- EUCSの最終採択時期と詳細要件は依然として確定していないため、**最新の確定状況はENISA・EU欧州委員会の公式発表を通じて別途確認が必要です。**
:::

EUCSは現行枠組みでは任意（voluntary）の認証ですが、**NIS2指令第24条**は加盟国に対し、必須・重要機関へ欧州サイバーセキュリティ認証スキーム（今後採択されるEUCSなど）の認証を受けたICTサービスの利用を義務づけられる権限を付与しています。別途、**Data Act（Regulation (EU) 2023/2854、2024年1月発効・2025年9月12日適用開始）** はクラウド切り替えおよび非個人データへの違法な域外政府アクセス防止要件を定めており、両法令とも今後のEUクラウド調達・契約要件に直接影響します。

## アーキテクチャへの示唆

- **データ分類から始める**: どのデータがEU域内での保存・処理義務の対象なのか（公共調達要件、契約上の要求、自社のリスクポリシー）をまず分類したうえで、リージョン・ベンダーオプションを決定します。
- **ソブリンオプションはコスト・機能のトレードオフを伴う**: ソブリンリージョンは一般商用リージョンと比べてサービス提供範囲が限定的だったり、新機能の反映が遅れたりする場合があります。必須要件でなければ、一般EUリージョン+強化されたガバナンス（暗号化、アクセス透明性ログ）で十分な場合が多いです。
- **DPA・契約書のレビューがリージョン選択と同じくらい重要**: SCCの有無、下位処理者（sub-processor）一覧、緊急時アクセス条項を契約文書で直接確認します。
- **EUCSなど流動的な規制を「確定前提」で設計しない**: 最終的に確定していない認証要件をアーキテクチャの必須前提条件とするのではなく、確定時に切り替え可能な余地を残しておきます。
- **ソブリンランディングゾーン設計との連携**: EUデータレジデンシー・処理管轄要件をランディングゾーンのガードレールに反映する具体的なパターンについては、[ランディングゾーン — ソブリンランディングゾーン](../../governance/landing-zone/#ソブリンランディングゾーン-sovereign-landing-zone)を参考にしてください。

## 参考資料

- [EUR-Lex — GDPR (Regulation (EU) 2016/679)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [EU欧州委員会 — 十分性認定Q&A（韓国）](https://ec.europa.eu/commission/presscorner/detail/en/qanda_21_6916)
- [EU欧州委員会 — データ保護十分性認定リスト](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en)
- [EDPB — 韓国十分性認定草案意見（Opinion 32/2021）](https://www.edpb.europa.eu/documents/adequacy/opinion-322021-regarding-the-european-commission-draft-implementing-decision_en)
- [EU欧州委員会 — Cybersecurity Package Q&A（2026.1）](https://digital-strategy.ec.europa.eu/en/faqs/cybersecurity-package-questions-answers)
- [Microsoft — EU Data Boundary完成発表（2025.2）](https://blogs.microsoft.com/on-the-issues/2025/02/26/microsoft-completes-landmark-eu-data-boundary-offering-enhanced-data-residency-and-transparency/)
- [AWS — European Sovereign Cloudリリース発表（2026.1）](https://press.aboutamazon.com/aws/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe)
- [AWS Security Blog — European Sovereign Cloud独立運用演習の結果（2026.11）](https://aws.amazon.com/blogs/security/inside-a-successful-aws-european-sovereign-cloud-exercise-to-demonstrate-independent-operation/)
- [Microsoft — 欧州主権ソリューション発表（2025.6）](https://blogs.microsoft.com/blog/2025/06/16/announcing-comprehensive-sovereign-solutions-empowering-european-organizations/)
- [Delos Cloud — 独自運用移行・ISO 27001認証およびパートナーシップ発表](https://www.deloscloud.de/about-us/news.html)
- [Google Cloud — Sovereign Cloud](https://cloud.google.com/sovereign-cloud)
- [Google Cloud Blog — ドイツThalesソブリンクラウド運用移管発表（2026.12）](https://cloud.google.com/blog/products/identity-security/advancing-sovereign-hyperscaler-innovation-in-germany)
- [Oracle — Oracle EU Sovereign Cloudドキュメント](https://docs.oracle.com/en-us/iaas/Content/sovereign-cloud/eu-sovereign-cloud.htm)
- [Oracle — Cloud Compliance](https://www.oracle.com/corporate/cloud-compliance/)
