---
title: "Security Incident Response"
description: "Explains security incident response procedures in cloud environments, vendor-specific tools, and automation patterns."
---

> Last reviewed: September 2026

## Overview

Even with prevention and detection through [Security Posture Management](../../security/security-posture/), security incidents can still happen. Cloud environments require response procedures that differ from on-premises — account isolation, token revocation, API-based evidence preservation, automated isolation, and more.

## Response Flow

:::caution
Security incident response **cannot be prepared for after an incident has occurred.** Runbooks (response procedures), role assignments, communication plans, and isolation scripts must be written in advance and rehearsed regularly. Facing an incident without preparation leads to delayed decisions, lost evidence, and expanded damage.
:::

```mermaid
graph LR
    A[Detection] --> B[Classification·Severity Assessment] --> C[Isolation] --> D[Evidence Preservation] --> E[Eradication·Recovery] --> F[Post-mortem]
```

| Stage | Activity | Cloud-specific points |
| --- | --- | --- |
| **Detection** | GuardDuty/Defender/SCC alerts, SIEM correlation analysis | Leverage automated detection services |
| **Classification** | Determine severity (Critical/High/Medium/Low), assess scope of impact | Which accounts/regions/services are affected |
| **Isolation** | Separate compromised resources from the network/permissions | SG changes, disabling IAM keys, revoking role sessions |
| **Evidence preservation** | Secure data for forensics | Disk snapshots, memory dumps, preserving audit logs |
| **Eradication/recovery** | Remove the threat and restore service | Replace infected instances (immutable), rotate keys |
| **Post-mortem** | Root cause analysis, prevent recurrence | Reconstruct the timeline, improve policy |

## Cloud Isolation Patterns

### IAM-Based Isolation

| Situation | Action | Vendor-specific method |
| --- | --- | --- |
| **Leaked API keys or credentials** | Disable the key and separately revoke sessions and tokens already issued | AWS: disable the access key and revoke affected role sessions. Azure: revoke Microsoft Entra ID user sessions. Google Cloud: disable the compromised service account key. If existing short-lived credentials must also be revoked, disable the service account |
| **Compromised roles or permissions** | Restrict the compromised principal’s permissions and verify that issued sessions are blocked | AWS: revoke role sessions and keep a persistent Deny by updating the role trust policy or using an SCP or permissions boundary (session revocation blocks only credentials issued before the cutoff). Azure: block user access and revoke sessions. Google Cloud: review and revoke IAM roles granted to the compromised principal |
| **Entire account compromised** | Restrict access at the account, subscription, or project level and preserve evidence collection and recovery access | Coordinate through the organization’s management account and vendor support. Verify the impact and recovery permissions before applying restrictions |

### Network-Based Isolation

| Action | Method |
| --- | --- |
| **Instance isolation** | Restrict inbound and outbound traffic and verify existing connections are blocked. Replacing an Amazon EC2 security group alone can leave existing tracked connections open |
| **Subnet isolation** | Restrict traffic crossing the subnet boundary with network ACLs and verify what was blocked |
| **DNS sinkhole** | Redirect malicious domains to a sinkhole in internal DNS |

:::caution
**Collect volatile evidence before terminating an instance.** Capture memory and active connection information, and take separate disk snapshots. Choose the collection order and isolation scope based on the risk of the incident spreading.
:::

## Evidence Preservation

| Evidence type | Collection method | Storage location |
| --- | --- | --- |
| **Disk** | EBS/Managed Disk snapshot | Encrypted storage in a dedicated forensics account |
| **Memory** | Collect from the running instance using a tested tool (for example, launch the collector with AWS Systems Manager Run Command) | S3/Blob (encrypted) |
| **Logs** | Extend CloudTrail/Activity Log/Audit Log retention | Separate log archive account (tamper-resistant) |
| **Network** | VPC Flow Logs, DNS query logs | Long-term retention storage |
| **Timeline** | Chronological reconstruction of events | Incident response documentation |

