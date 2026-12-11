# Model Selection & Training Strategy — `SOC-Triage-LM`

**Updated:** December 11, 2026 (Post-Validation Correction)  
**Source of Truth:** `https://docs.adaptionlabs.ai/autoscientist/supported-models/` (VERIFIED)

---

## 1. Candidate Comparison: `google/gemma-3-4b-it` vs `Qwen/Qwen3.5-0.8B` vs `Qwen/Qwen3.5-4B`

| Property | `google/gemma-3-4b-it` (**Primary**) | `Qwen/Qwen3.5-0.8B` (**Lightweight Fallback**) | `Qwen/Qwen3.5-4B` (**Deferred / Unverified for Text-Only**) |
|---|---|---|---|
| **Adaption Table** | `SFT / Alignment` (**Text**) | `SFT / Alignment` (**Text**) | `SFT / Alignment (multimodal)` |
| **Text-only SFT compatibility** | **VERIFIED** (dedicated text model; separate `-VLM` exists) | **VERIFIED** (dedicated text model) | **UNVERIFIED / NOT DOCUMENTED** (multimodal table; warm-start docs reject text-only export/load) |
| **Parameters** | 4B | 0.8B | 4B |
| **Supported Methods** | SFT, DPO | SFT, DPO | SFT, DPO |
| **Supported `training_type`** | `lora`, `full` | `lora` | `lora` |
| **Reasoning Flag** | `false` | `false` | `true` |
| **Min Effective Rows (SFT)** | 1,000 | 1,000 | 1,000 (multimodal jobs note >1,000 & no augmentation) |
| **Warm Start** | `no` | `no` | `yes` (full VLM weights only) |
| **SFT / DPO Context** | 131,072 / 65,536 | 131,072 / 131,072 | 131,072 / 65,536 |
| **Max Batch (SFT/DPO)** | 8 / 8 (Grad accum 1, Max `lora_r` 64) | 8 / 8 (Grad accum 1, Max `lora_r` 64) | 8 / 8 (Grad accum 1, Max `lora_r` 64) |

### Primary Recommendation: `google/gemma-3-4b-it`
**Why we switched from `Qwen/Qwen3.5-4B` to `google/gemma-3-4b-it`:**
1. **Guaranteed Text-Only SFT Compatibility:** `google/gemma-3-4b-it` is explicitly listed under Adaption's text-only `SFT / Alignment` table, eliminating the risk of a multimodal schema/column rejection (`Image Context`) during AutoScientist launch.
2. **Full Text Augmentation Support:** Text datasets for `google/gemma-3-4b-it` can use Adaptive Data / AutoScientist augmentation, whereas Adaption docs state multimodal datasets cannot currently be augmented.
3. **4B Sweet Spot & Open Release:** 131,072 SFT context easily fits verbose SIEM/EDR logs, `lora` & `full` are supported, and Gemma 3 4B IT is widely supported on Hugging Face and Kaggle Models.
4. **Backup (`Qwen/Qwen3.5-0.8B`):** Verified text-only `SFT / Alignment` model if ultra-low credit/compute footprint is needed, though 0.8B has lower capacity for complex multi-field JSON + 15-tactic MITRE reasoning.

---

## 2. SFT vs. DPO & LoRA Strategy

- **Training Method:** **SFT (`instruction_dataset`)**
  - **VERIFIED:** DPO (`alignment`) requires **12,000** preference pairs regardless of model size. SFT requires **1,000** effective rows for `google/gemma-3-4b-it`.
- **Adapter Strategy:** **LoRA** (`training_type="lora"`).
  - Exports `.tgz` containing `adapter_config.json`, `adapter_model.safetensors`, `tokenizer.json`, `trainer_state.json`.
  - Model cards on Hugging Face and Kaggle will explicitly declare `google/gemma-3-4b-it` as the base model and document `peft` adapter loading.

---

## 3. Credit & AutoScientist Configuration Rules (Corrected)

- **`autoscientist.create` has NO `estimate=True` parameter (VERIFIED).**
- **Pre-Launch Procedure:**
  1. Use `estimate=True` on supported **Adaptive Data** operations (`datasets.adapt`, `datasets.invent`, `datasets.augment`) before running them.
  2. Verify the actual organization **credit balance** in the Adaption dashboard.
  3. Call `autoscientist.recommend_hyperparams` (which returns derived hyperparameters without launching a run) and review `max_iterations=3`, `n_epochs=2–3`, `batch_size="max"` (resolves to `8`), `lora_r=16–32`, `lora_alpha=2*lora_r`.
  4. Obtain explicit user approval before launching any paid AutoScientist training run.

---

## 4. Baseline & Independent Evaluation Strategy

1. **Before Training (Gate 2):** Run unmodified `google/gemma-3-4b-it` on the **leakage-safe independent benchmark** (non-overlapping source templates + ~50 separately reviewed edge-case rows, never uploaded to Adaption) at `temperature=0.0`.
2. **Deterministic Metrics:**
   - JSON Schema Validity Rate (`research/output-json-schema.json`)
   - MITRE ATT&CK v20.1 Technique Micro-F1 & **Hallucinated/Deprecated-ID Rate (%)** (`scripts/validate_mitre_ids.py`)
   - Disposition Macro-F1 & Severity Weighted-F1
   - Verbatim Evidence Grounding Rate (%)
3. **After Training:** Evaluate the downloaded best-iteration checkpoint on the identical offline benchmark and report both AutoScientist `best_win_rate` and independent metric deltas.
