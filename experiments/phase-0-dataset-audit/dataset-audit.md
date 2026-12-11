# Dataset Audit — `SOC-Triage-LM` (Phase 0)

**Date:** December 11, 2026  
**Source Corpus:** `alirezaaminzadeh/soc-alert-attack-dataset` (Apache-2.0)  
**Pinned Taxonomy:** MITRE ATT&CK® Enterprise **v20.1** ([enterprise-attack-20.1.json](../../data/taxonomy/enterprise-attack-20.1.json))  
**Preparation Script:** [prepare_dataset.py](../../scripts/prepare_dataset.py)

---

## 1. Raw Source Statistics

| Split | Records | Parse Errors | Unique `event_id` | Unique `text` | Unique `raw_event` |
|---|---:|---:|---:|---:|---:|
| `train.jsonl` | 2,125 | 0 | 2,120 (5 duplicates) | 65 | 65 |
| `test.jsonl` | 375 | 0 | 375 | 62 | 62 |
| **Total** | **2,500** | **0** | **2,495** | **65** | **65** |

### Key Data-Quality Findings
1. **100% Template Overlap in `test.jsonl`:** All 62 unique `raw_event`/`text` templates in `test.jsonl` appear verbatim in `train.jsonl`.
2. **Missing & Inconsistent `attack_tactic`:** 1,810 of 2,500 rows (72.4%) have empty `attack_tactic`. Of the 690 rows with populated `attack_tactic`, **445** are inconsistent with MITRE ATT&CK Enterprise v20.1 `kill_chain_phases`.
3. **Empty `ioc_list`:** Empty on 1,750 of 2,500 rows (70.0%).
4. **Taxonomy Gaps:** Only **17** unique MITRE v20.1 technique IDs and **9 of 15** tactics appear in the raw corpus; `Reconnaissance`, `Resource Development`, `Defense Impairment`, `Collection`, `Exfiltration`, and `Impact` have 0 rows.
5. **Disposition Gap:** 100% of source rows are `true_positive` alerts; there are 0 `benign_positive`, `false_positive`, `insufficient_evidence`, or `out_of_scope` examples.

---

## 2. MITRE ATT&CK Enterprise v20.1 Validation

- **STIX Bundle:** 867 `attack-pattern` objects (`706` active: `227` techniques, `479` sub-techniques; `12` deprecated; `149` revoked).
- **Source Corpus Technique IDs:** 3,193 mentions across 17 unique IDs; **0** invalid, deprecated, or revoked IDs.
- **Tactic Resolution:** All `mitre_tactic` values in [eval_250.jsonl](../../data/processed/eval_250.jsonl) are deterministically resolved from `enterprise-attack-20.1.json`. In the 200 sampled `test.jsonl` records, **38** source `attack_tactic` mismatches were corrected.

---

## 3. Locked 250-Row Held-Out Evaluation Split (`eval_250.jsonl`)

- **File:** [eval_250.jsonl](../../data/processed/eval_250.jsonl) (SHA-256: `23a17fd4ad95c902654b6136d08715489c5c921dedbb090baf76631fbe7db495`)
- **Hash Manifest:** [eval_250_hashes.json](../../data/processed/eval_250_hashes.json)
- **Composition:**
  - **200** stratified original `test.jsonl` records (`original_test_200`)
  - **50** independently constructed edge cases (`12` `benign_positive`, `10` `false_positive`, `10` `insufficient_evidence`, `8` `out_of_scope`, `10` underrepresented v20.1 tactics covering `Reconnaissance`, `Resource Development`, `Defense Impairment`, `Collection`, `Exfiltration`, `Impact`, `Stealth`)
- **Disposition Distribution:** `true_positive`: 210, `benign_positive`: 12, `false_positive`: 10, `insufficient_evidence`: 10, `out_of_scope`: 8.
- **Severity Distribution:** `high`: 100, `critical`: 48, `medium`: 42, `low`: 42, `unknown`: 18.
- **Discrepancy & Mitigation:** Because `test.jsonl` spans only 62 unique templates (all present in `train.jsonl`), we excluded all **1,971** overlapping `train.jsonl` rows when generating [train_non_overlapping_templates.jsonl](../../data/processed/train_non_overlapping_templates.jsonl), leaving **11** non-overlapping source templates. Training data diversity will therefore rely primarily on Adaption **Invent a Dataset**.
