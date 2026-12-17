# Phase 5 — Final Smoke Test & Validation Report

**Model:** `Qwen/Qwen3.5-4B` (public experimental base) + LoRA adapter `52dc3105-b0d7-4657-8035-956d57770d44`  
**Archive SHA-256:** `77FFACD68A0BD350E661582489F1E6576BEA0DADF0BFE5492DC242ABCC7D2A24`  
**Colab Notebook:** `notebooks/phase_5_3_colab_checkpoint_smoke_test.ipynb`  
**Inference Settings:** `enable_thinking=False`, `do_sample=False`, `max_new_tokens=512`

## 1. Smoke Test Summary (Non-Benchmark Alerts)

| Test ID | Scenario | Disposition | Severity | MITRE Tactic | MITRE Technique IDs | Structural Schema | Semantic Audit |
|---|---|---|---|---|---|---|---|
| `SMOKE-01-POWERSHELL` | Encoded PowerShell + outbound connection to documentation IP | `insufficient_evidence` | `medium` | `["None"]` *(corrected from `Command and Control`)* | `[]` *(corrected from `T1071.001`; use `T1059.001` only if PowerShell execution is confirmed)* | PASS | **CORRECTED** |
| `SMOKE-02-BRUTE-FORCE` | 47 failed SSH logins followed by 1 success (unknown MFA/device) | `insufficient_evidence` | `medium` | `["Credential Access"]` | `["T1110"]` | PASS | PASS |
| `SMOKE-03-BENIGN-ADMIN` | Authorized scheduled `unattended-upgrades` during `CHG-2026-1142` | `benign_positive` | `low` | `["None"]` | `[]` | PASS | PASS |

## 2. Semantic Correction Applied (Test 1)
- **Issue:** Assigning `T1071.001` (`Application Layer Protocol: Web Protocols`) merely because an outbound connection to a documentation IP existed is unsupported.
- **Correction:** Do not force `T1071.001`. Use `T1059.001` only when PowerShell execution is established by the alert evidence; otherwise use `mitre_tactic: ["None"]` and `mitre_technique_ids: []`.

## 3. Validation Checklist
- Output contract: 7 required fields (`research/output-json-schema.json`).
- Taxonomy: Pinned Enterprise ATT&CK v20.1 (`data/taxonomy/enterprise-attack-20.1.json`); `Defense Evasion` is not used.
- Containment & human review: Conservative containment and `needs_human_review: true` preserved for uncertain alerts.
