# Phase 3 Main Dataset Generation Strategy — `SOC-Triage-LM`

**Status:** **PREPARATION ONLY — GENERATION NOT STARTED**  
**Current Verified Balance:** `1,245` credits · **Mandatory Reserve:** `≥ 350` credits · **Spendable Envelope:** `≤ 895` credits

---

## 1. Why Class-Specific Batches Replace the Mixed Prompt
In Phase 2 (`invent-50`), a single mixed prompt generated `42/50` (`84%`) `true_positive` and **`0/50` (`0%`) `false_positive`**, while `19/50` (`38%`) were quarantined due to `'Defense Evasion'` (`5`), tactic-technique mismatches (`12`), and ungrounded evidence (`3`). Splitting Phase 3 into **6 dedicated batches** guarantees balanced coverage across all 5 dispositions (directly targeting the `0.2359` baseline disposition macro-F1) and all 15 MITRE v20.1 tactics (targeting `0.1026` MITRE micro-F1).

## 2. Conservative Clean-Yield Projections (Observed `62%` Pilot Rate)
| Scenario | Requested Rows | Observed `62%` Yield | Plus Accepted Pilot (`31`) | Meets `1,000`-Row Gemma 3 4B Min? |
|---|---:|---:|---:|---|
| **Low (`2,000` rows)** | 2,000 | **1,240** | 1,271 | **Yes** (+240 above min) |
| **Planned (`2,200` rows)** | 2,200 | **1,364** | 1,395 | **Yes** (+364 above min) |
| **High (`2,350` rows)** | 2,350 | **1,457** | 1,488 | **Yes** (+457 above min) |

*Note:* `62%` is the **observed** Phase 2 pilot acceptance rate (`31/50`). Higher yields (`e.g., 80%`) are **not** assumed. The `11` non-overlapping source templates in `data/processed/train_non_overlapping_templates.jsonl` use `{"prompt", "completion"}` and are **not** counted automatically without a documented conversion + `validate_invent_pilot.py` revalidation.

## 3. Estimate-Only Budget Procedure (Before Launching Any Batch)
1. Run `client.datasets.invent(..., estimate=True)` (or `/app/invent/.../summary` preview) for **each** of the 6 batches (`phase3-tp-core-v1` through `phase3-oos-v1`).
2. Sum all 6 `estimated_credits` values (historical reference: `200` for `2,000` rows, `220` for `2,200` rows, `235` for `2,350` rows — **not** current quotes until `estimate=True` runs).
3. Verify `1,245 - total_estimated_credits >= 350` (and leave sufficient headroom for **unverified** AutoScientist SFT + LoRA training). Stop if any quote compromises the `350`-credit reserve.

## 4. Post-Generation Provenance & Immutability Rules
- Save every raw batch download untouched with its SHA-256.
- Run `scripts/validate_invent_pilot.py` locally against `eval_250.jsonl` and `eval_249_blind.jsonl`.
- Never silently repair raw completions; any derived/merged training file must have its own version, source-row provenance (`batch_id`, `original_row_index`), transformation log, SHA-256 manifest, and full revalidation.
