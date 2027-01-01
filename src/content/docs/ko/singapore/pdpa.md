---
title: "PDPA (개인정보보호법)"
description: "싱가포르 PDPA의 개요, 국경 간 이전 제한과 2026년 4월 14일 게시 이전 가이드, 아세안 리전 설계 시사점, DNC 등 실무 유의점을 정리합니다."
---

> 문서 기준: 2026년 10월

## 개요

PDPA(Personal Data Protection Act, 개인정보보호법)는 2012년 제정된 싱가포르의 개인정보 보호 일반법입니다. 개인정보보호위원회(Personal Data Protection Commission, PDPC)가 이 법의 집행·운영을 담당하며, 법률상 정보통신미디어개발청(IMDA)이 PDPC로 지정되어 있습니다.

PDPA는 동의(Consent), 목적 제한(Purpose Limitation), 고지(Notification), 열람·정정(Access & Correction), 정확성(Accuracy), 보호(Protection), 보유기간 제한(Retention Limitation), **이전 제한(Transfer Limitation)**, 책임성(Accountability), 유출 통지(Breach Notification) 등의 의무를 규정합니다. 2020년 개정으로 도입된 **데이터 이동성 의무(Data Portability Obligation)** 는 PDPC 안내상 관련 규정이 발행될 때 시행되므로, 2027년 1월 1일 기준 아직 준수 의무로 시행되지 않았습니다.

:::note
유출 통지 의무는 다음 중 하나에 해당하면 적용됩니다. (1) 개인에게 중대한 피해를 초래할 가능성이 있는 경우, (2) 영향받는 개인이 500명 이상인 경우. PDPC에는 유출이 통지 대상이라고 판단한 때부터 늦어도 3역일 이내에 신고해야 합니다. 영향받는 개인에게는 PDPC 신고와 동시에 또는 그 이후에 통지합니다.
:::

데이터 보호 의무 위반 시 PDPC는 조직에 과징금을 부과할 수 있습니다. 싱가포르 연매출이 1,000만 싱가포르달러를 초과하는 조직은 싱가포르 연매출의 최대 10%, 그 밖의 조직은 최대 100만 싱가포르달러가 상한입니다. PDPC는 이를 최대 100만 싱가포르달러 또는 연매출 10% 중 더 큰 금액으로 안내합니다.

## 국경 간 이전 제한 (Transfer Limitation Obligation)

PDPA 제26조에 규정된 이전 제한 의무는, 조직이 개인정보를 싱가포르 국외로 이전하려면 이전받는 측이 PDPA에 상응하는 수준의 보호를 제공하도록 법에 규정된 요건을 따르지 않는 한 이전을 금지합니다. 핵심은 데이터가 국경을 넘은 뒤에도 PDPA에 상응하는 보호가 유지되어야 한다는 점입니다.

PDPC의 2026년 4월 14일 가이드는 이전 제한 의무를 충족하는 방법으로 다음을 제시합니다.

- 계약(Contracts): 이전받는 측에 PDPA에 상응하는 보호를 부과하는 계약 조건
- 지정 인증(Specified Certifications): 이전받는 조직이 PDPA가 인정하는 인증을 보유한 경우
- 법률(Laws): 이전받는 측이 상응하는 개인정보 보호 법률의 적용을 받는지 확인하는 방법
- 구속력 있는 기업 규칙(Binding Corporate Rules, BCR)

개인정보보호규정 2021과 2026년 4월 29일 개정 권고 가이드라인은, 개인의 동의, 개인과의 계약 체결·이행에 합리적으로 필요한 이전, 개인의 중대한 이익 또는 국가 이익을 위한 이전, 통과 데이터, 싱가포르에서 공개된 개인정보 등 일정 상황에서 이전 제한 의무를 충족한 것으로 본다고 안내합니다. 권고 가이드라인은 법적 구속력 있는 의무나 지정 인증을 쓸 수 없을 때에만 이러한 상황에 의존하도록 권고합니다. 장관이 고시한 국가 목록을 현재의 이전 방법으로 제시하는 문구는 2026년 가이드에 없습니다.

### 2026년 이전 가이드와 지정 인증

