---
title: "PDPA（個人データ保護法）"
description: "シンガポールPDPAの概要、国境間移転制限と2026年4月のガイド改正、ASEANリージョン設計への示唆、DNCなどの実務上の留意点を整理します。"
---

> 文書基準: 2026年10月

## 概要

PDPA（Personal Data Protection Act、個人データ保護法）は、2012年に制定されたシンガポールの個人データ保護に関する一般法です。個人データ保護委員会（Personal Data Protection Commission、PDPC）がこの法律の運用を担い、法律上は情報通信メディア開発庁（IMDA）がPDPCとして指定されています。

PDPAは、同意（Consent）、目的制限（Purpose Limitation）、通知（Notification）、アクセス・訂正（Access and Correction）、正確性（Accuracy）、保護（Protection）、保有期間制限（Retention Limitation）、**移転制限（Transfer Limitation）**、説明責任（Accountability）、漏えい通知（Breach Notification）などの義務を定めています。2020年改正で導入された **データポータビリティ義務（Data Portability Obligation）** は、PDPCの案内では関連規則が発行されたときに施行されるため、2027年1月1日時点では遵守義務としてまだ施行されていません。

:::note
漏えい通知義務は、次のいずれかに該当する場合に適用されます。(1) 個人に重大な被害が生じるおそれがある場合、(2) 影響を受ける個人が500人以上の場合。PDPCへは、漏えいが通知対象であると判断した時点から遅くとも3暦日以内に届け出る必要があります。影響を受ける個人への通知は、PDPCへの届出と同時か、その後に行います。
:::

データ保護義務に違反した場合、PDPCは組織に課徴金を科すことができます。シンガポールにおける年間売上高が1,000万シンガポールドルを超える組織はシンガポール年間売上高の最大10%、それ以外の組織は最大100万シンガポールドルが上限です。PDPCはこれを、最大100万シンガポールドルまたは年間売上高の10%のいずれか高い額と案内しています。

## 国境間移転制限（Transfer Limitation Obligation）

PDPA第26条に定める移転制限義務は、組織が個人データをシンガポール国外へ移転する場合、移転先がPDPAに相当する保護を提供するよう、法に定める要件に従わない限り移転を禁止するものです。要点は、データが国境を越えた後もPDPAに相当する保護が維持されなければならないことです。

PDPCの2026年4月14日付ガイドは、移転制限義務を満たす方法として次を示しています。

- 契約（Contracts）: 移転先にPDPAに相当する保護を課す契約条件
- 指定認証（Specified Certifications）: 移転先組織がPDPAの認める認証を保有している場合
- 法律（Laws）: 移転先が相当する個人データ保護法の適用を受けるかを確認する方法
- 拘束力のある企業準則（Binding Corporate Rules、BCR）

個人データ保護規則2021および2026年4月29日改定の勧告ガイドラインは、個人の同意、個人との契約の締結・履行に合理的に必要な移転、個人の重大な利益または国益のために必要な移転、通過データ、シンガポールで公開されている個人データなど、一定の状況では移転制限義務を満たしたものとみなすと案内しています。勧告ガイドラインは、法的拘束力のある義務または指定認証を使えない場合に限り、これらの状況に依拠するよう勧めています。2026年のガイドは、大臣が告示した国の一覧を現行の移転方法としては示していません。

### 2026年4月ガイド改正 — CBPR・PRP認証経路の整備

PDPCは**2026年4月14日**、国境間データ移転ガイドを改正して発表しました。これは同時期に施行されたPDPA改正施行規則（PDPA Amendment Regulations 2026）に合わせて規制当局の期待水準を整理したものであり、その核心は、認められる移転メカニズム全体を最新の規定に合わせて再整理したことです。CBPR・PRP認証経路そのものは**2020年6月の認定発表、2021年2月の施行規則への反映により既に存在していたものであり**、今回の改正はこれを含めた全体の体系を整備したものです。

- **APEC CBPR（Cross-Border Privacy Rules、国境間プライバシールール）認証**を保有する移転先組織は、移転制限義務の要件を満たしたものとみなされます。
- **APEC PRP（Privacy Recognition for Processors、処理者プライバシー認証）認証**を保有する受託組織も同様に要件充足として認められます。データ仲介者はCBPRまたはPRPのいずれか一方、あるいは両方を保有すればよいとされています。
- 個別の契約書（SCC類似の条項）を取引ごとに締結・レビューする代わりに、**認証取得のみで国境間移転の法的根拠を確保**する経路が明確に整理されています。

:::caution
CBPR・PRPはAPEC加盟国間でのみ通用する認証体系です。移転先の国・企業がAPEC CBPR/PRP認証システムに参加していない場合は、引き続き契約上の措置やBCRなど従来のメカニズムを活用する必要があります。主要なAPEC CBPRシステム参加エコノミーとのデータ移転設計において、この認証経路の実益を検討する価値があります。
:::

## ASEANリージョン設計における実務上の示唆

