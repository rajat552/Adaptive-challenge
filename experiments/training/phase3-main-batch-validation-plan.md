# Phase 3 Main-Batch Validation & Sequential Execution Plan

**Target:** `2,200` requested rows across `6` sequential batches (`220` estimated credits)  
**Validator:** [`scripts/validate_invent_pilot.py`](../../scripts/validate_invent_pilot.py) (strict, no silent repairs)

---

## 1. Sequential Execution Order & Per-Batch Gates

Execute **one batch at a time** in this exact order:

| Order | Batch ID | Prompt Version | Rows | Observed Pilot Yield | Projected Clean | Stop Gate |
|---:|---|---|---:|---:|---:|---|
| 1 | `phase3-tp-core-v1` | `v3.1` (`batch-a-true-positive-core-v3.1.md`) | 800 | 60% (V3) | ~480 | Stop if clean yield < 50% or systematic `'Defense Evasion'` / bare-string `mitre_tactic` recurs |
| 2 | `phase3-tp-underrep-v1` | `v3.1` (`batch-b-true-positive-underrep-v3.1.md`) | 400 | 90% (V3) | ~360 | Stop if clean yield < 60% or tactic-mismatch > 20% |
| 3 | `phase3-bp-v1` | `v2` (`batch-c-benign-positive.md`) | 300 | 100% (V2) | ~300 | Stop if `mitre_technique_ids != []` or `severity != "low"` |
| 4 | `phase3-fp-v1` | `v2` (`batch-d-false-positive.md`) | 350 | 80% (V2) | ~280 | Stop if merged with `benign_positive` |
| 5 | `phase3-ie-v1` | `v2` (`batch-e-insufficient-evidence.md`) | 200 | 80% (V2) | ~160 | Stop if `severity != "unknown"` or `needs_human_review != true` |
| 6 | `phase3-oos-v1` | `v2` (`batch-f-out-of-scope.md`) | 150 | 90% (V2) | ~135 | Stop if `severity != "unknown"` or `needs_human_review != false` |
| **Total** | **6 Batches** | — | **2,200** | **77.95% weighted** | **~1,715** | Must retain **≥ 1,000** clean rows for Gemma 3 4B SFT |

*(Disclaimer: Projections are based on 10-row smoke-test samples, not guaranteed yields.)*

## 2. Per-Batch Protocol
1. Download raw `.jsonl` from Adaption and preserve byte-for-byte with SHA-256.
2. Run `python scripts/validate_invent_pilot.py --input <raw.jsonl> --out-dir experiments/training/batches/<batch_id>/ --dataset-id <id>`.
3. Verify `0` exact/canonical/near-duplicate leakage against `eval_250.jsonl` and `eval_249_blind.jsonl`.
4. Never include quarantined rows in the accepted training corpus.