PDPC는 **2026년 4월 14일** 국경 간 데이터 이전 가이드를 게시했습니다. 개인정보보호규정 2021은 제정 당시 데이터 중개자의 지정 인증으로 APEC PRP 체계 또는 APEC CBPR 체계를 규정했습니다. **2026년 3월 2일** 시행된 개인정보보호(개정) 규정 2026은 지정 인증에 글로벌 CBPR 체계와 글로벌 PRP 체계를 포함하도록 개인정보보호규정 2021을 개정했습니다. **2026년 4월 29일** PDPC는 권고 가이드라인의 국외 개인정보 이전 조건 절을 갱신해 글로벌 CBPR 체계와 글로벌 PRP 체계에 대한 참조를 넣었습니다.

- 개인정보를 조직(컨트롤러에 해당)으로서 받는 측은 **글로벌 CBPR 또는 APEC CBPR** 인증을 보유하면 지정 인증 요건을 충족한 것으로 봅니다.
- 개인정보를 데이터 중개자로서 받는 측은 **글로벌 CBPR, APEC CBPR, 글로벌 PRP, APEC PRP** 중 하나를 보유하면 됩니다.
- 매 거래마다 계약 조건을 새로 협상하는 대신, 지정 인증을 이전 제한 의무의 한 경로로 쓸 수 있습니다. 인증이 계약·법률·BCR을 대체하는 유일한 방법은 아닙니다.

:::caution
APEC CBPR·PRP는 APEC 참여 경제 사이에서 운용되는 인증입니다. 글로벌 CBPR·PRP는 글로벌 CBPR·PRP 체계의 인증이며, 싱가포르의 개인정보보호규정 2021상 지정 인증에 포함됩니다. 이전받는 조직이 지정 인증을 보유하지 않으면 계약, 법률, BCR 등 다른 방법을 검토해야 합니다. APEC CBPR 시스템 참여 경제는 미국, 멕시코, 일본, 캐나다, 싱가포르, 대한민국, 호주, 차이니스 타이베이, 필리핀입니다.
:::

## 글로벌 기업의 아세안 리전 설계 시사점

- **싱가포르는 상응 보호를 조건으로 국외 이전을 허용합니다.** 인도네시아는 공공 범위 전자시스템의 국내 관리·처리·저장을 원칙적으로 요구하며, 국내에 저장 기술이 없으면 국외에서의 관리·처리·저장을 허용합니다. 베트남은 국내 기업에 베트남 내 데이터 저장을 요구하고, 일정 분야의 외국 기업에는 제공 서비스가 사이버보안법 위반에 이용되었다는 통보와 서면 협조 요청을 이행하지 않는 경우 데이터 저장과 지점 또는 대표사무소 설치를 요구합니다. 싱가포르를 아세안 데이터 거점으로 쓰더라도, 개별 진출국의 저장·이전 규칙은 별도로 확인해야 합니다.
- **리전 아키텍처 설계 시 이전 방법을 사전에 확정하세요.** 해외 본사·싱가포르 리전·제3국 계열사 간 데이터가 오가는 멀티리전 구조라면, 구간별로 계약·지정 인증·법률·BCR·동의 중 어떤 방법을 적용할지 데이터 흐름도 단계에서 미리 설계해야 감사 대응이 수월합니다.
- **인증 일정을 조기에 검토하세요.** CBPR·PRP는 책임기관(Accountability Agent)의 검증을 거쳐야 하므로, 취득까지 준비 기간이 필요합니다. 아세안 다국가 진출을 계획한다면 계약 기반 접근과 병행해 인증 취득을 검토하는 편이 유리합니다.
- **PDPA의 조직 정의는 싱가포르 설립·거주 여부와 무관합니다.** PDPA는 조직을 싱가포르 법률에 따라 설립·인정되었는지, 싱가포르에 거주하거나 사무소·사업장이 있는지와 관계없이 정의합니다. 개인정보의 수집·이용·공개가 싱가포르에서 이루어지는 활동에는 PDPA가 적용될 수 있으므로, 리전을 싱가포르에 두지 않았다는 이유만으로 적용 대상에서 제외된다고 단정해서는 안 됩니다.

