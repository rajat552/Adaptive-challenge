# Baseline Experiment — `gemma-3-4b-it-nf4-249`

**Experiment ID:** `gemma-3-4b-it-nf4-249`  
**Status:** **Completed** (Colab T4 inference completed; unretrieved Colab files marked `PENDING_IMPORT_FROM_COLAB`)  
**Authoritative Baseline:** `Gemma 3 4B IT — NF4 4-bit weights — FP32 compute — 249 blind evaluation records`

---

## 1. Confirmed Environment & Reproducibility Metadata

- **Model:** `google/gemma-3-4b-it` (`093f9f388b31de276ce2de164bdc2081324b9767`)
- **Hardware:** NVIDIA Tesla T4
- **Quantization / Compute:** `4-bit NF4 weights` | `FP32 compute`
- **Software Stack:** PyTorch `2.14.1+cu130` | Transformers `5.24.1` | BitsAndBytes `0.50.2`
- **Inference:** `temperature=0`, `do_sample=false`, `max_new_tokens=512`
- **System Prompt SHA-256:** `dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`
- **Blind Eval Dataset:** `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`)
- **Composition:** `199` original test + `50` edge cases = `249` records (`ALT-23DCCC6A` excluded)

---

## 2. Phase 1 Artifact Import Checklist

| Original Colab Artifact | Intended Repository Destination | Status | Privacy Classification | Verification Hash (SHA-256) |
|---|---|---|---|---|
| `README.md` | `experiments/baseline/gemma-3-4b-it-nf4-249/README.md` | Present locally | Public-safe | — |
| `run-metadata.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/run-metadata.json` | Present locally | Public-safe | — |
| `baseline-results.md` | `experiments/baseline/gemma-3-4b-it-nf4-249/baseline-results.md` | Present locally | Public-safe | — |
| `evaluation-results.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/evaluation-results.json` | Present locally | Public-safe | — |
| `system-prompt.md` | `experiments/baseline/gemma-3-4b-it-nf4-249/system-prompt.md` | `PENDING_IMPORT_FROM_COLAB` | Public-safe | `dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2` |
| `evaluation-manifest.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/evaluation-manifest.json` | `PENDING_IMPORT_FROM_COLAB` | Private (gitignored if contains row hashes) | `unknown` |
| `raw-predictions.jsonl` | `experiments/baseline/gemma-3-4b-it-nf4-249/raw-predictions.jsonl` | `PENDING_IMPORT_FROM_COLAB` | **Private (gitignored)** | `unknown` |
| `inference-failures.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/inference-failures.json` | `PENDING_IMPORT_FROM_COLAB` | Public-safe (0 failures) | `unknown` |
| `eval_249_blind.jsonl` | `data/processed/eval_249_blind.jsonl` | `PENDING_IMPORT_FROM_COLAB` | **Private (gitignored)** | `caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab` |
| `eval_249_blind_manifest.json` | `experiments/eval_249_blind_manifest.json` | `PENDING_IMPORT_FROM_COLAB` | **Private (gitignored)** | `unknown` |
| `evaluate_blind.py` | `scripts/evaluate_blind.py` | `PENDING_IMPORT_FROM_COLAB` | Public-safe | `unknown` |
