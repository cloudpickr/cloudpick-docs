---
title: "ISMAP (일본 정부 클라우드 보안평가)"
description: "일본 정부 정보시스템 클라우드 보안평가 제도(ISMAP)의 개요, 등록 프로세스, ISMAP-LIU 구분, 주요 서비스 등록 사례과 외국계 기업의 시사점을 정리합니다."
---

> 문서 기준: 2026년 9월

## 개요

ISMAP(정부 정보시스템을 위한 보안평가 제도, Information system Security Management and Assessment Program, 政府情報システムのためのセキュリティ評価制度)은 일본 정부기관 등이 조달하는 클라우드 서비스를 사전에 평가·등록하는 제도입니다. 2020년 6월 운용을 시작했습니다. 국가사이버통괄실(国家サイバー統括室, NCO), 디지털청, 총무성, 경제산업성이 공동 관할하고, 정보처리추진기구(IPA)가 운영을 지원합니다. NCO는 2025년 7월 NISC를 개편해 출범했습니다.

일본 정부의 클라우드 이용 기본방침은 클라우드 우선 원칙(クラウド・バイ・デフォルト原則)을 채택합니다. 디지털청의 2026년도 가버먼트 클라우드 조달 사양서는 제공 서비스의 ISMAP 목록 등록을 요구합니다.

:::note
ISMAP 등록에는 제도에 등록된 감사기관의 감사와 ISMAP 운영위원회의 결정이 필요합니다. 조달 원칙과 미등록 서비스 이용 예외는 아래 절을 참고하세요.
:::

## 등록 프로세스

ISMAP 등록은 대략 아래 순서로 진행됩니다.

1. **대상 서비스 결정** — 등록을 신청할 클라우드 서비스(리전·서비스 범위 포함)를 확정합니다.
2. **내부 통제 체계 구축·운영** — ISMAP 관리기준(거버넌스·관리·통제 기준)에 맞춰 사내 보안 체계를 구축하고 실제로 운영합니다.
3. **외부 감사** — ISMAP에 등록된 감사기관으로부터 관리기준 준수 여부에 대한 외부 감사를 받습니다.
4. **등록 신청** — 감사 결과를 포함한 서류를 IPA에 제출합니다.
5. **기술 심사** — IPA가 감사 결과의 내용을 기술적으로 검토합니다.
6. **등록 결정** — ISMAP 운영위원회(제도의 최고 의사결정 기구)가 최종 등록 여부를 결정합니다. 신청 접수 후 등록 결정까지 원칙적으로 6개월 이내를 목표로 합니다.

등록을 유지하려면 유효기간 만료일까지 갱신을 신청해야 합니다. 기한 내 신청하면 운영위원회의 갱신 결정까지 등록이 유효합니다.

### ISMAP과 ISMAP-LIU

ISMAP-LIU(ISMAP for Low-Impact Use)는 보안 위험이 작은 업무·정보를 처리하는 SaaS를 대상으로 2022년 11월에 도입됐습니다.

| 구분 | ISMAP | ISMAP-LIU |
| --- | --- | --- |
| **대상** | 주로 기밀성 2 정보를 처리하는 정부 시스템의 클라우드 서비스 | 기밀성 2 정보 중 영향도가 낮은 용도에 쓰는 SaaS |
| **심사 항목** | ISMAP 관리기준에 따른 보안 통제와 감사 결과 | ISMAP 관리기준에 따른 통제와 외부·내부 감사 결과 |
| **감사 범위** | 적용되는 통제에 대한 등록 감사기관의 감사 | 거버넌스·관리 기준과 주요 통제에 대한 외부 감사 및 별도 내부 감사 |
| **적합 대상** | IaaS·PaaS 및 일반 ISMAP 경로의 SaaS | 업무와 취급 정보의 영향도가 낮은 SaaS |

:::note
2025년 4월 1일 ISMAP-LIU 사전신청 절차가 폐지됐습니다. 신청 사업자는 등록 신청 때 예상 이용 업무와 취급 정보를 신고합니다. 또한 2026년 12월 4일 개정된 ISMAP·ISMAP-LIU 등록 규칙은 등록·갱신 신청에 쓰는 양식 1을 변경하고 종전 양식에 대한 6개월 경과조치를 뒀습니다.
:::

## 하이퍼스케일러 및 주요 사업자의 등록 사례

