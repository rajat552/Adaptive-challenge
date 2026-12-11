# Experiments Registry — `SOC-Triage-LM`

This directory is the authoritative record of experimental progress, dataset audits, baseline benchmarks, and future SFT/LoRA runs for **SOC-Triage-LM**.

---

## 1. Phase Timeline & Experiment Registry

| Phase / Experiment ID | Description | Dataset | Model | Status | Report / Artifacts |
|---|---|---|---|---|---|
| **Phase 0** (`phase-0-dataset-audit`) | Raw corpus audit, MITRE v20.1 STIX validation, 250-row eval lock | `alirezaaminzadeh/soc-alert-attack-dataset` → `eval_250.jsonl` | — | **Completed** | [dataset-audit.md](phase-0-dataset-audit/dataset-audit.md) |
| **Phase 0.1** (`phase-0.1-baseline-readiness`) | Colab GPU notebook, eval harness, SHA-256 transfer bundle | `eval_250.jsonl` | `google/gemma-3-4b-it` | **Completed** | [baseline-readiness.md](phase-0.1-baseline-readiness/baseline-readiness.md) |
| **Phase 1** (`gemma-3-4b-it-nf4-249`) | Authoritative unmodified base-model blind benchmark (NF4 4-bit, FP32 compute, Tesla T4) | `eval_249_blind.jsonl` (`199` test + `50` edge; `ALT-23DCCC6A` excluded) | `google/gemma-3-4b-it` (`093f9f38...`) | **Completed** (Colab artifacts `PENDING_IMPORT_FROM_COLAB`) | [baseline-results.md](baseline/gemma-3-4b-it-nf4-249/baseline-results.md) |
| **Phase 2** (`invent-50`) | Adaption `datasets.invent` 50-row pilot (`5` credits) | `pilot-dataset.jsonl` | — | **Planned (Not Started)** | [pilot/invent-50/README.md](pilot/invent-50/README.md) |
| **Phase 3** (`main-dataset`) | Main Invent (2,000–2,350 rows) + Adapt/Blueprint + Visualize | — | — | **Planned (Not Started)** | — |
| **Phase 4** (`autoscientist-sft-lora`) | AutoScientist SFT + LoRA training | Final v2 dataset | `google/gemma-3-4b-it` | **Planned (Not Started)** | [training/README.md](training/README.md) |
| **Phase 5** (`adapted-eval`) | Adapted LoRA model evaluation on `eval_249_blind.jsonl` | `eval_249_blind.jsonl` | `SOC-Triage-LM` LoRA | **Planned (Not Started)** | [adapted-model/README.md](adapted-model/README.md) |
| **Phase 6** (`comparison`) | Base vs. Adapted delta analysis | `eval_249_blind.jsonl` | Base vs. LoRA | **Planned (Not Started)** | [comparison/README.md](comparison/README.md) |

---

## 2. Authoritative Baseline Metric Summary (`gemma-3-4b-it-nf4-249`)

- **Evaluation Set:** `data/processed/eval_249_blind.jsonl` (249 blind records; `SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`)
- **Model:** `google/gemma-3-4b-it` (rev `093f9f388b31de276ce2de164bdc2081324b9767`), NF4 4-bit weights, FP32 compute, Tesla T4
- **JSON Parseable Rate:** `100%` (249/249)
- **Strict JSON Validity:** `97.99%` (244/249 valid; 5 schema-invalid)
- **Disposition Macro-F1:** `0.2359`
- **Severity Weighted-F1:** `0.0981`
- **MITRE Technique Micro-F1:** `0.1026` (`18` TP, `71` FP, `244` FN)
- **Hallucinated Technique ID Rate:** `14.61%` (`13` hallucinated / `89` predicted IDs)
- **Evidence Grounding Rate:** `100%`

---

## 3. Artifact Availability & `PENDING_IMPORT_FROM_COLAB` Warnings

The following Phase 1 artifacts were generated in Google Colab (`PyTorch 2.14.1+cu130`, `Transformers 5.24.1`, `BitsAndBytes 0.50.2`, NVIDIA Tesla T4) and are **`PENDING_IMPORT_FROM_COLAB`**:
- `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`, Private/gitignored)
- `experiments/eval_249_blind_manifest.json` (Private/gitignored)
- `experiments/baseline/gemma-3-4b-it-nf4-249/raw-predictions.jsonl` (Private/gitignored)
- `experiments/baseline/gemma-3-4b-it-nf4-249/system-prompt.md` (`SHA-256: dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`)
- `experiments/baseline/gemma-3-4b-it-nf4-249/evaluation-manifest.json` (Private/gitignored)
- `experiments/baseline/gemma-3-4b-it-nf4-249/inference-failures.json` (Public-safe)
- `scripts/evaluate_blind.py` (Public-safe)

See [`experiments/baseline/gemma-3-4b-it-nf4-249/README.md`](baseline/gemma-3-4b-it-nf4-249/README.md) for the complete Colab Artifact Import Checklist. Root-level [`baseline-results.md`](baseline-results.md), [`dataset-audit.md`](dataset-audit.md), and [`evaluation-results.json`](evaluation-results.json) are explicitly marked as **superseded pointers** to the phase-specific directories.
