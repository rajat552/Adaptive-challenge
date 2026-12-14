# Validation Report — `phase3-v3-tp-20` Re-Test

**Decision:** **`CONDITIONAL PASS`** (`15 / 20` [`75%`] accepted, `5 / 20` quarantined)

---

## 1. Batch-Wise Validation Table

| Batch Tag | Req | Actual | Valid JSON | Strict Schema | Bare-Str Tactic | `Defense Evasion` | Invalid MITRE | Tactic Mismatch | Ungrounded Ev | Dups / V2 Reuse | Accepted | Quarantined |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `soc_triage_p3_v3_tp_core` | 10 | 10 | 10 | 9 | **0** | 1 | 0 | 2 | 1 | 0 / 0 | **6** | **4** |
| `soc_triage_p3_v3_tp_underrep` | 10 | 10 | 10 | 10 | **0** | 0 | 0 | 1 | 0 | 0 / 0 | **9** | **1** |
| **Total** | **20** | **20** | **20** | **19** | **0** | **1** | **0** | **3** | **1** | **0 / 0** | **15** | **5** |

## 2. Exact Quarantine Reasons (`5` Rows)
- `soc_triage_p3_v3_tp_core`:
  - Row `0`: `schema_invalid` (`'Defense Evasion'` emitted once)
  - Row `1`: `ungrounded_evidence_indicators`
  - Rows `3, 8`: `tactic_technique_mismatch`
- `soc_triage_p3_v3_tp_underrep`:
  - `1` row: `tactic_technique_mismatch` (`9/10` clean!)

## 3. Leakage & Integrity
- **Eval Overlap (`eval_250.jsonl` & `eval_249_blind.jsonl`):** **`0`** exact, **`0`** canonical, **`0`** near-duplicates.
- **V2 Smoke-Test Reuse:** **`0`** rows reused.
