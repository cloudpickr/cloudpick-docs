---
title: "MTCS（マルチティア・クラウドセキュリティ標準）"
description: "シンガポールMTCS（SS 584）クラウドセキュリティ標準の等級体系、運営機関、ハイパースケーラーの認証状況、金融業界の追加要件を整理します。"
---

> 文書基準: 2026年10月

## 概要

MTCS（Multi-Tier Cloud Security、マルチティア・クラウドセキュリティ）は、シンガポール標準 **SS 584** として制定されたクラウドセキュリティ認証制度です。IT Standards Committee（ITSC）の下でクラウドサービスプロバイダー（CSP）向けに開発され、2013年の公表時点では複数のセキュリティ等級を扱う世界初のクラウドセキュリティ標準として紹介されています。情報通信メディア開発庁（Infocomm Media Development Authority、IMDA）が認証制度と認証済みサービス一覧を案内します。

2013年の初公表とその後の改定を経て、現行標準は **SS 584:2026** です。シンガポール標準eShopはSS 584:2026の状態をCurrentとして掲載し、担当委員会をInformation Technology Standards Committeeと表示しています。IMDAはSS 584:2020がSS 584:2026に置き換えられたと案内し、2020年版の認証を持つCSPには認証機関へ移行時期と方法を確認するよう求めています。2026年版はクラウド技術の進展と最近のセキュリティ・レジリエンス上のリスクを反映しています。

認証審査は、シンガポール認定評議会（Singapore Accreditation Council、SAC）がMTCS認証制度について認定した認証機関（Certifying Body、CB）が実施します。IMDAはMTCS認証の有効期間が3年で、毎年サーベイランス審査を受けると案内しています。

:::note
MTCSは、法律で一律に強制される単一の参入規制というよりも、**公共調達および金融業界のベンダーデューデリジェンスで求められることがある要件**として機能する国家標準（SS 584）に基づく認証体系です。政府クラウドのホスティング基盤であるGCC（Government on Commercial Cloud）はGovTechが運営します。調達公告ごとに求められる認証と範囲が異なり得るため、個別の入札条件を確認する必要があります。
:::

## 等級区分（Level 1〜3）

| 等級 | 対象 | 特徴 |
| --- | --- | --- |
| **Level 1** | 基本的なセキュリティ要件が必要なクラウドサービス | 基本的なセキュリティ要件を扱う等級 |
| **Level 2** | より厳格なセキュリティ統制が必要な組織 | より厳格なセキュリティ統制を求める等級 |
| **Level 3** | 高いセキュリティ水準と業務重要度について特定の要件がある組織 | 高いセキュリティ水準と業務重要度を扱う等級 |

3つの等級はサービス種別（例: IaaS）とともに付与されます。ベンダーが自社サービスの一部だけを特定等級で認証している場合があるため、導入検討時には等級だけでなく **認証範囲（どのサービス・リージョンが含まれるか）** を確認する必要があります。

## IMDA運営体制

- **ITSC** の下でSS 584標準が開発・改定され、IMDAがMTCS認証制度と認証済みサービス一覧を案内します。
- **SAC** がMTCS認証制度について審査を行う認証機関（CB）を認定します。
- 認証取得後は **3年の有効期間と毎年のサーベイランス審査** によって認証状態を維持します。
- IMDAは、SAC認定の認証機関が発行したMTCS認証済みクラウドサービスの一覧と認証書を公式ウェブサイトに掲載します。IMDAは、一覧への掲載を希望するCSPに対し、認証書の写しと記入・署名済みのMTCS CSP自己開示書（Self-Disclosure Form）の提出を案内しています。

## ハイパースケーラー認証状況（2027年1月時点）

| ベンダー | 認証等級 | 備考 |
| --- | --- | --- |
| AWS | Level 3 | IMDA一覧にAmazon Web ServicesのIaaS・PaaS・SaaSがLevel 3として掲載されている。AWSは、シンガポールでMTCS Level 3を取得した最初のグローバルCSPであると案内している。掲載認証書はSS 584:2020基準であり、認証範囲にアジアパシフィック（シンガポール）、アジアパシフィック（ソウル）、米国の一部リージョンが含まれる |
| Microsoft Azure | Level 3 | IMDA一覧にMicrosoft Azure services using IaaS modelとDynamics 365 services using SaaS modelがLevel 3として掲載されている。現行一覧にはAzure PaaSの行とMicrosoft 365（Office 365）単独の行はない |
| Google Cloud | Level 3 | IMDA一覧にGoogle Cloud ServicesおよびGoogle WorkspaceのIaaS・PaaS・SaaS認証書が掲載されている。Googleは、Google CloudおよびGoogle Workspaceのサービス・データセンターサイトの一部を対象にLevel 3認証を取得したと案内している |
| Oracle Cloud Infrastructure（OCI） | Level 3 | IMDA一覧にOracle Cloud InfrastructureとOracle Cloud ApplicationsがLevel 3として掲載されている。OCI認証書の対象リージョンは日本中部（大阪）、日本東部（東京）、シンガポール、シンガポール西部である。Oracle Cloud Applicationsの認証書は2025年10月28日発行、2028年10月27日期限で、Fusion・HCM・SCM・ERP・Sales and Service・EPMを範囲に含む |

主要ハイパースケーラー4社はいずれも、IMDA一覧にLevel 3認証サービスが掲載されています。ただし認証範囲はベンダーごとに異なり、現在掲載されている認証書はSS 584:2020を基準とする場合があるため、実際に利用するサービスとリージョンが認証書の範囲に含まれるか、およびSS 584:2026への移行状況を契約前に確認する必要があります。

## 金融業界の追加要件

