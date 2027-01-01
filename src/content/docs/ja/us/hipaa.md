---
title: "HIPAA/HITECH"
description: "米国のヘルスケアデータ保護規制HIPAA/HITECHのPHIの定義、BAA締結の構造、HITRUST CSFとの関係、暗号化・監査ログ要件を整理します。"
---

> 文書基準: 2026年10月

## 概要

:::note[前提知識と関連ドキュメント]
米国のクラウド規制全般は[米国ガイド](../../us/)、データ保護の一般原則は[データ保護](../../security/data-protection/)を先に参照してください。本ドキュメントは、米国のヘルスケア情報保護法制であるHIPAA/HITECHに焦点を当てます。
:::

HIPAA(Health Insurance Portability and Accountability Act、1996年)は米国のヘルスケア情報保護に関する連邦法であり、HHS(保健福祉省)傘下のOCR(公民権局、Office for Civil Rights)が執行を担当します。2009年に制定されたHITECH(Health Information Technology for Economic and Clinical Health Act)は、電子医療記録の普及に合わせてHIPAAの執行力を強化し、データ漏洩時の通知義務(Breach Notification Rule)を新設しました。両法は通常、まとめて「HIPAA/HITECH」と呼ばれます。

HHSはHIPAA準拠のための認証制度を運用していません。準拠は、適用対象機関と業務委託対象者が要件を満たす共同責任です。

## PHI(保護対象医療情報)の定義

PHI(Protected Health Information)とは、適用対象機関または業務委託対象者が保持・伝送する、個人を識別できる健康情報です。電子・書面・口頭の形式をすべて含みます。

- 個人の過去・現在・将来の身体的・精神的健康状態、医療の提供、医療費の支払いに関連します。
- 個人を識別するか、合理的に識別に用いられ得る必要があります。
- 雇用主の資格で保持する雇用記録と、FERPAが適用される教育記録はPHIから除外されます。

クラウドでは、主に電子形式(ePHI)が保存・伝送・処理の対象となります。

## Covered Entity、Business Associate、BAA締結の構造

HIPAAは規制対象を2つのグループに分けます。

- **Covered Entity(適用対象機関)**: 健康保険、医療情報交換機関、およびHIPAAの標準取引に関連して健康情報を電子的に伝送する医療提供者
- **Business Associate(業務委託対象者)**: Covered Entityに代わってPHIを作成・受領・保持・伝送する者。電子PHIを処理・保存するクラウドサービスプロバイダーがこれに該当し得ます。

Covered EntityがPHI処理を外部に委託する場合は、**BAA(Business Associate Agreement)** などの書面による取決めにより保護の確約を得る必要があります。Business Associateが下位の受託者にPHIを渡す前にも、下位BAAが必要です。

:::note
電子PHIの処理または保存を委託されたクラウドサービスプロバイダーは、Business Associateになり得ます。この場合、BAAがPHI委託の前提です。
:::

## ベンダー別BAA適用サービス範囲の確認方法

主要クラウドベンダーはBAAを提供しますが、**BAAがすべてのサービスとすべての利用方法を自動的に許可するわけではありません。**

- **AWS**: AWS Artifactでアカウント単位のBAAを受諾します。PHIは、BAAに定義されたHIPAA適格サービスでのみ処理・保存・伝送する必要があります。
- **Azure**: HIPAA BAAはMicrosoft Product Terms(旧称Online Services Terms)に含まれ、適用範囲内のサービスについて提供されます。
- **Google Cloud**: BAAはGoogle Cloudインフラ全体を含みます。PHIを扱うときは、BAAがサポートしないサービスを無効化する必要があります。

設計時には、各ベンダーの最新の公式範囲ページを確認する必要があります。BAAはベンダー側の義務を扱い、サービス構成・アクセス制限・暗号化は顧客の責任として残ります。

## HITRUST CSFとの関係

