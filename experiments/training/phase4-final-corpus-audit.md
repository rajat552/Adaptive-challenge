# Phase 4 Final Training Corpus Audit — `SOC-Triage-LM`

**Corpus File:** [`experiments/training/soc-triage-lm-sft-train-v1.jsonl`](soc-triage-lm-sft-train-v1.jsonl)  
**SHA-256:** `5bde0d28bfd266345bbd9e2e4f3cc3cdd90d3e72060128da4137d2acea5b579b`  
**Size:** `1,967,982` bytes (verified) · **Total Rows:** **`1,795`** (`1,712` Main + `15` V3 + `37` V2 + `31` V1)  
**Training Columns:** `enhanced_prompt`, `enhanced_completion` (raw processing: `prompt -> enhanced_prompt`, `completion -> enhanced_completion`)

---

## 1. Reconciliation of All `488` Quarantined Main Rows
- `1,712` accepted + `488` quarantined = **`2,200`** raw rows (`0` overlap, **`0` unexplained rows**).
- Individual flag counts: `tactic_technique_mismatch` (`209`), `schema_invalid` (`170`), `wrong_batch_disposition` (`101`), `ungrounded_evidence_indicators` (`72`), `insufficient_evidence_must_have_empty_ids_and_None_tactic` (`49`), `insufficient_evidence_must_have_unknown_severity` (`49`), `true_positive_missing_mitre_technique_ids` (`10`), `canonical_duplicate` (`9`), `cross_batch_duplicate_of` (`4`).

## 2. Full `1,795`-Row Corpus Revalidation
- **Strict JSON Schema Valid:** **`1,795 / 1,795` (`100%`)**
- **Invalid/Revoked MITRE IDs:** **`0`** · **Tactic Mismatches:** **`0`** · **Ungrounded Evidence:** **`0`**
- **Global Exact / Canonical Duplicates:** **`0`** · **Quarantined:** **`0`**
- **Evaluation Leakage (`eval_250.jsonl` & `eval_249_blind.jsonl`):** **`0`** exact, **`0`** canonical, **`0`** near-duplicates.

## 3. MITRE Allowlist & Tactic Coverage (`phase4-mitre-allowlist-reconciliation.json`)
- **Total Unique Active Techniques:** `50` (`32` in the 38-technique allowlist + `18` additional valid active Enterprise v20.1 techniques verified in `enterprise-attack-20.1.json`).
- **Tactic Coverage:** `14` attack tactics + `"None"`. **`Defense Impairment` has `0` accepted rows** (documented as a transparent limitation; no additional data generated).
