# Baseline Experiment — `gemma-3-4b-it-nf4-249`

**Experiment ID:** `gemma-3-4b-it-nf4-249`  
**Status:** **Completed & Verified Locally** (`soc_triage_phase1_import.zip` imported and SHA-256 verified)  
**Authoritative Baseline:** `Gemma 3 4B IT — NF4 4-bit weights — FP32 compute — 249 blind evaluation records`

---

## 1. Confirmed Environment & Reproducibility Metadata

- **Model:** `google/gemma-3-4b-it` (`093f9f388b31de276ce2de164bdc2081324b9767`)
- **Hardware:** NVIDIA Tesla T4
- **Quantization / Compute:** `4-bit NF4 weights` | `FP32` (`float32`) compute
- **Software Stack:** PyTorch `2.14.1+cu130` | Transformers `5.24.1` | BitsAndBytes `0.50.2`
- **Inference:** `temperature=0.0`, `do_sample=false`, `max_new_tokens=512`
- **Evaluation Timestamp:** `2026-12-11T18:24:21.555570+00:00`
- **System Prompt SHA-256:** `dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`
- **Blind Eval Dataset:** `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`)
- **Composition:** `199` original test + `50` edge cases = `249` records (`ALT-23DCCC6A` excluded)

---

## 2. Phase 1 Artifact Import Status (Verified)

### Public-Safe Project Artifacts (Committed / Trackable)
| Artifact | Repository Path | Status | Verification Hash (SHA-256) |
|---|---|---|---|
| `README.md` | `experiments/baseline/gemma-3-4b-it-nf4-249/README.md` | Verified locally | — |
| `baseline-results.md` | `experiments/baseline/gemma-3-4b-it-nf4-249/baseline-results.md` | Verified locally | — |
| `run-metadata.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/run-metadata.json` | **IMPORTED & VERIFIED** | `f6e52f093ddec513c56a8d34c553fb293262aac9b7b9f9203b920adfbf446370` |
| `evaluation-results.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/evaluation-results.json` | **IMPORTED & VERIFIED** | `759433f2b73b00de7c4ff345cee69d5a0c6db54cb6ade55fdf6164b8e6701e16` |
| `system-prompt.md` | `experiments/baseline/gemma-3-4b-it-nf4-249/system-prompt.md` | **IMPORTED & VERIFIED** | `dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2` |
| `inference-failures.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/inference-failures.json` | **IMPORTED & VERIFIED** (`[]`, 0 failures) | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `import-manifest.json` | `experiments/baseline/gemma-3-4b-it-nf4-249/import-manifest.json` | **IMPORTED & VERIFIED** | `7f1473f7e9329361423d4547df35dd38306dea55b53c8d4f3f00e9d9a5d2219e` |
| `evaluate_blind.py` | `scripts/evaluate_blind.py` | **IMPORTED & VERIFIED** | `1228c2306c0ab52ad362608fe27e3986284d4be18b32a197f87e15d8c49925f4` |

### Private Research Artifacts (Gitignored — Never Push or Publish)
| Artifact | Repository Path | Status | Verification Hash (SHA-256) |
|---|---|---|---|
| `eval_249_blind.jsonl` | `data/processed/eval_249_blind.jsonl` | **IMPORTED & VERIFIED** (gitignored) | `caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab` |
| `eval_249_blind_manifest.json` | `experiments/eval_249_blind_manifest.json` | **IMPORTED & VERIFIED** (gitignored) | `3d75e777cb8aa7e8d8129f6f2673b0fff09d31071835403ebcda3d9137977515` |
| `raw-predictions.jsonl` | `experiments/baseline/gemma-3-4b-it-nf4-249/raw-predictions.jsonl` | **IMPORTED & VERIFIED** (gitignored) | `2fd80639d9b44c1a3b98739784bb595edcdcbe0cfb2888711df533ceae80732a` |