HITRUST CSFは、政府ではなく民間組織(HITRUST Alliance)が運営するセキュリティフレームワークであり、HIPAAを含む40以上のセキュリティ・規制標準を一つに統合して提供します。

- HIPAAは法律であり、HITRUST CSFはその法律を含む複数の標準を遵守するための実務的なフレームワークです。
- HITRUST CSF認証を取得したからといって自動的に「HIPAA準拠」になるわけではありません(そもそもHIPAAには公式な認証制度が存在しません)が、第三者監査を経たHITRUST認証は、HIPAA要件を満たしていることの強力な状況証拠として広く活用されています。
- 米国の病院の相当数と多くの健康保険会社がHITRUSTをベンダー評価・自己準拠証明の手段として採用しており、米国のエンタープライズ顧客にヘルスケアSaaSを販売しようとする場合、HITRUST CSF認証が事実上の市場要求事項として機能することが多くあります。

## 暗号化・監査ログ要件

現行のHIPAA Security Ruleは、多くの保護措置を「必須(Required)」と「推奨(Addressable、代替措置の採用可)」に区分してきました。しかしHHSは2024年12月に、この区分を廃止し、大半の保護措置を義務化する改正案(NPRM)を発表しました(連邦官報への掲載は2025年1月)。

:::caution
この改正案は2026年9月現在**確定していません**。2025年3月に意見募集が終了した後、OMB Unified Agendaの基準で最終規則の目標時期が2027年7月に再調整された状態です。以下の内容は提案段階であり、実際の施行の有無・時期はHHSの公式発表で再確認する必要があります。
:::

提案されている主な変更事項:

- ePHIの保存(at rest)および伝送(in transit)時の暗号化を原則として義務化(限定的な例外のみ許可)
- PHIシステムへのアクセスに対する多要素認証(MFA)の義務化
- ほぼリアルタイムでの自動化された監査ログモニタリング、ログ保護統制の強化
- ログの長期保管の強化 — 既存の6年保存要件はポリシー・手順などの文書に適用されるものであり、これをログの領域まで拡張しようとする提案
- 最低6か月周期の脆弱性スキャン、年1回の侵入テスト

改正案の確定の有無にかかわらず、保存・伝送区間の暗号化とアクセスログの記録はすでに業界標準の慣行として定着しており、新規アーキテクチャには先んじて反映しておくのが安全です。

## ヘルスケアSaaSアーキテクチャへの示唆

- **適格サービスのみを使用**: PHIが流れるすべてのサービスが、ベンダーのBAA適格リストに含まれているかを設計段階から確認します。
- **暗号化のデフォルト化**: 現行規定が「推奨」に分類していても、保存・伝送区間の暗号化を基本アーキテクチャ要件として採用します。今後の義務化に備えることができます。
- **アクセス統制と監査ログ**: PHIアクセスの最小権限の原則、MFA、一元化された監査ログ(SIEM連携)および長期保管ポリシーを備えます。関連アーキテクチャは[データ保護とワークロードセキュリティ](../../security/data-protection/)および[セキュリティインシデント対応](../../security/incident-response/)を参照してください。
- **HITRUST認証の検討**: 米国のヘルスケアエンタープライズ顧客向けの営業において、HITRUST CSF認証が事実上必要条件となる場合が多いため、初期段階から認証取得のロードマップを検討します。
- **下位ベンダーBAAチェーンの管理**: 自社が使用するすべての下位クラウド・SaaSベンダーとのBAA締結状況を、契約管理の観点から追跡します。

## 参考資料

- [HHS HIPAA公式ページ](https://www.hhs.gov/hipaa/)
- [HHS Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [AWS HIPAAコンプライアンス](https://aws.amazon.com/compliance/hipaa-compliance/)
- [Microsoft Azure HIPAA/HITECH](https://learn.microsoft.com/azure/compliance/offerings/offering-hipaa-us)
- [Google Cloud HIPAAコンプライアンス](https://cloud.google.com/security/compliance/hipaa)
- [HITRUST Alliance](https://hitrustalliance.net/)
