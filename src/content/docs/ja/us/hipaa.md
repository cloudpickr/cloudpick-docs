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

HHS OCRは2026年11月16日にPrivacy Ruleの最終規則を発行しました。Privacy Ruleの沿革は2026年11月19日の掲載を示します。発効日は2027年1月19日、遵守日は2027年7月19日です。2027年1月1日時点では発行済みですが、まだ発効していません。最終規則はアクセス請求への応答期限を、現行の30日から、可能な限り早く応答しつつ請求受領後最大15暦日に短縮します。1回に限り最大30暦日の延長が可能です。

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

設計時には、各ベンダーの最新の公式範囲ページを確認する必要があります。HHSは、業務委託対象者であるクラウド事業者もSecurity Ruleに従ってePHIを保護しなければならないと説明しています。暗号化とアクセス制御の分担はサービスとBAAの条件によって異なり、顧客は自らのリスク分析と構成を行う必要があります。

## HITRUST CSFとの関係

HITRUST CSFは、民間組織HITRUSTが運営するセキュリティフレームワークであり、60を超える権威ある情報源を一つの認証可能なフレームワークに統合します。

- HIPAAは法律であり、HITRUST CSFはその法律を含む複数の標準を遵守するための実務的なフレームワークです。
- HITRUST CSF認証が自動的にHIPAA準拠を意味するわけではありません。HIPAAには公式な認証制度がありません。
- 顧客がHITRUST認証を求める場合があるため、販売前に対象顧客の要求を確認します。

## 暗号化・監査ログ要件

現行のHIPAA Security Ruleはすべての標準の遵守を求め、一部の実装仕様をrequiredとaddressableに区分します。addressableは任意ではありません。合理的かつ適切な場合はその仕様を適用し、そうでない場合は目的を達成する代替措置を適用したうえで理由を文書化する必要があります。文書の保存要件は、作成日または最終効力日のうち遅い日から6年です。

HHS OCRは2024年12月27日にSecurity Rule改正のNPRMを発行し、連邦官報には2025年1月6日に掲載されました。

:::caution
この改正案は2027年1月1日現在**確定していません**。意見提出期限は2025年3月7日でした。2026年のUnified AgendaはRIN 0945-AA22をLong-Term Actionsとし、Final Actionを07/00/2027と表示します。現行のSecurity Ruleはそのまま適用されます。以下は提案段階であり、HHSの公式発表で再確認が必要です。
:::

提案されている主な変更事項:

- requiredとaddressableの区分をなくし、限定的な例外を設けてすべての実装仕様をrequiredとする
- ePHIの保存および伝送時の暗号化を、限定的な例外付きで求める
- 限定的な例外付きで多要素認証(MFA)の使用を求める
- 関連する電子情報システムの活動をリアルタイムで監視する技術的統制を提案する。活動記録の確認周期は、記録の種類に応じて合理的かつ適切な周期とする
- 活動記録は記録・ログの種類ごとに合理的かつ適切な期間保存する。現行の6年保存は文書に適用される
- 脆弱性スキャンはリスク分析に基づく周期、または少なくとも6か月ごと、のうちより頻繁な方で実施する
- 侵入テストは少なくとも12か月ごと、またはリスク分析に基づく周期のうち、より頻繁な方で実施する

改正案の確定の有無にかかわらず、保存・伝送区間の暗号化とアクセスログの記録は、新規アーキテクチャに先行して反映しておくのが安全です。

## ヘルスケアSaaSアーキテクチャへの示唆

- **ベンダー別BAA範囲の確認**: PHIを扱うサービスが各ベンダーの公式BAA範囲に入るかを設計段階から確認します。AWSはHIPAA適格サービス、Azureは適用範囲のサービス、Google CloudはBAAのインフラ範囲とサポートされないサービスの無効化を確認します。
- **暗号化のデフォルト化**: 現行規則のaddressable仕様とは別に、保存・伝送区間の暗号化を基本アーキテクチャ要件として採用します。
- **アクセス統制と監査ログ**: PHIアクセスの最小権限、MFA、SIEM連携の監査ログ、保管ポリシーを備えます。関連アーキテクチャは[データ保護とワークロードセキュリティ](../../security/data-protection/)および[セキュリティインシデント対応](../../security/incident-response/)を参照してください。
- **HITRUST認証の検討**: 対象顧客がHITRUST CSF認証を求めるかを初期段階から確認します。
- **下位ベンダーBAAチェーンの管理**: 自社が使用するすべての下位クラウド・SaaSベンダーとのBAA締結状況を、契約管理の観点から追跡します。

## 参考資料

- [HHS HIPAA公式ページ](https://www.hhs.gov/hipaa/)
- [HHS Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [AWS HIPAAコンプライアンス](https://aws.amazon.com/compliance/hipaa-compliance/)
- [Microsoft Azure HIPAA/HITECH](https://learn.microsoft.com/azure/compliance/offerings/offering-hipaa-us)
- [Google Cloud HIPAAコンプライアンス](https://docs.cloud.google.com/docs/security/compliance/hipaa)
- [HITRUST規制準拠](https://hitrustalliance.net/regulatory-compliance)
