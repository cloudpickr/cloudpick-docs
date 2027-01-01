---
title: "PDPA（個人データ保護法）"
description: "シンガポールPDPAの概要、国境間移転制限と2026年4月14日に掲載された移転ガイド、ASEANリージョン設計への示唆、DNCなどの実務上の留意点を整理します。"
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

### 2026年の移転ガイドと指定認証

PDPCは **2026年4月14日** に国境間データ移転ガイドを掲載しました。個人データ保護規則2021は制定時、データ仲介者の指定認証としてAPEC PRP制度またはAPEC CBPR制度を定めていました。**2026年3月2日** に施行された個人データ保護（改正）規則2026は、指定認証にグローバルCBPR制度とグローバルPRP制度を含めるよう個人データ保護規則2021を改正しました。**2026年4月29日** にPDPCは勧告ガイドラインの国外個人データ移転条件の節を更新し、グローバルCBPR制度とグローバルPRP制度への参照を加えました。

- 個人データを組織（コントローラーに相当）として受け取る側は、**グローバルCBPRまたはAPEC CBPR** 認証を保有していれば指定認証の要件を満たしたものとみなされます。
- 個人データをデータ仲介者として受け取る側は、**グローバルCBPR、APEC CBPR、グローバルPRP、APEC PRP** のいずれかを保有すれば足ります。
- 取引ごとに契約条件を新たに交渉する代わりに、指定認証を移転制限義務の一つの経路として使えます。認証が契約・法律・BCRに置き換わる唯一の方法ではありません。

:::caution
APEC CBPR・PRPは、参加するAPECエコノミーの間で運用される認証です。グローバルCBPR・PRPはグローバルCBPR・PRP体系の認証であり、シンガポールの個人データ保護規則2021上の指定認証に含まれます。移転先組織が指定認証を保有していない場合は、契約、法律、BCRなど他の方法を検討する必要があります。APEC CBPRシステムに参加するエコノミーは、米国、メキシコ、日本、カナダ、シンガポール、大韓民国、オーストラリア、チャイニーズタイペイ、フィリピンです。
:::

## ASEANリージョン設計における実務上の示唆

- **シンガポールは相当する保護を条件に国外移転を認めます。** インドネシアは公共範囲の電子システムについて国内での管理・処理・保存を原則として求め、国内に保存技術がない場合は国外での管理・処理・保存を認めます。ベトナムは国内企業にベトナム国内でのデータ保存を求め、一定分野の外国企業には、提供サービスがサイバーセキュリティ法違反に利用されたとの通知と書面による協力要請に従わない場合に、データ保存と支店または駐在員事務所の設置を求めます。シンガポールをASEANのデータ拠点として使う場合でも、進出する各市場の保存・移転ルールは別途確認する必要があります。
- **リージョンアーキテクチャ設計時に移転方法を事前に確定してください。** 海外本社、シンガポールリージョン、第三国の関連会社の間でデータが行き来するマルチリージョン構造では、区間ごとに契約、指定認証、法律、BCR、同意のいずれを適用するかをデータフローの段階で設計しておくと、監査対応がしやすくなります。
- **認証の日程を早期に検討してください。** CBPR・PRPは責任機関（Accountability Agent）による検証を経る必要があるため、取得までに準備期間が必要です。ASEAN複数国への進出を計画する場合は、契約ベースの対応と並行して認証取得を検討するのが有用です。
- **PDPAの組織の定義は、シンガポールでの設立や居住の有無に依存しません。** PDPAは、シンガポール法の下で設立・承認されているか、シンガポールに居住しているか、事務所や事業所があるかにかかわらず組織を定義します。個人データの収集・利用・開示がシンガポールで行われる活動にはPDPAが適用され得るため、リージョンをシンガポールに置いていないという理由だけで適用対象外と断定してはなりません。

## DNC（Do Not Call）などの実務上の留意点

PDPAには、個人データに関する義務とは別に **DNC（Do Not Call）条項** が含まれています。個人は自身のシンガポールの電話番号を次の登録簿に登録し、特定のマーケティング連絡を拒否できます。

- 音声通話（Voice calls）
- テキストメッセージ（Text messages）
- ファックス（Fax messages）

組織がシンガポールの電話番号へ特定メッセージ（specified message）を送る場合、明確かつ曖昧でない同意を得ているか、PDPA上の例外に該当しない限り、送信前 **21日以内** にDNC登録簿を照会する必要があります。組織の連絡先（例: 事務所の固定電話）へ送るB2BマーケティングメッセージにはDNC条項は適用されません。ただし、そのメッセージが受信者の個人利用向けの商品・サービスも勧める場合はDNC条項が適用されます。受信者との継続的な関係があり、メッセージの唯一の目的がその関係の主題に関する場合は、DNC登録簿の照会を省略できます。

:::note
DNC照会は、B2Cマーケティングキャンペーン、コールセンターのアウトバウンド、テキストによるプロモーションなど、シンガポールの個人電話番号を対象とするマーケティング経路で漏れやすい項目です。CRMやマーケティングオートメーションのパイプラインにDNC照会の段階を入れることを推奨します。
:::

## 説明責任の証跡 — DPTM（Data Protection Trustmark）認証

PDPCとIMDAが開発した **DPTM（Data Protection Trustmark）** は、組織の責任ある個人データ保護の実務を示すための任意の認証です。IMDAはこれを **組織全体（enterprise-wide）の認証** として案内しています。2025年にはシンガポール標準 **SS 714:2025** に組み込まれました。

- 法定義務ではありません。PDPCは、DPTMが顧客、事業パートナー、規制当局に責任ある管理実務を示す説明責任の手段になり得ること、またデータ漏えい後の執行において軽減要素となり得ることを案内しています。
- シンガポールで個人データを処理する組織は、PDPAの説明責任義務を果たす方法の一つとしてDPTM取得を検討できます。
- 認証はIMDAが指定した認証機関が実施し、それらの機関はシンガポール認定評議会（SAC）の監督を受けます。認証維持のため毎年サーベイランス審査があります。特定の事業単位だけを範囲とする選択肢は、現行のIMDA案内にはありません。

## 参考資料

- [Data Protection Obligations — PDPC](https://www.pdpc.gov.sg/data-protection-obligations)
- [Report Your Organisation’s Data Breach — PDPC](https://www.pdpc.gov.sg/organisations/e-services/report-your-organisations-data-breach)
- [Kickstart Your Data Protection Journey — PDPC](https://www.pdpc.gov.sg/organisations/resources/getting-started-as-a-data-protection-officer-dpo)
- [Guide to Cross-Border Data Transfers — PDPC](https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/guide-to-cross-border-data-transfers)
- [Advisory Guidelines on Key Concepts in the PDPA — PDPC](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/AG-on-Key-Concepts/Advisory-Guidelines-on-Key-Concepts-in-the-PDPA-17-May-2022.pdf)
- [Organisation’s Guide to Singapore's Do Not Call (DNC) Provisions — PDPC](https://www.pdpc.gov.sg/about/do-not-call-registry/do-not-call-registry-for-organisations/organisations-guide-to-singapores-do-not-call-dnc-provisions)
- [Data Protection Trustmark — PDPC](https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/data-protection-trustmark)
- [Data Protection Trustmark (DPTM) Certification — IMDA](https://www.imda.gov.sg/how-we-can-help/data-protection-trustmark-certification)
- [APEC Cross-Border Privacy Rules System](https://www.cbprs.org/)
