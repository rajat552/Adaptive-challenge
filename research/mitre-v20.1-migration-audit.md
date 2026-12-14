# MITRE ATT&CK® Enterprise v20.1 Migration Audit

**Pinned Source:** [`data/taxonomy/enterprise-attack-20.1.json`](../data/taxonomy/enterprise-attack-20.1.json) (STIX 2.1)  
**Machine-Readable Audit:** [`research/mitre-v20.1-migration-audit.json`](mitre-v20.1-migration-audit.json)

---

## 1. Historical IDs & Exact STIX v20.1 Revocation Evidence

| Historical ID | Historical Name | Status in v20.1 | Historical Tactic | Exact Replacement (`revoked-by` STIX Relationship) | Replacement Tactic | STIX Relationship ID |
|---|---|---|---|---|---|---|
| `T1562.001` | Disable or Modify Tools | `revoked: true`, `x_mitre_deprecated: false` | `Stealth` (`stealth`) | **`T1685`** — Disable or Modify Tools | `Defense Impairment` | `relationship--30d508e7-2562-40aa-8ca2-9534dc411e22` |
| `T1070.001` | Clear Windows Event Logs | `revoked: true`, `x_mitre_deprecated: false` | `Stealth` (`stealth`) | **`T1685.005`** — Clear Windows Event Logs | `Defense Impairment` | `relationship--d0622b0a-96bd-4472-9c3c-c7992495dbe8` |
| `T1070.002` | Clear Linux or Mac System Logs | `revoked: true`, `x_mitre_deprecated: false` | `Stealth` (`stealth`) | **`T1685.006`** — Clear Linux or Mac System Logs | `Defense Impairment` | `relationship--4e73d184-d361-4411-ba5b-4d637ea21caa` |

*Correction Note:* Previous prose in `understanding.md` loosely stated that `T1562.001`, `T1070.001`, and `T1070.002` were replaced by techniques such as `T1686.003`, `T1685.001`, and `T1685.004`. Per the pinned v20.1 STIX `revoked-by` relationships, the exact replacements are `T1685`, `T1685.005`, and `T1685.006` respectively.

---

## 2. Exact Distinctions Between Active v20.1 Sub-Techniques

| ID | Name | Parent Technique (`subtechnique-of`) | Official Tactic (`kill_chain_phases`) | Scope Distinction |
|---|---|---|---|---|
| `T1685.001` | Disable or Modify Windows Event Log | `T1685` (Disable or Modify Tools) | `Defense Impairment` (`defense-impairment`) | Disabling/modifying Windows Event Log configuration or service; **not** log clearing (`T1685.005`). |
| `T1685.004` | Disable or Modify Linux Audit System Log | `T1685` (Disable or Modify Tools) | `Defense Impairment` (`defense-impairment`) | Disabling/modifying Linux auditd configuration or service; **not** log clearing (`T1685.006`). |
| `T1685.005` | Clear Windows Event Logs | `T1685` (Disable or Modify Tools) | `Defense Impairment` (`defense-impairment`) | Clearing Windows Event Logs (e.g., `wevtutil cl Security`); direct replacement for `T1070.001`. |
| `T1685.006` | Clear Linux or Mac System Logs | `T1685` (Disable or Modify Tools) | `Defense Impairment` (`defense-impairment`) | Clearing Linux/macOS system logs; direct replacement for `T1070.002`. |
| `T1686.003` | Windows Host Firewall | `T1686` (Disable or Modify System Firewall) | `Defense Impairment` (`defense-impairment`) | Modifying/disabling Windows Host Firewall (e.g., `netsh advfirewall`); **not** a replacement for `T1562.001`. |
