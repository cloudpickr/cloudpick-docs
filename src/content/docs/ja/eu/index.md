---
title: "EU概要"
description: "EU市場への進出・運用を検討するエンタープライズアーキテクトのためのGDPR・DORA・NIS2・AI法規制ガイド"
---

> 文書基準: 2026年9月

## 概要

本セクションは、EU（欧州連合）市場にクラウドワークロードを展開する、またはEU顧客・金融機関を相手にするグローバルエンタープライズアーキテクトのための規制ガイドです。これまでのベンダー中立文書がグローバル共通のアーキテクチャを扱っていたのに対し、本ガイドは**EU固有の法・制度環境**と、それがランディングゾーン・データ配置・ベンダー選定に与える示唆に焦点を当てます。

## 扱うトピック

- **[GDPRとデータ主権](../eu/gdpr-sovereignty/)** — GDPRの域外移転体系（SCC、十分性認定）、EU Data Boundary、ソブリンクラウドの選択肢（AWS European Sovereign Cloud、Microsoft Bleu/Delos、OCI EU Sovereign Cloud、Googleのソブリンパートナーシップ）の比較と、EUCS認証スキームの動向を整理します。
- **[DORA（金融デジタル運用レジリエンス法）](../eu/dora/)** — 2025年1月に適用が開始されたDORAの対象範囲、CTPP（重要ICTサードパーティ提供者）の指定状況、ICTリスク管理・出口戦略要件を扱います。
- **[NIS2 + EU AI法](../eu/nis2-ai-act/)** — NIS2のサイバーセキュリティ・インシデント報告義務と、EU AI法の施行タイムライン（2026年のDigital Omnibusによる高リスクAI義務の延期を含む）を整理します。
- **[EU加盟国別クラウドセキュリティスキーム](../eu/national-schemes/)** — ドイツBSI C5、フランスANSSI SecNumCloud、スペインENS、イタリアACNなど国別の認証・調達スキームとEUCSとの関係、ハイパースケーラーの対応状況を整理します。
- **[欧州のソブリンAI・モデルの地形](../eu/sovereign-ai/)** — EU AI Continent Action Plan・AI Factories、Mistral AI・Aleph Alphaなど欧州のFM提供事業者、ハイパースケーラーのソブリンクラウドが提供するAIサービスの範囲を整理します。

## なぜ今EU規制が急増しているのか

2025～2026年にかけて、EUのクラウド・AI関連規制の密度は顕著に高まっています。DORA（2025年1月）の適用開始とCTPP指定（2025年11月初回・2026年12月年次更新）、Microsoft EU Data Boundaryの完成（2025年2月）、AWS European Sovereign Cloudの稼働（2026年1月）、EU AI法の段階的施行（2025年2月の禁止行為、2025年8月のGPAI、2026年8月の第50条透明性義務・GPAI執行権限）が相次いで実施されました。同時に、EUCS認証スキームやCybersecurity Act 2改正案（2026年1月）のようにまだ確定していない案件も並行して進行しています。

これは、ウクライナ戦争以降強化された「デジタル主権（Digital Sovereignty）」政策の潮流と、2020年代初頭に立法されたフレームワーク法（GDPR以降のDORA・NIS2・AI法）が猶予期間を経て一斉に適用段階に入った時期が重なった結果です。グローバル企業の立場では、「どの規制がすでに確定し適用中なのか」と「どれがまだ流動的なのか」を区別して追跡することが重要です。

:::note
本セクションは急速に変化する規制状況を扱っています。各文書末尾の「参考資料」セクションの公式ソースを通じて、最新の発表を直接ご確認いただくことを推奨します。
:::

## 関連ドキュメント

- [規定準拠（Compliance）](../governance/compliance/)
- [ベンダーロックインと出口戦略](../governance/exit-strategy/)
- [ランディングゾーン — ソブリンランディングゾーン](../governance/landing-zone/#ソブリンランディングゾーン-sovereign-landing-zone)

## 参考資料

- 国際認証・ベンダーハブについては、[規定準拠（Compliance）](../governance/compliance/)を参照してください。
