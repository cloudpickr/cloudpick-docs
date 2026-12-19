---
title: "Getting Started with Cloud Security"
description: "A structured reading guide to the security section, organizing the cloud security approach and the areas it protects."
---

> Last reviewed: September 2026

## Security Starts with "What to Protect"

Identify assets, classify data, model threats, and prioritize protections.

1. **Asset identification** — if you don't know what to protect, you don't know what to block.
2. **Data classification** — grade data as Public / Internal / Confidential / Restricted, and determine the level of protection appropriate for each grade.
3. **Threat modeling** — identify who might target what, and through which paths.
4. **Protection priority** — address the threats with the greatest potential impact first.

## A Shift in Cloud Security Perspective

These security practices apply in both on-premises and cloud environments.

| Starting point | Complementary practice |
| --- | --- |
| Perimeter defense (restrict traffic with firewalls) | Zero trust (verify access to resources) |
| Preventive controls | Automated response informed by audit logs and anomaly detection |
| Periodic manual audits | Continuous assessment of configuration and policy compliance |
| Documented policies | Policy as code (OPA, AWS SCPs, Azure Policy) |
| Change control boards | Guardrails + automated blocking (preventive controls) |

:::note
Key takeaway: don't simply block everything up front. Instead, **verify with audits, block with policy, and catch with detection**.
:::

## Structure of Protection Areas — A Reading Guide to the Security Section

Cloud security is built from multiple layers. Below is a mapping of each layer to its corresponding CloudPick documentation.

| Layer | Role | CloudPick documentation |
| --- | --- | --- |
| Governance & policy | Scope of responsibility, compliance | [Shared Responsibility Model](../../about-cloud/shared-responsibility/), [Compliance](../../governance/compliance/) |
| Identity & access control | Who can do what | [IAM Deep Dive](../../security/iam/), [Zero Trust](../../security/zero-trust/) |
| Network security | Traffic isolation and filtering | [VPC/Subnets](../../networking/vpc-subnet/) |
| Data protection | Encryption, key management, DLP | [Data Protection](../../security/data-protection/), [Secrets Management](../../security/secrets/) |
| Detection & response | Threat detection, incident response | [Security Posture Management](../../security/security-posture/), [Incident Response](../../security/incident-response/) |
| DevSecOps | Pipeline security | [DevSecOps](../../devops/devsecops/) |
| AI security | Model/data protection | [AI Security](../../security/ai-security/) |

## Security Maturity Stages

Don't try to apply everything at once. Build maturity in stages.

| Stage | Focus | Examples |
| --- | --- | --- |
| 1. Foundations | Least-privilege IAM, MFA, basic encryption | Protect the root account and verify default encryption settings |
| 2. Visibility | Logging, auditing, asset inventory | Configure AWS CloudTrail collection and enable AWS Config and AWS Security Hub CSPM |
| 3. Automation | Policy as code, automated detection/blocking | SCP, GuardDuty, automated isolation |
| 4. Continuous | Red teaming, security chaos engineering, threat intelligence | Penetration testing, regular threat modeling |

## Common Mistakes

- **Adopting security tools before identifying assets** — define protected assets and their criticality to prioritize alerts from tools such as Amazon GuardDuty and Microsoft Defender for Cloud.
- **Trying to apply everything at once** — ignoring the maturity stages and attempting to adopt zero trust all at once, ending up with nothing fully completed
- **Relying on default audit logs** — AWS CloudTrail Event history and Azure Activity Log are available by default. Define the event types and retention your investigations need, then configure additional collection and export as needed.

## Checklist

- [ ] Have you identified the assets to protect and completed data classification (public/internal/confidential/restricted)?
- [ ] Have you verified collection and retention of required audit events (CloudTrail, Azure Activity Log, Cloud Audit Logs) across all accounts?
- [ ] Have you completed security maturity stage 1 (least-privilege IAM, MFA, basic encryption) first?

## References

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [AWS Well-Architected Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html)
- [Azure Security Documentation](https://learn.microsoft.com/azure/security/)
- [Google Cloud Security Best Practices](https://cloud.google.com/security/best-practices)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
