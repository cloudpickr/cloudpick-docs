---
title: "PDPA (개인정보보호법)"
description: "싱가포르 PDPA의 개요, 국경 간 이전 제한과 2026년 4월 가이드 개정, 아세안 리전 설계 시사점, DNC 등 실무 유의점을 정리합니다."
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

### 2026년 4월 가이드 개정 — CBPR·PRP 인증 경로 정비

PDPC는 **2026년 4월 14일**, 국경 간 데이터 이전 가이드를 개정해 발표했습니다. 이는 같은 시기 시행된 PDPA 개정 시행규칙(PDPA Amendment Regulations 2026)에 맞춰 규제 당국의 기대 수준을 정리한 것으로, 핵심은 인정되는 이전 메커니즘 전반을 최신 규정에 맞춰 재정리한 것입니다. CBPR·PRP 인증 경로 자체는 **2020년 6월 인정 발표, 2021년 2월 시행규칙 반영으로 이미 존재해 왔으며**, 이번 개정은 이를 포함한 전체 체계를 정비한 것입니다.

- **APEC CBPR(Cross-Border Privacy Rules, 국경 간 프라이버시 규칙) 인증**을 보유한 수령 조직(개인정보처리자, controller 성격)은 이전 제한 의무의 요건을 충족한 것으로 간주됩니다.
- **APEC PRP(Privacy Recognition for Processors, 처리자 프라이버시 인증) 인증**을 보유한 수탁 조직(데이터 중개자, data intermediary 성격)도 마찬가지로 요건 충족으로 인정됩니다. 데이터 중개자는 CBPR 또는 PRP 중 하나 혹은 둘 다를 보유하면 됩니다.
- 개별 계약서(SCC 유사 조항)를 매 거래마다 체결·검토하는 대신, **인증 취득만으로 국경 간 이전의 법적 근거를 확보**하는 경로가 명확히 정리되어 있습니다.

:::caution
CBPR·PRP는 APEC 회원국 간에만 통용되는 인증 체계입니다. 이전 대상 국가·기업이 APEC CBPR/PRP 인증 시스템에 참여하지 않는 경우에는 여전히 계약상 장치나 BCR 등 기존 메커니즘을 활용해야 합니다. 미국, 한국, 일본 등 주요 APEC CBPR 시스템 참여국과의 데이터 이전 설계 시 이 인증 경로의 실익을 검토할 가치가 있습니다.
:::

## 글로벌 기업의 아세안 리전 설계 시사점

- **싱가포르는 개방형 이전 정책을 취합니다.** 인도네시아·베트남 등 인접국이 데이터 로컬라이제이션(국내 저장 의무)을 강화하는 추세와 달리, 싱가포르는 "동등 보호가 확인되면 이전 허용"이라는 원칙 기반 접근을 유지합니다. 따라서 싱가포르를 아세안 데이터 허브로 활용하되, 개별 진출국의 로컬라이제이션 규제는 별도로 확인해야 합니다.
- **리전 아키텍처 설계 시 이전 메커니즘을 사전에 확정하세요.** 해외 본사·싱가포르 리전·제3국 계열사 간 데이터가 오가는 멀티리전 구조라면, 구간별로 계약상 장치·CBPR/PRP 인증·동의 중 어떤 메커니즘을 적용할지 데이터 흐름도 단계에서 미리 설계해야 감사 대응이 수월합니다.
- **인증 로드맵을 조기에 검토하세요.** CBPR/PRP는 자율 인증이 아니라 APEC이 인가한 책임기관(Accountability Agent)의 심사를 거쳐야 하므로, 취득까지 상당한 리드타임이 소요됩니다. 아세안 다국가 진출을 계획한다면 계약 기반 접근과 병행해 인증 취득을 조기에 검토하는 편이 유리합니다.
- **PDPA는 역외 적용 여지가 있습니다.** 싱가포르에 소재하지 않더라도 싱가포르 내 개인정보를 수집·처리하는 해외 기업(예: 싱가포르 고객을 대상으로 한 SaaS)에는 PDPA가 적용될 수 있으므로, 단순히 "리전을 싱가포르에 두지 않았다"는 이유로 적용 대상에서 제외된다고 단정해서는 안 됩니다.

