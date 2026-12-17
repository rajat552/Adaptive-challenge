# SOC-Triage-LM — Final Completion Initial Audit

**Audit Date:** 2026-12-16  
**Repository:** `C:/Users/LENOVO/OneDrive/Desktop/Adaptive challenge` (`main` branch, HEAD `bf8ebf6`)  
**Automated Tests:** `python -m pytest -q` → `11 passed in 13.19s`

## 1. Completed & Verified Artifacts
- **Phase 0 & 0.1:** Dataset audit, locked `data/processed/eval_250.jsonl`, and `data/taxonomy/enterprise-attack-20.1.json` (Enterprise ATT&CK v20.1).
- **Phase 1 (Authoritative Baseline):** `google/gemma-3-4b-it` (NF4 4-bit, revision `093f9f388b31de276ce2de164bdc2081324b9767`) evaluated on `data/processed/eval_249_blind.jsonl` (SHA-256 `caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`):
  - JSON parseable: `100%` | Strict JSON: `97.99%` | Disposition macro-F1: `0.2359` | Severity weighted-F1: `0.0981` | MITRE micro-F1: `0.1026` | Hallucinated ID rate: `14.61%` | Evidence grounding: `100%`.
- **Phase 2 & 3:** Consolidated training corpus `experiments/training/soc-triage-lm-sft-train-v1.jsonl` (`1,795` deduplicated rows, `enhanced_prompt` / `enhanced_completion`).
- **Phase 4 (AutoScientist SFT + LoRA):** Experiment `52dc3105-b0d7-4657-8035-956d57770d44` (`Qwen/Qwen3.5-4B`, `succeeded`, `3/3` iterations, `best_win_rate: 0.75`, `0 Credits` spent, `999 Credits` remaining).
- **Phase 5.2 (Checkpoint Artifact):** Downloaded `adaption_qwen3_5_4b_dataset_52dc3105.tgz` (`161,103,197` bytes, SHA-256 `77FFACD68A0BD350E661582489F1E6576BEA0DADF0BFE5492DC242ABCC7D2A24`) and extracted to `artifacts/adaption/qwen35-4b-experiment-52dc3105-b0d7-4657-8035-956d57770d44/extracted/`.

## 2. Recorded Discrepancies & Gaps
1. **Training Provenance:** `52dc3105-b0d7-4657-8035-956d57770d44` recorded `dataset_id: "b8ff4f20-1c04-46bd-ae48-de874c19b108"` and `column_mapping: {"prompt": "original_prompt", "completion": "fused_generation"}` (instead of `967b635d-ca99-449b-8d25-226f72aa1b68` / `enhanced_prompt` / `enhanced_completion`), and `target_win_rate: 0.7` (instead of `0.75`). Adaption does not expose `/logs`, `/iterations`, or `/preview` endpoints, so provenance remains `PROVENANCE INCONCLUSIVE`.
2. **Base-Model Identity:** `adapter_config.json` references `togethercomputer/Qwen3.5-4B` (`HTTP 401 Unauthorized` on Hugging Face), whereas the public candidate is `Qwen/Qwen3.5-4B` (`HTTP 200`).
3. **Blind Benchmark:** `eval_249_blind.jsonl` evaluation of the fine-tuned `Qwen/Qwen3.5-4B` LoRA adapter requires a GPU runtime (Google Colab) and has not yet been executed.
4. **Release & Submission Packaging:** `release/SOC-Triage-LM/`, `submission/SOC-Triage-LM/`, `demo/`, and final visualizations need to be assembled.
