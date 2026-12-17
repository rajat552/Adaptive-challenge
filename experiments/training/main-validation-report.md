# Phase 3 Main Dataset Validation Report

**Total Raw Generated:** `2,200` rows (`220` credits spent; `1,017` credits remaining; `667` above `350` reserve)  
**Accepted Clean Main Rows:** **`1,712`** (`77.82%` yield) · **Quarantined:** `488`  
**Combined Deduplicated SFT Corpus (`soc-triage-lm-sft-train-v1.jsonl`):** **`1,795` clean rows** (SHA-256: `5bde0d28bfd266345bbd9e2e4f3cc3cdd90d3e72060128da4137d2acea5b579b`)

---

## 1. Batch-Wise Results

| Batch ID | Dataset ID | Prompt Ver | Raw Rows | Schema Valid | Invalid MITRE | Tactic Mismatch | Ungrounded Ev | Eval Leakage | Accepted | Yield |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `phase3-tp-core-v1` | `3a495380-2351-4465-8ed1-93e18e800b8d` | `v3.1` | 800 | 735 | 0 | 94 | 24 | 0 | **610** | 76.2% |
| `phase3-tp-underrep-v1` | `9b811326-d4ba-4a89-8d8b-dd355d9eb149` | `v3.1` | 400 | 317 | 0 | 115 | 16 | 0 | **156** | 39.0% |
| `phase3-bp-v1` | `ac73c0b8-b965-47e8-b4c5-3295ac76923f` | `v2` | 300 | 295 | 0 | 0 | 11 | 0 | **284** | 94.7% |
| `phase3-fp-v1` | `edd94d26-e787-4f6d-b73d-67b3865c3bb9` | `v2` | 350 | 340 | 0 | 0 | 8 | 0 | **332** | 94.9% |
| `phase3-ie-v1` | `ff6c79f7-f13e-44b3-9424-5f20867253b7` | `v2` | 200 | 195 | 0 | 0 | 8 | 0 | **187** | 93.5% |
| `phase3-oos-v1` | `5c81c79d-bbfe-4110-809a-947b7c6ceb30` | `v2` | 150 | 148 | 0 | 0 | 5 | 0 | **143** | 95.3% |
| **Total** | — | — | **2,200** | **2,030** | **0** | **209** | **72** | **0** | **1,712** | **77.82%** |

---

## 2. Combined Clean SFT Corpus (`1,795` Rows)
- **Sources:** `1,712` (Phase 3 main) + `15` (V3 re-test) + `37` (V2 smoke test) + `31` (V1 pilot) = **`1,795` unique canonical rows** (clears `google/gemma-3-4b-it`'s `1,000`-row SFT minimum by `+795` rows).
- **Dispositions (Main `1,712`):** `true_positive`: `766`, `benign_positive`: `284`, `false_positive`: `332`, `insufficient_evidence`: `187`, `out_of_scope`: `143`.
- **MITRE Coverage:** `48` unique active Enterprise v20.1 techniques across `14` attack tactics + `"None"` (`Defense Impairment` had `0` accepted rows due to schema/tactic-mismatch quarantine in `tp-underrep`).
- **Privacy & Leakage:** `0` exact, `0` canonical, and `0` near-duplicate (`Jaccard ≥ 0.80`) overlaps with `eval_250.jsonl` or `eval_249_blind.jsonl`.