- **シンガポールは開放型の移転政策を採用しています。** インドネシア・ベトナムなど近隣国がデータローカライゼーション（国内保存義務）を強化する傾向にあるのとは対照的に、シンガポールは「同等の保護が確認されれば移転を許可する」という原則ベースのアプローチを維持しています。したがって、シンガポールをASEANのデータハブとして活用しつつ、個別の進出国のローカライゼーション規制は別途確認する必要があります。
- **リージョンアーキテクチャ設計時に移転メカニズムを事前に確定してください。** リージョンアーキテクチャ設計において、シンガポールリージョン・第三国関連会社の間でデータが行き来するマルチリージョン構造の場合、区間ごとに契約上の措置・CBPR/PRP認証・同意のいずれのメカニズムを適用するかを、データフロー図の段階であらかじめ設計しておくと監査対応が容易になります。
- **認証ロードマップを早期に検討してください。** CBPR/PRPは自己宣言型の認証ではなく、APECが認可した責任機関（Accountability Agent）の審査を経る必要があるため、取得までに相当のリードタイムを要します。ASEAN複数国への進出を計画している場合は、契約ベースのアプローチと並行して認証取得を早期に検討する方が有利です。
- **PDPAには域外適用の余地があります。** シンガポールに所在していなくても、シンガポール国内の個人データを収集・処理する海外企業（例: シンガポールの顧客を対象としたSaaS）にはPDPAが適用され得るため、単に「リージョンをシンガポールに置いていない」という理由だけで適用対象外と断定してはなりません。

## DNC（Do Not Call）などの実務上の留意点

PDPAには、個人データ処理義務とは別に**DNC（Do Not Call）条項**が含まれています。個人は自身のシンガポールの電話番号を、次の3つの登録簿のうち1つ以上に登録することで、特定の種類のマーケティング連絡を拒否できます。

- No Voice Call Register（音声通話の受信拒否）
- No Text Message Register（テキストメッセージの受信拒否）
- No Fax Message Register（ファックスの受信拒否）

組織がシンガポールの電話番号（携帯電話・固定電話・住居用・事業用を含む）宛てにマーケティング目的の音声通話・テキストメッセージ・ファックスを送信しようとする場合、**明示的な同意を得ているか、PDPA上の例外・除外事由に該当しない限り**、事前にDNC登録簿を照会し、対象者が登録されているかを確認する必要があります。登録済みの番号に連絡した場合は違反とみなされ、PDPCに通報される可能性があります。

:::note
DNC照会義務は、B2Cマーケティングキャンペーン、コールセンターのアウトバウンド、テキストメッセージによるプロモーションなど、シンガポールの顧客を対象としたマーケティングチャネルを運営する海外企業（特にEコマース・フィンテック・SaaS）において、実務上見落とされがちな項目です。CRM・マーケティングオートメーションのパイプラインにDNC照会ステップを組み込むことを推奨します。
:::

## 説明責任の証跡 — DPTM（Data Protection Trustmark）認証

PDPCとIMDAが開発した **DPTM（Data Protection Trustmark）** は、組織の責任ある個人データ保護の実務を示すための任意の認証です。IMDAはこれを **組織全体（enterprise-wide）の認証** として案内しています。2025年にはシンガポール標準 **SS 714:2025** に組み込まれました。

- 法定義務ではありません。PDPCは、DPTMが顧客、事業パートナー、規制当局に責任ある管理実務を示す説明責任の手段になり得ること、またデータ漏えい後の執行において軽減要素となり得ることを案内しています。
- シンガポールで個人データを処理する組織は、PDPAの説明責任義務を果たす方法の一つとしてDPTM取得を検討できます。
- 認証はIMDAが指定した認証機関が実施し、それらの機関はシンガポール認定評議会（SAC）の監督を受けます。認証維持のため毎年サーベイランス審査があります。特定の事業単位だけを範囲とする選択肢は、現行のIMDA案内にはありません。

## 参考資料

- [Individual's Guide to the Do Not Call (DNC) Registry — PDPC](https://www.pdpc.gov.sg/individuals/e-services/how-to-register-with-the-do-not-call-dnc-registry-for-individuals/individuals-guide-to-the-do-not-call-dnc-registry)
- [Organisation's Guide to Singapore's Do Not Call (DNC) Provisions — PDPC](https://www.pdpc.gov.sg/about/do-not-call-registry/do-not-call-registry-for-organisations/organisations-guide-to-singapores-do-not-call-dnc-provisions)
- [The Transfer Limitation Obligation — PDPC](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/the-transfer-limitation-obligation---ch-19-(270717).pdf)
- [Data Protection Trustmark (DPTM) Certification — IMDA](https://www.imda.gov.sg/how-we-can-help/data-protection-trustmark-certification)
- [Accountability Within Industry — PDPC](https://www.pdpc.gov.sg/help-and-resources/2021/09/accountability/accountability-within-industry)
- [Fintech Singapore: PDPA Cross-border Data Transfers (2026) — Global Law Experts](https://globallawexperts.com/pdpa-crossborder-data-transfers-fintech-singapore-2026/)
- [Data Protection & Privacy 2026 - Singapore — Chambers and Partners](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/singapore/trends-and-developments)
- [Data Protection Laws and Regulations 2026 | Singapore — ICLG](https://iclg.com/practice-areas/data-protection-laws-and-regulations/singapore/)
