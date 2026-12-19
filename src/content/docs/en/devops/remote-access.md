---
title: "Remote Access Management"
description: "Compares managed services for accessing target instances without assigning them public IP addresses."
---

> Last reviewed: September 2026

## Overview

:::note[Prerequisites and related documents]
For network isolation and subnet design, see [VPC and Subnets](../../networking/vpc-subnet/); for identity and permission control, see [IAM](../../security/iam/) first. This document focuses on managed remote access that reaches instances without exposing public IPs.
:::

SSH and RDP are common server administration protocols. Direct access over the internet requires care around management port exposure and SSH key handling.

Cloud vendors provide **agent-based or proxy-based** managed access services, enabling secure access to instances in a private subnet without a public IP.

## Traditional Access vs Managed Access

| Item | Traditional (direct SSH/RDP) | Managed service |
| --- | --- | --- |
| **Target public IP** | Required for direct access over the internet | Not required |
| **Port access** | Allow clients to reach the target SSH/RDP port | Agents connect outbound, proxies require scoped inbound access to the target port |
| **Credential management** | Manage host credentials directly | IAM or equivalent controls service access. Host authentication depends on the connection method |
| **Audit logs** | Configure host logs | Configure access auditing and session capture according to service capabilities |
| **Network path** | Client → target | Service channel or managed proxy → target |

## Vendor Service Comparison

