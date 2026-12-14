# Phase 3 Smoke-Test Plan — `v2` Prompts (`60` Rows)

**Status:** **PREPARED / NOT STARTED** (`0` credits spent)  
**Estimated Cost:** **`6 Credits`** (`6 × 1 Credit` per `10`-row Text `instruction_dataset` request)

---

## 1. Purpose
Before spending `220` credits on the `2,200`-row main dataset, run a **60-row (`6 × 10`) smoke test** using the exact 6 Phase 3 batch prompts under `experiments/training/prompts/` to verify that the v2 prompt fixes resolve the Phase 2 quarantine defects.

## 2. Smoke-Test Batch Matrix
| Smoke Batch | Prompt File | Rows | Target Disposition | Live UI Quote |
|---|---|---:|---|---:|
| `p3-smoke-tp-core` | `experiments/training/prompts/batch-a-true-positive-core.md` | 10 | `true_positive` (core) | `1 Credit` |
| `p3-smoke-tp-underrep` | `experiments/training/prompts/batch-b-true-positive-underrep.md` | 10 | `true_positive` (underrep) | `1 Credit` |
| `p3-smoke-bp` | `experiments/training/prompts/batch-c-benign-positive.md` | 10 | `benign_positive` | `1 Credit` |
| `p3-smoke-fp` | `experiments/training/prompts/batch-d-false-positive.md` | 10 | `false_positive` | `1 Credit` |
| `p3-smoke-ie` | `experiments/training/prompts/batch-e-insufficient-evidence.md` | 10 | `insufficient_evidence` | `1 Credit` |
| `p3-smoke-oos` | `experiments/training/prompts/batch-f-out-of-scope.md` | 10 | `out_of_scope` | `1 Credit` |
| **Total** | — | **60** | **All 5 dispositions** | **`6 Credits`** |

## 3. Mandatory Pass Gates (Local `scripts/validate_invent_pilot.py`)
1. `0` occurrences of legacy `'Defense Evasion'` (strict schema validity `≥ 95%`).
2. `0` invalid, deprecated, or revoked MITRE ATT&CK Enterprise v20.1 IDs, and exact tactic-technique `kill_chain_phases` alignment.
3. Clear `benign_positive` (authorized activity) vs. `false_positive` (erroneous/unsupported detection) separation.
4. Verbatim `evidence_indicators` grounding (`≥ 98%`) with no paraphrased strings.
5. `0` exact, canonical, or near-duplicate (`Jaccard ≥ 0.80`) overlaps against `eval_250.jsonl` and `eval_249_blind.jsonl`.
