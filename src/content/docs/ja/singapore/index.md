---
title: "シンガポール概要"
description: "シンガポール市場特化ガイド — MTCSクラウドセキュリティ標準、PDPA個人データ保護法"
---

> 文書基準: 2026年9月

## 概要

本セクションでは、シンガポール市場でクラウドを導入・運用する際に直面する規制環境を扱います。これまでのベンダー中立文書がグローバル共通のアーキテクチャを扱ってきたのに対し、本ガイドはシンガポール固有の認証制度と法律に焦点を当てます。

シンガポールは都市国家特有の小さな内需市場であるにもかかわらず、AWS・Microsoft Azure・Google Cloud・Oracle Cloud Infrastructureがシンガポールリージョンを運用する拠点です。AWSはAsia Pacific (Singapore)リージョン（`ap-southeast-1`）、Microsoft AzureはSoutheast Asiaリージョン（物理ロケーションはシンガポール）、Google Cloudは`asia-southeast1`リージョン（ジュロン・ウェスト）、Oracle Cloud InfrastructureはSingapore（`ap-singapore-1`）およびSingapore West（`ap-singapore-2`）リージョンを提供します。成熟した法制度、英語ベースのビジネス環境、ASEANデジタル大臣会合が承認したASEANデータ管理フレームワーク（DMF）と国境を越えるデータフローのためのモデル契約条項（MCCs）など域内の相互運用ツールがあるため、多くのグローバル企業がASEAN市場進出のゲートウェイとしてシンガポールを選択する事例が多く見られます。一方、インドネシアは公共範囲の電子システム運営者に対し、当該システムと電子データの国内での管理・処理・保存を原則として求め、国内に保存技術がない場合は国外での管理・処理・保存を認めています。ベトナムは国内企業にベトナム国内でのデータ保存を求め、一定分野の外国企業には、提供サービスがサイバーセキュリティ法違反に利用されたとの通知と書面による協力要請に従わない場合に、データ保存と支店または駐在員事務所の設置を求めます。シンガポールのPDPAは国外移転そのものを禁止せず、移転先がPDPAに相当する保護を提供することを求めます。リージョン設計時には国ごとの規制の差異を併せて考慮する必要があります。

## 取り上げるトピック

- **[MTCS（マルチティア・クラウドセキュリティ標準）](../singapore/mtcs/)** — SS 584標準のLevel 1〜3の等級体系、IMDA運営体制、ハイパースケーラーの認証状況、金融業界の追加要件（MAS TRM、OSPAR）を整理します。公共・金融分野への進出時に事実上のゲートとして機能します。
- **[PDPA（個人データ保護法）](../singapore/pdpa/)** — 国境間移転制限（Transfer Limitation Obligation）、2026年4月14日の移転ガイド、指定認証（APECおよびグローバルCBPR/PRP）、グローバル企業のASEANリージョン設計への示唆、DNC（Do Not Call）などの実務上の留意点を扱います。
- **[政府クラウド（GCC・IM8・SGTS）](../singapore/government-cloud/)** — GovTechが運用するGCC（Government on Commercial Cloud）の構造とGCC+、IM8を含むICT&SSポリシー改革、SG Tech Stack、政府調達参加要件を整理します。
- **[AIガバナンス](../singapore/ai-governance/)** — NAIS 2.0国家AI戦略、Model AI Governance Framework（生成AI版および2026年1月22日のエージェンティックAI版）、AI Verifyテスティングフレームワーク、PDPAとの関係、ASEAN・東南アジア地域連携（SEA-LIONなど）を扱います。

:::note
本セクションの内容は規制・認証の現況を扱っています。各文書末尾の「参考資料」セクションの出典を通じて、最新の公式発表を直接ご確認いただくことを推奨します。
:::

## 関連文書

- [コンプライアンス](../governance/compliance/)
- [データ保護とワークロードセキュリティ](../security/data-protection/)

## 参考資料

- 国際認証とベンダーハブについては、[コンプライアンス](../governance/compliance/)を参照してください。
- [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html)
- [Azure regions list](https://learn.microsoft.com/en-us/azure/reliability/regions-list)
- [Google Cloud regions and zones](https://docs.cloud.google.com/compute/docs/regions-zones)
- [OCI Regions and Availability Domains](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm)
- [Guide to Cross-Border Data Transfers — PDPC](https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/guide-to-cross-border-data-transfers)