| Item | AWS | Azure | Google Cloud | OCI |
| --- | --- | --- | --- | --- |
| **Service name** | [Systems Manager Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html) | [Azure Bastion](https://learn.microsoft.com/azure/bastion/bastion-overview) | [Identity-Aware Proxy (IAP)](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding) | [OCI Bastion](https://docs.oracle.com/en-us/iaas/Content/Bastion/home.htm) |
| **Method** | Agent-based (SSM Agent) | Proxy-based (PaaS) | Proxy-based (TCP forwarding) | Proxy-based (managed Bastion) |
| **Target public IP required** | No | No | No | No |
| **Target inbound ports** | None for Session Manager (outbound HTTPS to service endpoints) | Allow Bastion to reach the SSH/RDP port | Allow IAP to reach the target TCP port | Allow the Bastion private endpoint to reach the target port |
| **Authentication and authorization** | IAM policies | Azure RBAC + VM sign-in credentials | IAM for tunnel access + VM sign-in credentials | IAM for session access + session SSH key |
| **Access auditing and session capture** | CloudTrail / S3 or CloudWatch Logs | Bastion diagnostic logs / Premium session recording | Cloud Audit Logs | OCI Audit |
| **File transfer** | SCP over SSH sessions | Native client with Standard or Premium | SCP over an IAP tunnel | Via an SSH tunnel |
| **Cost** | No additional service charge for EC2 sessions | Developer is free, dedicated SKUs incur hourly and data transfer charges | Basic IAP for Google Cloud resources has no additional charge | No charge for Bastion itself |

## Key Differences

**AWS Systems Manager Session Manager** — Configure SSM Agent, the required IAM permissions, and service endpoint connectivity for managed nodes. Port forwarding can reach other resources accessible from the managed node, such as RDS. The legacy Session Manager console page is scheduled for deprecation on December 31, 2026. You can start sessions, view history, and manage preferences in the unified Systems Manager console.

**Azure Bastion** — Open SSH or RDP sessions in a browser through the Azure portal. The Premium SKU supports private-only deployment, which requires no public IP on the bastion itself.

**Google Cloud Identity-Aware Proxy (IAP)** — TCP forwarding connects to allowed TCP ports on target VMs, including SSH and RDP. IAP can also control access to web applications.

**OCI Bastion** — Set a time to live of up to three hours when creating a session. The session expires at the end of that period.

:::note
**Reducing VPN reliance:** With AWS Verified Access supporting TCP/SSH/RDP/DB protocols in addition to HTTP(S), VPN reliance can be greatly reduced for the supported protocols. For a comparison of each vendor's ZTNA service, see [Zero Trust](../../security/zero-trust/).
:::

## Practical Recommendations

### Access Frequency and Operational Maturity

The frequency of direct access (shell login) to an instance is an indicator of operational maturity. More frequent access signals a lack of automation.

| Maturity level | Shell access frequency | Characteristics |
| --- | --- | --- |
| **Level 1 — Manual operations** | Daily, frequent | Log checks, config changes, deploys done manually. A pattern of living on the server |
| **Level 2 — Partially automated** | Several times a week | Deployment automated via CI/CD, monitoring dashboards built. Access only during incidents |
| **Level 3 — Observability-based** | Several times a month | Logs/metrics/traces are centralized and most issues resolved from the console. Access only for exceptional debugging |
| **Level 4 — Immutable/serverless** | Almost never | Problems resolved by replacing instances. Shell access itself is treated as a security event |

To reduce shell access, automate the following (target: Level 3 or higher):

| What used to be done in a shell | Alternative |
| --- | --- |
| Checking logs (`tail -f`) | Centralize with [Monitoring](../../devops/monitoring/) (CloudWatch Logs / Azure Monitor / Cloud Logging) |
| Editing config files | [Configuration management service](../../security/secrets/) (Parameter Store, App Configuration) + dynamic reload |
| Installing/updating packages | [Patch Manager](../../devops/patch-and-vulnerability/) + golden image pipeline |
| Restarting a service | Run Command or replacing an instance via Auto Scaling |
| Cleaning up disk space | CloudWatch Agent alert + automated script (EventBridge → Lambda) |
| Debugging (strace, tcpdump) | Mostly resolved with [observability](../../devops/observability/) tools. Session access only when unavoidable |

:::note
Think of it as: "**whenever you need to log into a server, that's an opportunity to automate it**." Regularly reviewing access logs to identify recurring reasons for access, and automating that work, naturally reduces access frequency.
:::

### Designing an Access Control Policy

Since shell access can't be eliminated entirely, design a policy for **who can access, when, and under what conditions**.

| Policy item | Recommendation |
| --- | --- |
| **Standing access** | Don't grant it. Use a Just-In-Time (JIT) approach: request when needed → approve → grant time-limited access |
| **Production access** | Require at least dual approval (dual control). Session recording is mandatory |
| **Development/test access** | Team-level autonomy, but with log recording |
| **Break-glass access** | A predefined emergency role. Post-hoc audit is mandatory. Reason must be recorded within 24 hours |
| **Access review** | Review access logs monthly. Identify unnecessary access patterns → automate |

**Examples of JIT access implementation:**

- **AWS** — Configure node access requests and approval policies with Systems Manager Just-in-time node access
- **Azure** — Limit role activation duration in Privileged Identity Management (PIM) and require approval when needed
- **Google Cloud** — PAM (Privileged Access Manager) — Just-In-Time access request/approval
- **OCI** — Use IAM policies to restrict who can create Bastion sessions and set the session TTL (up to three hours)

### Access Method Selection Criteria

| Situation | Recommendation |
| --- | --- |
| Routine operations (log checks, config changes) | Use a managed service |
| Emergency incident response | Managed service + pre-configured permissions (break-glass) |
| Bulk command execution across servers | AWS Run Command / Azure Run Command |
| Temporary access to dev/test environments | IAP tunnel or Session Manager port forwarding |
| SSH keys required by regulation | OCI Bastion (SSH key-based session) |

### Security Hardening Tips

- **Enforce MFA** — Set IAM policy to require MFA when starting a session
- **Session time limits** — Set an idle timeout and a maximum session duration
- **Centralize logging** — Send all session logs to a SIEM to detect anomalous access
- **Least privilege** — Scope the policy so access is limited to specific instances/tags
- **Network isolation** — Keep private subnets even when using a managed service

### Session Logging and Audit Trail

Shell access needs to be recorded: **who, when, on which instance, and what was executed**. This is the key evidence for audit response and incident analysis.

**Two layers of logs are needed:**

1. **API/management layer** — Records the act of "starting/ending a session" itself (who, when, where)
2. **Session layer** — Records "the commands and output executed within the session" (what was done)

| Vendor | API/management log | Session content log | Storage location |
| --- | --- | --- | --- |
| AWS | **CloudTrail** (`StartSession`, `TerminateSession`, `SendCommand`) | Session Manager shell input and output (requires configuration) | CloudTrail → S3, session logs → S3/CloudWatch Logs |
| Azure | Bastion diagnostic logs (connection metadata) | Graphical session recording in Premium | Diagnostic logs → Log Analytics or another configured destination, recordings → Blob Storage |
| Google Cloud | **Cloud Audit Logs** (IAP authorization events) | Configure on the target OS as needed | Audit logs → Cloud Logging |
| OCI | **OCI Audit** (Bastion API calls) | Configure on the target OS as needed | API audit logs → OCI Audit |

**CloudTrail integration (AWS example):**

CloudTrail automatically records the "management actions" of session access:

- `StartSession` — Who opened a session on which instance (user ARN, instance ID, time)
- `TerminateSession` — Time the API was called to terminate a session
- `SendCommand` (Run Command) — Request to run a remote command
- To detect anomalous access, send audit logs to the monitoring tools used for [security posture management](../../security/security-posture/) and configure detection rules.

**Logging configuration checklist:**

- [ ] Check that each service collects the required API audit and access events
- [ ] Enable session content logging (AWS: configure S3/CloudWatch in Session Manager Preferences)
- [ ] Enable command input/output recording (disabled by default on AWS — must be explicitly turned on)
- [ ] Set log retention according to applicable regulations and organizational policy
- [ ] Encrypt logs (encrypt at rest with KMS/Key Vault)
- [ ] Check that tamper protection is compatible with the recording service
- [ ] SIEM integration (detect anomalous patterns: access at unusual hours, mass command execution, access to unapproved instances)

:::caution
**Configure logging to capture AWS Session Manager shell input and output.** Select S3 or CloudWatch Logs in session preferences. Session Manager cannot record the contents of SSH or port-forwarding sessions.
:::

## Common Mistakes

- **Opening SSH port 22 to 0.0.0.0/0** — Keep management ports off the public internet. For proxy-based access, restrict the target port to the connection sources documented by the vendor.
- **Sharing a common SSH key across multiple team members** — You can't identify who connected. Use IAM-based authentication to track access per individual.
- **Leaving session logging disabled** — Enable recording for supported session types and verify that logs are collected for incident investigations.

## Checklist

- [ ] Do production instances have no public IP and get accessed only through a managed service (Session Manager/Bastion/IAP)?
- [ ] Is a JIT (Just-In-Time) approval workflow applied for production access?
- [ ] Have you verified command input/output capture for access methods that require it, and does retention meet compliance requirements?

## References

### AWS

- [AWS Systems Manager Session Manager Documentation](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html)
- [AWS Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html)

### Azure

- [Azure Bastion Documentation](https://learn.microsoft.com/azure/bastion/bastion-overview)
- [Azure Run Command](https://learn.microsoft.com/azure/virtual-machines/run-command-overview)

### Google Cloud

- [Google Cloud IAP TCP Forwarding Documentation](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)

### OCI

- [OCI Bastion Documentation](https://docs.oracle.com/en-us/iaas/Content/Bastion/home.htm)
- [OCI Bastion IAM policies](https://docs.oracle.com/en-us/iaas/Content/Bastion/Reference/bastionpolicyreference.htm)