## DNC(Do Not Call) 등 실무 유의점

PDPA에는 개인정보 처리 의무와 별개로 **DNC(Do Not Call) 조항**이 포함되어 있습니다. 개인은 자신의 싱가포르 전화번호를 다음 등록부에 등록해 특정 마케팅 연락을 거부할 수 있습니다.

- 음성 통화(Voice Calls)
- 문자 메시지(Text Messages)
- 팩스(Fax Messages)

조직이 싱가포르 전화번호로 특정 메시지(specified message)를 보내려면, 명확하고 모호하지 않은 동의를 받았거나 PDPA상 예외에 해당하지 않는 한 보내기 전 **21일 이내**에 DNC 등록부를 조회해야 합니다. 조직의 연락처(예: 사무실 유선번호)로 보내는 B2B 마케팅 메시지에는 DNC 조항이 적용되지 않습니다. 다만 그 메시지가 수신자 개인 용도의 상품·서비스를 함께 권유하면 DNC 조항이 적용됩니다. 수신자와 진행 중인 관계가 있고 메시지의 유일한 목적이 그 관계의 주제에 관련되면 DNC 등록부 조회를 생략할 수 있습니다.

:::note
DNC 조회는 B2C 마케팅 캠페인, 콜센터 아웃바운드, 문자 기반 프로모션처럼 싱가포르 개인 전화번호를 대상으로 하는 마케팅 채널에서 누락되기 쉽습니다. CRM·마케팅 자동화 파이프라인에 DNC 조회 단계를 넣는 것을 권장합니다.
:::

## 책임성 증빙 — DPTM(Data Protection Trustmark) 인증

PDPC와 IMDA가 개발한 **DPTM(Data Protection Trustmark)** 은 조직의 책임 있는 개인정보 보호 관행을 보여 주기 위한 자발적 인증입니다. IMDA는 이를 **조직 전체(enterprise-wide) 인증**으로 안내합니다. 2025년에는 싱가포르 표준 **SS 714:2025**로 편입되었습니다.

- 법정 의무는 아닙니다. PDPC는 DPTM이 고객·사업 파트너·규제기관에 책임 있는 관리 관행을 보여 주는 책임성 도구가 될 수 있고, 유출 사고 시 집행에서 참작 요소가 될 수 있다고 안내합니다.
- 싱가포르에서 개인정보를 처리하는 조직은 PDPA의 책임성 의무를 이행하는 방법 중 하나로 DPTM 취득을 검토할 수 있습니다.
- 인증은 IMDA가 지정한 인증기관이 수행하며, 인증기관은 싱가포르 인증위원회(SAC)의 감독을 받습니다. 인증 유지를 위해 매년 사후관리 심사가 있습니다. 특정 사업 단위만 선택하는 범위 옵션은 현행 IMDA 안내에 없습니다.

## 참고하기

- [Data Protection Obligations — PDPC](https://www.pdpc.gov.sg/data-protection-obligations)
- [Report Your Organisation’s Data Breach — PDPC](https://www.pdpc.gov.sg/organisations/e-services/report-your-organisations-data-breach)
- [Kickstart Your Data Protection Journey — PDPC](https://www.pdpc.gov.sg/organisations/resources/getting-started-as-a-data-protection-officer-dpo)
- [Guide to Cross-Border Data Transfers — PDPC](https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/guide-to-cross-border-data-transfers)
- [Advisory Guidelines on Key Concepts in the PDPA — PDPC](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/AG-on-Key-Concepts/Advisory-Guidelines-on-Key-Concepts-in-the-PDPA-17-May-2022.pdf)
- [Organisation’s Guide to Singapore's Do Not Call (DNC) Provisions — PDPC](https://www.pdpc.gov.sg/about/do-not-call-registry/do-not-call-registry-for-organisations/organisations-guide-to-singapores-do-not-call-dnc-provisions)
- [Data Protection Trustmark — PDPC](https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/data-protection-trustmark)
- [Data Protection Trustmark (DPTM) Certification — IMDA](https://www.imda.gov.sg/how-we-can-help/data-protection-trustmark-certification)
- [APEC Cross-Border Privacy Rules System](https://www.cbprs.org/)