## DNC(Do Not Call) 등 실무 유의점

PDPA에는 개인정보 처리 의무와 별개로 **DNC(Do Not Call) 조항**이 포함되어 있습니다. 개인은 자신의 싱가포르 전화번호를 다음 3개 등록부 중 하나 이상에 등록해 특정 유형의 마케팅 연락을 거부할 수 있습니다.

- No Voice Call Register (음성 통화 수신 거부)
- No Text Message Register (문자메시지 수신 거부)
- No Fax Message Register (팩스 수신 거부)

조직이 싱가포르 전화번호(휴대전화·유선·주거용·사업용 포함)로 마케팅 목적의 음성 통화·문자·팩스를 발송하려면, **명시적 동의를 받았거나 PDPA상 예외·제외 사유에 해당하지 않는 한** 사전에 DNC 등록부를 조회해 대상자가 등록되어 있는지 확인해야 합니다. 등록된 번호로 연락할 경우 위반으로 간주되어 PDPC에 신고될 수 있습니다.

:::note
DNC 조회 의무는 B2C 마케팅 캠페인, 콜센터 아웃바운드, 문자 기반 프로모션 등 싱가포르 고객을 대상으로 한 마케팅 채널을 운영하는 글로벌 기업(특히 이커머스·핀테크·SaaS)에 실무적으로 자주 누락되는 항목입니다. CRM·마케팅 자동화 파이프라인에 DNC 조회 단계를 통합하는 것을 권장합니다.
:::

## 책임성 증빙 — DPTM(Data Protection Trustmark) 인증

PDPC와 IMDA가 개발한 **DPTM(Data Protection Trustmark)** 은 조직의 책임 있는 개인정보 보호 관행을 보여 주기 위한 자발적 인증입니다. IMDA는 이를 **조직 전체(enterprise-wide) 인증**으로 안내합니다. 2025년에는 싱가포르 표준 **SS 714:2025**로 편입되었습니다.

- 법정 의무는 아닙니다. PDPC는 DPTM이 고객·사업 파트너·규제기관에 책임 있는 관리 관행을 보여 주는 책임성 도구가 될 수 있고, 유출 사고 시 집행에서 참작 요소가 될 수 있다고 안내합니다.
- 싱가포르에서 개인정보를 처리하는 조직은 PDPA의 책임성 의무를 이행하는 방법 중 하나로 DPTM 취득을 검토할 수 있습니다.
- 인증은 IMDA가 지정한 인증기관이 수행하며, 인증기관은 싱가포르 인증위원회(SAC)의 감독을 받습니다. 인증 유지를 위해 매년 사후관리 심사가 있습니다. 특정 사업 단위만 선택하는 범위 옵션은 현행 IMDA 안내에 없습니다.

## 참고하기

- [Individual's Guide to the Do Not Call (DNC) Registry — PDPC](https://www.pdpc.gov.sg/individuals/e-services/how-to-register-with-the-do-not-call-dnc-registry-for-individuals/individuals-guide-to-the-do-not-call-dnc-registry)
- [Organisation's Guide to Singapore's Do Not Call (DNC) Provisions — PDPC](https://www.pdpc.gov.sg/about/do-not-call-registry/do-not-call-registry-for-organisations/organisations-guide-to-singapores-do-not-call-dnc-provisions)
- [The Transfer Limitation Obligation — PDPC](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/the-transfer-limitation-obligation---ch-19-(270717).pdf)
- [Data Protection Trustmark (DPTM) Certification — IMDA](https://www.imda.gov.sg/how-we-can-help/data-protection-trustmark-certification)
- [Accountability Within Industry — PDPC](https://www.pdpc.gov.sg/help-and-resources/2021/09/accountability/accountability-within-industry)
- [Fintech Singapore: PDPA Cross-border Data Transfers (2026) — Global Law Experts](https://globallawexperts.com/pdpa-crossborder-data-transfers-fintech-singapore-2026/)
- [Data Protection & Privacy 2026 - Singapore — Chambers and Partners](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/singapore/trends-and-developments)
- [Data Protection Laws and Regulations 2026 | Singapore — ICLG](https://iclg.com/practice-areas/data-protection-laws-and-regulations/singapore/)
