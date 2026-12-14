# Phase 3 V3 True-Positive Re-Test (`phase3-v3-tp-20`)

**Decision:** **`CONDITIONAL PASS`** (`15/20` [`75%`] accepted, `5/20` quarantined; up from `2/20` [`10%`] in V2 TP batches)  
**Credits Spent:** `2 Credits` (`1,239 -> 1,237` remaining; `887` above `350`-credit reserve)

---

## 1. Batches & Raw Artifacts (`raw/`, Immutable)
| Batch Tag | Dataset ID | Adaption Name | Rows | Raw File | SHA-256 (prefix) |
|---|---|---|---:|---|---|
| `soc_triage_p3_v3_tp_core` | `b3ac3ce0-bac1-4458-9989-f9629985d547` | `tier1_soc_alert_triage` | 10 | `raw/p3-v3-tp-core.jsonl` | `9d4ec484c243...` |
| `soc_triage_p3_v3_tp_underrep` | `59d79b00-5c66-49bb-a7bc-16b7479c8251` | `soc_mitre_triage_alerts` | 10 | `raw/p3-v3-tp-underrep.jsonl` | See `generation-metadata.json` |

## 2. Key Takeaway
- **Bare-string `mitre_tactic` defect eliminated (`0/20`).**
- `soc_triage_p3_v3_tp_underrep` jumped from `0/10` (V2) to **`9/10` accepted** (`10/10` strict schema-valid).
- `soc_triage_p3_v3_tp_core` jumped from `2/10` (V2) to **`6/10` accepted** (`9/10` strict schema-valid).
- `5/20` isolated rows were quarantined (`1` `'Defense Evasion'`, `3` tactic-technique mismatches, `1` ungrounded evidence); `0` eval leakage, `0` invalid/revoked MITRE IDs.