사업자가 공개한 서비스별 등록 사례입니다. 현재 유효기간과 대상 범위는 조달 시 공식 목록에서 확인하세요.

| 사업자 | 등록 사례 | 비고 |
| --- | --- | --- |
| AWS | Amazon Web Services | 서비스별 적용 범위를 AWS 컴플라이언스 문서에서 확인 |
| Microsoft | Microsoft Azure, Dynamics 365, and Other Online Services | Office 365는 별도 등록 사례 |
| Google Cloud | Google Cloud Platform | Looker는 별도 등록 사례 |
| Oracle | Oracle Cloud Infrastructure (OCI) | Oracle은 OCI PaaS와 Exadata Cloud@Customer의 ISMAP 대응도 공개 |
| 사쿠라 인터넷 | さくらのクラウド | 사쿠라 문서에서 등록 대상 리전·존·서비스 확인 |
| Cloudflare | Cloudflare 서비스 등록 발표 (2026년 1월) | CDN·WAF·DDoS 방어, Zero Trust, Workers 등을 적용 범위로 발표 |

:::caution
실제 조달·설계 시 [ISMAP 클라우드 서비스 목록](https://www.ismap.go.jp/csm?id=cloud_service_list)에서 대상 서비스명과 유효기간을 확인하고, 등록 시 제출한 적용 범위에서 리전과 기능을 확인하세요.
:::

## 정부 조달의 ISMAP 목록 이용 원칙과 예외

정부기관 등은 원칙적으로 ISMAP 또는 ISMAP-LIU 목록에서 클라우드 서비스를 조달합니다. 필요 요건을 충족하는 서비스가 목록에 없는 등 불가피한 경우에는 조달 기관의 최고정보보안책임자 책임 아래 제도 요구사항과 관리기준 충족 여부를 확인하는 예외 경로가 있습니다.

## 외국계 기업 및 글로벌 SaaS의 일본 공공 진출 시사점

- **조달 범위 확인** — 해당 계약의 발주 기관, 시스템과 이용 목적에 적용되는 요건을 확인하세요.
- **감사·심사 일정** — 등록 신청이 수리된 후의 심사 기간과 별도로, 통제 운영과 외부 감사에 필요한 시간을 계획하세요.
- **ISMAP-LIU 활용** — 업무와 취급 정보에 대한 영향도 평가를 검토해 저위험 SaaS에 적합한지 판단하세요.
- **신청 언어와 감사기관** — 신청 서류·절차와 운영지원기관 연락에는 일본어가 필요합니다. 언명서의 별첨은 일본어나 영어로 제출할 수 있으며, 영어 별첨은 참고용 일본어 번역을 요구받을 수 있습니다. 등록 감사기관을 선정할 때도 언어 대응 범위를 확인하세요.
- **서비스별 적용 범위** — 자사 SaaS와 기반 IaaS·PaaS의 등록 범위를 계약과 아키텍처별로 확인하세요.

## 참고하기

- [ISMAP 포털](https://www.ismap.go.jp/) — 등록 서비스 목록·제도 규정 원문
- [ISMAP 클라우드 서비스 등록 규칙 (2026년 12월 4일 개정)](https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=af55b11183cd5710aa68c6a8beaad321)
- [ISMAP-LIU 클라우드 서비스 등록 규칙 (2026년 12월 4일 개정)](https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=5b55711183cd5710aa68c6a8beaad3ad)
- [ISMAP-LIU 안내 (디지털청)](https://www.digital.go.jp/policies/security/ismap-liu)
- [AWS ISMAP 컴플라이언스 페이지](https://aws.amazon.com/compliance/ismap/)
- [Microsoft ISMAP 컴플라이언스 페이지](https://learn.microsoft.com/compliance/regulatory/offering-ismap)
- [Google Cloud의 ISMAP 컴플라이언스 페이지](https://cloud.google.com/security/compliance/ismap)
- [Oracle Cloud Infrastructure ISMAP 대응](https://www.oracle.com/jp/corporate/cloud-compliance/ismap/)
- [さくらのクラウド ISMAP 안내](https://manual.sakura.ad.jp/cloud/ismap/index.html)
- [Cloudflare ISMAP 등록 발표 (2026년 1월)](https://www.cloudflare.com/press/press-releases/2026/cloudflare-successfully-completes-ismap-registration-to-support-japans/)
- [정부 클라우드 이용 기본방침 DS-310 (디지털청)](https://www.digital.go.jp/resources/standard_guidelines)
