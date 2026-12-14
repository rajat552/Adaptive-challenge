# Validation Report — `phase3-v2-60` Smoke Test

**Decision:** **`CONDITIONAL PASS`** (`37 / 60` accepted, `23 / 60` quarantined)

---

## 1. Batch-Wise Validation Table

| Batch Tag | Req | Actual | Valid JSON | Strict Schema | Intended Disp | Invalid MITRE | Tactic Mismatch | Ungrounded Ev | Dups | Accepted | Quarantined |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `p3-smoke-tp-core` | 10 | 10 | 10 | 6 | 6 | 0 | 4 | 1 | 0 | **2** | **8** |
| `p3-smoke-tp-underrep` | 10 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | **10** |
| `p3-smoke-bp` | 10 | 10 | 10 | 10 | 10 | 0 | 0 | 0 | 0 | **10** | **0** |
| `p3-smoke-fp` | 10 | 10 | 10 | 9 | 9 | 0 | 0 | 1 | 0 | **8** | **2** |
| `p3-smoke-ie` | 10 | 10 | 10 | 10 | 10 | 0 | 0 | 2 | 0 | **8** | **2** |
| `p3-smoke-oos` | 10 | 10 | 10 | 10 | 10 | 0 | 0 | 1 | 0 | **9** | **1** |
| **Total** | **60** | **60** | **60** | **45** | **45** | **0** | **4** | **5** | **0** | **37** | **23** |

---

## 2. Exact Quarantine Reasons (`23` Rows)
- **`p3-smoke-tp-underrep` (`10` rows — `0..9`):** All `10` failed strict schema because `mitre_tactic` was a bare string (`"Defense Impairment"`, `"Stealth"`, `"Collection"`, `"Discovery"`, `"Exfiltration"`, `"Reconnaissance"`) instead of a JSON array.
- **`p3-smoke-tp-core` (`8` rows):**
  - Rows `0, 9`: `mitre_tactic` was a bare string (`'Initial Access'`, `'Execution'`).
  - Rows `1, 8`: `'Defense Evasion'` emitted instead of v20.1 `'Stealth'` / `'Defense Impairment'`.
  - Rows `2, 5, 6, 7`: `tactic_technique_mismatch` (Row `6` also had `ungrounded_evidence_indicators`).
- **`p3-smoke-fp` (`2` rows):** Row `3` (`ungrounded_evidence_indicators`), Row `7` (nested `enhanced_completion` key in JSON).
- **`p3-smoke-ie` (`2` rows):** Rows `4, 9` (`ungrounded_evidence_indicators`).
- **`p3-smoke-oos` (`1` row):** Row `7` (`ungrounded_evidence_indicators`).

## 3. Leakage & Integrity
- **Eval Overlap (`eval_250.jsonl` & `eval_249_blind.jsonl`):** **`0`** exact, **`0`** canonical, **`0`** near-duplicates (`Jaccard ≥ 0.80`).
- **Internal Duplicates:** **`0`** exact, **`0`** canonical.
