# CareWell Hospitals — Secure Medical Records Vault

**Microsoft Azure | Cloud architecture and security | AZ-104 / AZ-305 practical lab**

A defence-in-depth storage design for a fictional five-branch hospital group. This project demonstrates secure Azure storage, network isolation, identity-based authorization, data protection and monitoring with synthetic records only.

## The problem

CareWell's basement file server was encrypted by ransomware in the fictional assignment scenario. For three days, doctors could not access patient history, laboratory results, discharge summaries and X-ray records. Management wanted a secure cloud solution that controlled access, protected records from destructive changes and supported recovery.

## Architecture

![CareWell Azure architecture](architecture/architecture.png)

A doctor workstation without a public IP uses Azure Bastion for controlled RDP access. Private Link and a linked private DNS zone direct Blob Storage traffic to a private endpoint. Microsoft Entra ID controls data access, and a user-assigned managed identity allows Storage to use a customer-managed key from Key Vault.

## Security controls

| Service | Purpose |
| --- | --- |
| Virtual Network, subnets and NSG | Separate workloads and permit RDP only from the Bastion subnet. |
| Azure Bastion and Windows VM | Controlled administrative access without a VM public IP. |
| StorageV2, GRS and Private Link | Private Blob Storage access; public network, anonymous access and shared keys disabled. |
| Private DNS | Resolve the Blob endpoint to its private IP from the VNet. |
| Microsoft Entra ID and Azure RBAC | Least-privilege, container-scoped doctor read access; separate contributor identity. |
| Key Vault and managed identity | Customer-managed RSA encryption key, purge protection and firewall. Key Vault used selected networks and trusted-service bypass, not a private endpoint. |
| Blob versioning and soft delete | Preserve prior versions and recover eligible deleted data. |
| Time-based immutability | Protect final reports from deletion during retention. |
| Lifecycle management | Cool after 30 days, Archive after 180 days (with a 7-day tier-change condition), delete after 2,555 days, subject to active protection. |
| Azure Monitor / Log Analytics | Blob read, write and delete diagnostic categories configured. |

## Implementation phases

1. **Network foundation:** VNet, subnets, NSG, Bastion and private doctor VM.
2. **Identity and encryption:** managed identity, vault, RSA key and scoped key permissions.
3. **Hardened storage:** GRS, private endpoint, private DNS and customer-managed encryption.
4. **Access validation:** private and public access tests, lab/final containers, guest doctor and reader RBAC.
5. **Data protection:** immutability, historical version recovery, soft-delete recovery and lifecycle policy.
6. **Audit monitoring:** dedicated Log Analytics workspace and Blob diagnostic settings.

## Validation results

| Test | Observed result |
| --- | --- |
| RDP from Bastion / other source | Allowed / denied |
| Outside network Blob data access | Denied |
| Private DNS and TCP 443 | Private IP resolved; TCP succeeded |
| Private Blob access | Listing succeeded |
| Doctor downloads | Both lab and final reports downloaded |
| Doctor upload and modification | Denied |
| Contributor upload | Succeeded |
| Final-report deletion during retention | Blocked |
| Overwritten blob version recovery | Previous content restored |
| Deleted historical version recovery | Undelete succeeded |
| Lifecycle / diagnostics | Configured; aged-tier transitions and log ingestion were not observed |

## Project evidence

- [Selected sanitized Azure screenshots](evidence/README.md)
- [Exported lifecycle policy](policy/lifecycle.json)
- [Implementation report v2.0](docs/CareWell-Cloud-Architecture-Security-Report-v2.0.pdf)

The PDF and evidence are from a completed lab; this repository is a documentation portfolio, not a deployable production system. The original unredacted screenshots, tenant identifiers, access tokens and credentials are not included.

## Limitations and future improvements

- The full base-blob delete/restore exercise was not separately tested; historical version recovery was demonstrated.
- Audit routing was configured, but actual log ingestion and identity attribution were not verified.
- Defender for Storage was not enabled; the website was not integrated with the storage backend.
- Resource-group removal and guest cleanup were reported by the student, not independently live-verified.
- For production, validate disaster recovery and recovery objectives, use an approved outbound-connectivity design, review compliance and retention, implement continuous alerting, and automate repeatable deployments with infrastructure as code.

## Collaboration and security

Use focused commits, a feature branch and pull requests into `main`. Review changed files and CI before merging. Do not commit real patient records, credentials, raw portal screenshots or environment files. See [contributing guidelines](CONTRIBUTING.md) and [security policy](SECURITY.md).

**Author:** Ubaid Ullah · December 2026.  
Educational scenario, not a real hospital incident or compliance certification.
