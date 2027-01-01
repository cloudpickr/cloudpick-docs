---
title: "ISMAP (Japan Government Cloud Security Assessment)"
description: "Covers the overview, registration process, the distinction between ISMAP and ISMAP-LIU, registration examples for major services, and implications for foreign companies of Japan's cloud security assessment program for government information systems (ISMAP)."
---

> Last reviewed: September 2026

## Overview

ISMAP (Information system Security Management and Assessment Program, 政府情報システムのためのセキュリティ評価制度) assesses and registers cloud services in advance for procurement by Japanese government agencies and other covered bodies. It began operating in June 2020. The National Cybersecurity Office (国家サイバー統括室, NCO), Digital Agency, Ministry of Internal Affairs and Communications, and Ministry of Economy, Trade and Industry oversee it jointly. The Information-technology Promotion Agency (IPA) supports its operation. The NCO was launched in July 2025 following the reorganization of NISC.

Japan's basic policy for government cloud use adopts a cloud-by-default principle (クラウド・バイ・デフォルト原則). The Digital Agency's FY2026 Government Cloud procurement specification requires offered services to be on the ISMAP list.

:::note
ISMAP registration requires an audit by a registered audit organization and a decision by the ISMAP Steering Committee. See the section below for the procurement rule and exceptions for unlisted services.
:::

## Registration Process

ISMAP registration generally proceeds in the following order.

1. **Determine the target service** — finalize the cloud service (including region and service scope) for which registration will be sought.
2. **Build and operate an internal control framework** — build an in-house security framework aligned with the ISMAP management standards (governance, management, and control criteria) and actually operate it.
3. **External audit** — undergo an external audit by an ISMAP-registered auditing body to assess compliance with the management standards.
4. **Registration application** — submit documentation, including the audit results, to IPA.
5. **Technical review** — IPA technically reviews the content of the audit results.
6. **Registration decision** — the ISMAP Steering Committee (the highest decision-making body of the ISMAP system) makes the final registration decision. The program aims, in principle, to reach a registration decision within six months of accepting the application.

Providers must apply for renewal by the registration expiry date. A timely application keeps registration valid until the Steering Committee decides on the renewal.

### ISMAP and ISMAP-LIU

ISMAP-LIU (ISMAP for Low-Impact Use) was introduced in November 2022 for SaaS used to process low-security-risk tasks and information.

| Category | ISMAP | ISMAP-LIU |
| --- | --- | --- |
| **Scope** | Cloud services for government systems that primarily handle confidentiality class 2 information | SaaS used for low-impact work involving confidentiality class 2 information |
| **Review items** | Security controls and audit results under ISMAP management criteria | Security controls and external and internal audit results under ISMAP management criteria |
| **Audit scope** | A registered audit organization's audit of applicable controls | External audit of governance and management criteria and key controls, plus a separate internal audit |
| **Suitable services** | IaaS, PaaS, and SaaS using the standard ISMAP route | SaaS for low-impact work and information |

:::note
The ISMAP-LIU pre-application procedure ended on April 1, 2025. Applicants declare the intended uses and information handled when they apply. The ISMAP and ISMAP-LIU registration rules revised on December 4, 2026 also changed Form 1 for registration and renewal, with a six-month transition for the previous form.
:::

## Registration Examples from Hyperscalers and Other Providers

These are registrations disclosed by providers for specific services. Check the official list for current validity and scope when procuring a service.

| Provider | Registration example | Notes |
| --- | --- | --- |
| AWS | Amazon Web Services | See AWS compliance documentation for service scope |
| Microsoft | Microsoft Azure, Dynamics 365, and Other Online Services | Office 365 is a separate registration example |
| Google Cloud | Google Cloud Platform | Looker is a separate registration example |
| Oracle | Oracle Cloud Infrastructure (OCI) | Oracle also discloses ISMAP coverage for OCI PaaS and Exadata Cloud@Customer |
| Sakura Internet | Sakura Cloud (さくらのクラウド) | See Sakura documentation for regions, zones, and services in scope |
| Cloudflare | Cloudflare service registration announcement (January 2026) | The announcement includes CDN, WAF, DDoS protection, Zero Trust, and Workers |

:::caution
When procuring or designing a system, check the service name and validity in the [ISMAP Cloud Service List](https://www.ismap.go.jp/csm?id=cloud_service_list). Check regions and capabilities in the scope statement filed for the registration.
:::

## Gate-Like Nature: Exclusion from Public Procurement When Unregistered

ISMAP functions less like a certification and more like a **list of procurement-eligible services**. Government agencies are, in principle, required to procure from among the services listed on the ISMAP Cloud Service List or the ISMAP-LIU list, so services not on the list are effectively excluded from government procurement without a separate individual review. ISMAP registration is also a condition of participation in the Government Cloud, so as local government systems increasingly migrate to the Government Cloud, ISMAP's reach is trending to extend beyond the central government to local governments and public bodies as a whole.

## Practical Implications for Foreign Companies and Global SaaS Entering Japan's Public Sector

- **Both an entry barrier and a trust signal**: ISMAP is a prerequisite for entering Japan's public sector, but registration itself is also used as a signal that demonstrates security maturity to large private-sector and regulated-industry customers. It is worth considering even for companies that are not targeting public procurement.
- **Audit and review cost and duration**: selecting an external auditing body, addressing the management standards, IPA's technical review, and the Steering Committee's decision can together take anywhere from several months to nearly a year, so this should be factored into a Japan market-entry roadmap early on.
- **Room to leverage ISMAP-LIU**: foreign companies starting with a specific-purpose SaaS rather than a government-wide system may find the ISMAP-LIU route relatively less burdensome. However, since the abolition of pre-application in April 2025 has brought the procedure closer to standard ISMAP, the latest requirements should be checked.
- **Local entity and local audit response required**: Japanese-language documentation and collaboration with Japan-based auditing bodies are effectively essential during the audit and review process.
- **Foreign Company Registration Status**: outside of global hyperscalers, the registration of independent non-Japanese SaaS providers remains relatively limited, making early preparation essential (checking the latest registration status directly on the ISMAP Portal is recommended).

## References

- [ISMAP Portal](https://www.ismap.go.jp/) — the official source for the registered service list and program rules
- [ISMAP Program Overview (NISC, Digital Agency, Ministry of Internal Affairs and Communications, Ministry of Economy, Trade and Industry, November 2023)](https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=4560318293da26102e57189dc7373c60)
- [ISMAP-LIU Introduction Materials (April 1, 2025)](https://www.ismap.go.jp/csm/sys_attachment.do?sys_id=097c91ad8369fa10aa68c6a8beaad316)
- [Cabinet Cybersecurity Center: Information system Security Management and Assessment Program (ISMAP)](https://www.cyber.go.jp/policy/group/general/ismap.html)
- [AWS ISMAP Compliance Page](https://aws.amazon.com/compliance/ismap/)
- [Microsoft ISMAP Compliance Page](https://learn.microsoft.com/compliance/regulatory/offering-ismap)
- [Google Cloud ISMAP Registration Announcement](https://cloud.google.com/blog/ja/products/identity-security/google-cloud-completes-ismap-registration-for-looker)
- [Oracle Cloud Infrastructure ISMAP Compliance](https://www.oracle.com/jp/corporate/cloud-compliance/ismap/)
- [Sakura Cloud ISMAP Information](https://manual.sakura.ad.jp/cloud/ismap/index.html)
- [Cloudflare ISMAP Registration Announcement (January 2026)](https://www.cloudflare.com/press/press-releases/2026/cloudflare-successfully-completes-ismap-registration-to-support-japans/)