## Vendor Incident Response Tools

| Area | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **Detection** | GuardDuty | Defender for Cloud | Security Command Center | Cloud Guard |
| **Investigation** | Amazon Detective, AWS Security Incident Response | Microsoft Sentinel (Defender portal) | Google Security Operations (a component of Google Unified Security) | Oracle Log Analytics |
| **Automated response** | EventBridge → Lambda/Step Functions | Microsoft Sentinel playbooks (Logic Apps) | Cloud Run functions / Workflows | Events → Functions |
| **Forensics** | Snapshot + SSM + Athena (log queries) | Disk Snapshot + Log Analytics | Disk Snapshot + BigQuery | Block Volume Backup + Logging |
| **Long-term log retention** | Amazon S3 (Object Lock) | Azure Blob Storage (immutable storage) | Cloud Storage (Bucket Lock) | Object Storage (Retention Rules) |

## Advance Preparation

Things to prepare **before** an incident occurs:

- [ ] **Dedicated forensics account** — a separate account/subscription/project for isolating and preserving evidence
- [ ] **Emergency access (break-glass) accounts** — reserve for emergencies, regularly verify access if the usual authentication path fails, and audit each use
- [ ] **Log retention policy** — retain audit logs (CloudTrail/Activity Log/Audit Log/OCI Audit) for at least one year (with tamper-resistance settings)
- [ ] **Communication plan** — contact information for the security team, executives, legal, and vendor support
- [ ] **Runbook** — documented response procedures per incident type (IAM key leak, data breach, ransomware, etc.)
- [ ] **Regular drills** — a tabletop exercise (scenario-based simulation) at least once per quarter

## Ongoing Practices

- **Regular drills (tabletop exercises)** — run scenario-based simulations at least once a quarter to maintain response capability.
- **Playbook updates** — immediately incorporate improvements discovered from real incidents or drills into the playbook.
- **Feed back post-mortem findings** — feed root cause analysis results from incidents back into detection rules and response procedures.

## Common Mistakes

- **Writing the runbook only after an incident occurs** — facing an incident without advance preparation leads to delayed decisions, lost evidence, and expanded damage
- **Terminating a compromised instance immediately** — volatile evidence such as memory and active connection information can be lost. Collect the required data before termination.
- **Relying on default audit log retention** — check the default for each log type and configure export or separate retention for the investigation window you need.

## Checklist

- [ ] Have you written runbooks per incident type (IAM key leak, data breach, ransomware) in advance and conducted regular drills?
- [ ] Do you keep a dedicated forensics account separate, and retain audit logs for at least one year with tamper-resistance settings?
- [ ] Is a break-glass account prepared, with a defined post-use audit procedure?

## References

### AWS

- [AWS Security Incident Response User Guide](https://docs.aws.amazon.com/security-ir/latest/userguide/)
- [AWS Security Incident Response service](https://aws.amazon.com/security-incident-response/) — a managed service for automated monitoring and triage of findings, AI-powered investigation, containment support, and 24/7 access to response engineers

### Azure

- [Azure Security Incident Response](https://learn.microsoft.com/azure/security/fundamentals/incident-response-overview)

### Google Cloud

- [Google Cloud Responding to Security Incidents](https://docs.cloud.google.com/docs/security/incident-response)

### OCI

- [OCI Security Best Practices](https://docs.oracle.com/en-us/iaas/Content/Security/Concepts/security_guide.htm)

### Standards and community

- [NIST SP 800-61 Rev.3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management (CSF 2.0 Community Profile)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [SANS Incident Handler's Handbook](https://www.sans.org/white-papers/33901/)

:::note
NIST SP 800-61 Rev.3 was finalized in April 2025. It supersedes Rev.2 and transitions from a "Computer Security Incident Handling Guide" to an "Incident Response Recommendations and Considerations for Cybersecurity Risk Management" document aligned with the NIST CSF 2.0. Review your response procedures against the new framework.
:::
