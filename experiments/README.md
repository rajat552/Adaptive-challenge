# Experiments Registry — `SOC-Triage-LM`

This directory is the authoritative record of experimental progress, dataset audits, baseline benchmarks, and future SFT/LoRA runs for **SOC-Triage-LM**.

---

## 1. Phase Timeline & Experiment Registry

| Phase / Experiment ID | Description | Dataset | Model | Status | Report / Artifacts |
|---|---|---|---|---|---|
| **Phase 0** (`phase-0-dataset-audit`) | Raw corpus audit, MITRE v20.1 STIX validation, 250-row eval lock | `alirezaaminzadeh/soc-alert-attack-dataset` → `eval_250.jsonl` | — | **Completed** | [dataset-audit.md](phase-0-dataset-audit/dataset-audit.md) |
| **Phase 0.1** (`phase-0.1-baseline-readiness`) | Colab GPU notebook, eval harness, SHA-256 transfer bundle | `eval_250.jsonl` | `google/gemma-3-4b-it` | **Completed** | [baseline-readiness.md](phase-0.1-baseline-readiness/baseline-readiness.md) |
| **Phase 1** (`gemma-3-4b-it-nf4-249`) | Authoritative unmodified base-model blind benchmark (NF4 4-bit, FP32 compute, Tesla T4) | `eval_249_blind.jsonl` (`199` test + `50` edge; `ALT-23DCCC6A` excluded) | `google/gemma-3-4b-it` (`093f9f38...`) | **Completed & Verified Locally** | [baseline-results.md](baseline/gemma-3-4b-it-nf4-249/baseline-results.md) |
| **Phase 2** (`invent-50`) | Adaption `datasets.invent` 50-row pilot (`5` credits; `31/50` clean, `19` quarantined) | `soc_alert_triage_mitre` (`4a431d9c...`) | — | **Completed (`CONDITIONAL PASS — AUDITED`)** | [pilot-results.md](pilot/invent-50/pilot-results.md) · [phase-2-remediation-report.md](pilot/invent-50/phase-2-remediation-report.md) |
| **Phase 3** (`main-dataset`) | 6-batch disposition-targeted Invent (`2,200` requested rows; `62%` conservative yield = `1,364` clean) | — | — | **Preparation Only — Generation Not Started** | [main-dataset-batch-plan.yaml](training/main-dataset-batch-plan.yaml) · [main-dataset-generation-strategy.md](training/main-dataset-generation-strategy.md) |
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

## 3. Artifact Availability & Privacy Classification

All 8 Phase 1 Colab artifacts from `soc_triage_phase1_import.zip` (`PyTorch 2.14.1+cu130`, `Transformers 5.24.1`, `BitsAndBytes 0.50.2`, NVIDIA Tesla T4) have been **imported and SHA-256 verified** locally (manifest archived at [`experiments/baseline/gemma-3-4b-it-nf4-249/import-manifest.json`](baseline/gemma-3-4b-it-nf4-249/import-manifest.json)):

- **Private Artifacts (Gitignored — Never Commit or Publish):**
  - `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`)
  - `experiments/eval_249_blind_manifest.json` (`SHA-256: 3d75e777cb8aa7e8d8129f6f2673b0fff09d31071835403ebcda3d9137977515`)
  - `experiments/baseline/gemma-3-4b-it-nf4-249/raw-predictions.jsonl` (`SHA-256: 2fd80639d9b44c1a3b98739784bb595edcdcbe0cfb2888711df533ceae80732a`)
- **Public-Safe Artifacts (Verified Locally):**
  - `experiments/baseline/gemma-3-4b-it-nf4-249/run-metadata.json` (`f6e52f09...`)
  - `experiments/baseline/gemma-3-4b-it-nf4-249/system-prompt.md` (`dd955786...`)
  - `experiments/baseline/gemma-3-4b-it-nf4-249/evaluation-results.json` (`759433f2...`)
  - `experiments/baseline/gemma-3-4b-it-nf4-249/inference-failures.json` (`4f53cda1...`)
  - `scripts/evaluate_blind.py` (`1228c230...`)

Root-level [`baseline-results.md`](baseline-results.md), [`dataset-audit.md`](dataset-audit.md), and [`evaluation-results.json`](evaluation-results.json) remain explicitly marked as **superseded pointers** to the phase-specific directories.