シンガポールの金融業界でクラウドを導入するには、MTCS認証だけでは足りず、シンガポール通貨庁（Monetary Authority of Singapore、MAS）が示す別のフレームワークも満たす必要があります。

- **MAS TRMガイドライン（Technology Risk Management Guidelines）** — 2021年1月18日に発行された技術リスク管理の指針で、金融機関の技術リスクガバナンスとIT・サイバーのレジリエンスを案内します。法的拘束力のある通達（Notice）とは別のガイドラインです。
- **MASサイバー衛生通達** — MAS Notice 655は2024年5月10日付で取り消されました。銀行にはNotice FSM-N06、マーチャントバンクにはNotice FSM-N12が2024年5月10日から適用され、管理者アカウントの保護、セキュリティパッチ、基準となるセキュリティ設定、ネットワークセキュリティ機器、マルウェア対策、ユーザー認証の強化を求めます。
- **OSPAR（Outsourced Service Provider's Audit Report）** — シンガポール銀行協会（Association of Banks in Singapore、ABS）のガイドラインに基づき、外部監査人がアウトソーシングサービス提供者の統制を検証した報告書です。ABSはガイドラインVersion 2.0を2024年3月25日に更新したと掲載しています。ABSのFAQは、監査期間が2025年1月1日以降に始まるOSPARはVersion 2.0に沿って発行すべきであり、OSPARレビューは毎年実施すべきだと案内しています。Version 2.0にはIaaS・PaaS・SaaSに適用されるクラウド固有の統制が含まれます。

ABSはOSPAR監査を受けたアウトソーシングサービス提供者の一覧を掲載しています。金融機関の顧客は、ベンダーの最新OSPAR報告書を求め、対象サービスの範囲を確認する必要があります。

## 公共・金融分野進出時のゲート的性格

- **公共調達**: 政府調達でMTCS Level 3認証が求められる場合はありますが、正確な等級と範囲は個別の入札公告、データ等級、サービス種別に応じて異なります。GCCはGovTechが運営する政府機関向けホスティング基盤であり、IMDAがGCC調達を発注する構造ではありません。
- **金融業界**: MTCS認証は出発点にすぎず、実際の導入可否はMASの技術リスク・サイバー衛生要件とOSPAR監査報告書の確保状況によって決まる場合が多くあります。導入初期にベンダーの最新OSPAR報告書を求め、監査範囲と例外事項を確認する手順を推奨します。
- **グローバル企業進出の示唆**: ISO/IEC 27001やSOC 2など国際認証体系に精通したアーキテクトであっても、シンガポールは独自のクラウドセキュリティ標準（MTCS）と独自の金融業界監査体系（OSPAR）を運用している点に留意する必要があります。国際標準の認証だけでシンガポールのMTCS・OSPAR要件が自動的に置き換わるわけではないため、シンガポールの公共・金融市場へ進出する際は別途の認証・監査取得日程を立てる必要があります。

## 導入前の確認チェックリスト

- **等級と範囲を併せて確認**: ベンダーが提示する認証書で、等級（Level）だけでなく認証対象のサービス一覧・リージョンが実際に導入するサービスと一致するかを確認します。IMDA公式ウェブサイトに掲載された認証サービス一覧と認証書で照合できます。
- **更新周期の追跡**: MTCS認証は3年間有効で、毎年サーベイランス審査を受けます。長期契約を結ぶ場合は、ベンダーの直近の更新・サーベイランス履歴とSS 584:2026への移行計画を契約条件やSLA付属書に反映することを推奨します。
- **金融業界はOSPARを別途要求**: MTCS Level 3認証だけではMAS規制への対応は完結しません。ベンダーの最新OSPAR報告書（Version 2.0基準）を別途確保し、監査範囲・例外事項・統制上の不備（もしあれば）を社内リスク評価に反映する必要があります。
- **公共調達は事前協議**: 政府調達への参加を目指す場合は、発注機関および該当する場合はGovTechとの事前協議を通じて、求められる正確な認証等級と範囲を確認することが望ましいです。調達公告ごとに要求水準が異なる場合があります。

## 参考資料

- [Cloud Computing and Services — Infocomm Media Development Authority (IMDA)](https://www.imda.gov.sg/regulations-and-licensing-listing/ict-standards-and-quality-of-service/it%20standards%20and%20frameworks/cloud%20computing%20and%20services)
- [MTCS Tier 3 — AWS Compliance](https://aws.amazon.com/compliance/aws-multitiered-cloud-security-standard-certification/)
- [AWS renews MTCS Level 3 certification under the SS584:2020 standard — AWS Security Blog](https://aws.amazon.com/blogs/security/aws-renews-mtcs-level-3-certification-under-the-ss5842020-standard)
- [MTCS — Compliance | Google Cloud](https://cloud.google.com/security/compliance/mtcs)
- [MAS Enhances Guidelines to Combat Heightened Cyber Risks — Monetary Authority of Singapore](https://www.mas.gov.sg/news/media-releases/2021/mas-enhances-guidelines-to-combat-heightened-cyber-risks)
- [OSPAR (Singapore) — Microsoft Azure Compliance](https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-ospar-singapore)
- [OSPAR — Compliance | Google Cloud](https://cloud.google.com/security/compliance/ospar)
- [ABS OSPAR Guidelines v2.0 — Association of Banks in Singapore](https://abs.org.sg/docs/library/abs-ospar-guidelines-v2-0.pdf)
- [Compliance and Certification — IMDA](https://www.imda.gov.sg/regulations-and-licensing-listing/ict-standards-and-quality-of-service/it-standards-and-frameworks/compliance-and-certification)
- [Government on Commercial Cloud — GovTech](https://www.tech.gov.sg/products-and-services/for-government-agencies/software-development/government-on-commercial-cloud/)
