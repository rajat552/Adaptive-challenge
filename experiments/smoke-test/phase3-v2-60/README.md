# Phase 3 v2 Smoke Test (`phase3-v2-60`)

**Status:** **Completed — `CONDITIONAL PASS`** (`37/60` accepted, `23/60` quarantined)  
**Credits Spent:** `6 Credits` (`1,245 -> 1,239` remaining; `889` above `350`-credit reserve)

---

## 1. Raw Batch Artifacts (`raw/`, Immutable)
| Batch Tag | Dataset ID | Adaption Name | Rows | Raw File | SHA-256 (prefix) |
|---|---|---|---:|---|---|
| `p3-smoke-tp-core` | `88e849ec-1644-4464-b55c-28b638cc6004` | `soc_true_positive_triage` | 10 | `raw/p3-smoke-tp-core.jsonl` | See `generation-metadata.json` |
| `p3-smoke-tp-underrep` | `2a5c3eb9-2903-4387-84ac-2a2ac28f9e0e` | `soc_tier1_mitre_alerts` | 10 | `raw/p3-smoke-tp-underrep.jsonl` | See `generation-metadata.json` |
| `p3-smoke-bp` | `c50a2965-c402-403e-a336-ad3aefa2e580` | `soc_benign_positive_triage` | 10 | `raw/p3-smoke-bp.jsonl` | See `generation-metadata.json` |
| `p3-smoke-fp` | `2e19d2a8-ed3d-4714-9dde-a942290b2a78` | `soc_tier1_false_positives` | 10 | `raw/p3-smoke-fp.jsonl` | See `generation-metadata.json` |
| `p3-smoke-ie` | `aac8f64e-7db4-4020-b7f3-f803c29a0987` | `soc_insufficient_evidence` | 10 | `raw/p3-smoke-ie.jsonl` | See `generation-metadata.json` |
| `p3-smoke-oos` | `a344b224-7671-44ab-91da-da88860d2a76` | `soc_triage_out_of_scope` | 10 | `raw/p3-smoke-oos.jsonl` | See `generation-metadata.json` |

## 2. Key Findings
- **Non-TP Batches Passed Strongly:** `p3-smoke-bp` (`10/10`), `p3-smoke-oos` (`9/10`), `p3-smoke-fp` (`8/10`), `p3-smoke-ie` (`8/10`), confirming `benign_positive` vs. `false_positive` separation works.
- **TP Batches Caught a Critical Prompt Bug:** `p3-smoke-tp-underrep` (`0/10` accepted) and `p3-smoke-tp-core` (`2/10` accepted) emitted `mitre_tactic` as a bare string (`"Stealth"`) instead of a JSON array (`["Stealth"]`), plus `2` `'Defense Evasion'` occurrences and `4` tactic-technique mismatches.
- **Remediation:** Created `experiments/training/prompts-v3/` for Batch A and Batch B before any 2,200-row main run.
