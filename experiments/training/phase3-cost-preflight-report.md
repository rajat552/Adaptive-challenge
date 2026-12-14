# Phase 3 Cost Preflight & Training Readiness Report

**Decision:** **`DATASET COST PREFLIGHT COMPLETE — TRAINING COST STILL UNVERIFIED`**  
**Date:** December 14, 2026  
**Verified Balance:** **`1,245 Credits`** (`/app/plans`, Free plan; `0` credits spent in preflight)  
**Mandatory Reserve:** **`≥ 350 Credits`** (`895 Credits` spendable envelope)

---

## 1. Repository State & Six Main-Batch Prompt Audit
- **Root & Branch:** `C:/Users/LENOVO/OneDrive/Desktop/Adaptive challenge` (`main`)
- **Batch Sum Verified:** `800 + 400 + 300 + 350 + 200 + 150 = 2,200` requested rows across all 6 files in `experiments/training/prompts/`.
- **Taxonomy & Contract Audit:** All 6 prompts are within `10,000` chars (`713–1,660` chars), enforce `enhanced_prompt` + `enhanced_completion`, forbid `'Defense Evasion'`, and use only active Enterprise v20.1 IDs and exact `kill_chain_phases` tactics.

## 2. Live Invent Cost Estimates (`/app/invent/.../summary`, `0.1 credits/row`)
*(Note: `ADAPTION_API_KEY` is not set and `adaption` SDK is not installed locally; live quotes were retrieved directly from the authenticated Adaption UI Credit Summary without clicking `Launch`.)*

| Batch | Rows | Prompt SHA-256 (prefix) | Live UI Estimate |
|---|---:|---|---:|
| `phase3-tp-core-v1` | 800 | `1a98ad7cfb21...` | `80 Credits` |
| `phase3-tp-underrep-v1` | 400 | `341e13240b04...` | `40 Credits` |
| `phase3-bp-v1` | 300 | `8ef7d95d9ab6...` | `30 Credits` |
| `phase3-fp-v1` | 350 | `824fd96e0792...` | `35 Credits` |
| `phase3-ie-v1` | 200 | `bc6b23922b91...` | `20 Credits` |
| `phase3-oos-v1` | 150 | `4b05d1853daa...` | `15 Credits` |
| **Main Dataset Total** | **2,200** | — | **`220 Credits`** |
| **60-Row Smoke Test (`6 × 10`)** | **60** | — | **`6 Credits`** |
| **Combined Dataset Total** | **2,260** | — | **`226 Credits`** |

- **Remaining Balance After Smoke Test + Main Dataset:** `1,245 − 226 =` **`1,019 Credits`** (`669 Credits` above the `350`-credit reserve).

## 3. AutoScientist Model & Readiness Findings
- **SFT & LoRA:** Confirmed available in both UI (`Instruction Tuning` -> `LoRA`) and SDK (`training_method="sft"`, `lora=True`, `lora_r=16`, `lora_alpha=32`).
- **`google/gemma-3-4b-it`:** Confirmed supported in the SDK/docs (`min_rows=1,000`, `max_batch=8`, `SFT context=131,072`). **Important UI finding:** the `/finetune/hyperparameters` `Tiny AutoScientist` dropdown lists `Gemma 3 4B PT` (`google/gemma-3-4b-pt`), not `google/gemma-3-4b-it`, so launching `google/gemma-3-4b-it` requires either `Edit launch JSON` on `/finetune/confirm` or the Python SDK (`client.autoscientist.create(model="google/gemma-3-4b-it", ...)`).
- **Consolidating the 6 Batches:** Supported via `/app/autoscientist` multi-dataset checkboxes or `client.datasets.combine.validate(...)` + `client.datasets.combine.create(...)`.
- **Augmentation Warning:** `/finetune/augmentation` defaults to `+9,975` rows each for `SAME DOMAINS` and `OTHER DOMAINS`—must be set to `0` (disabled) so unnecessary augmentation credits are not spent.
- **Training Cost:** **UNVERIFIED** (`autoscientist.create` has no `estimate=True`, and `/finetune/confirm` only displays the final itemized order price after clicking `Continue`).

## 4. Recommended Next Execution Order
1. Approve and run the **6-credit (`60`-row) v2 smoke test** first and validate locally with `scripts/validate_invent_pilot.py`.
2. If smoke test passes, approve and run the **220-credit (`2,200`-row) main batches**, validate locally (`≥ 1,000` clean rows), and consolidate for AutoScientist.
3. Configure AutoScientist (`google/gemma-3-4b-it`, SFT + LoRA, augmentation `0`), inspect the final order price on the confirmation summary, and verify remaining balance `≥ 350` before launching training.
