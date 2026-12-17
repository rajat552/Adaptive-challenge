# SOC-Triage-LM — HackCulture Adaptive Intelligence Challenge Submission

**Project:** SOC-Triage-LM — Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK Mapper  
**Repository:** https://github.com/rajat552/Adaptive-challenge  

## 1. Problem
Tier-1 SOC analysts face high alert volumes, inconsistent MITRE ATT&CK mappings, and brittle SOAR automation. General-purpose 4B LLMs frequently hallucinate technique IDs or emit malformed JSON.

## 2. Approach & Data
- **Output Contract:** Strict 7-field JSON (`disposition`, `severity`, `mitre_tactic`, `mitre_technique_ids`, `evidence_indicators`, `recommended_containment`, `needs_human_review`).
- **Taxonomy:** Pinned MITRE Enterprise ATT&CK v20.1 (`data/taxonomy/enterprise-attack-20.1.json`).
- **Training Corpus:** `experiments/training/soc-triage-lm-sft-train-v1.jsonl` (`1,795` deduplicated, schema- & STIX-validated instruction pairs).

## 3. Model Customization (Adaption AutoScientist)
- **Model:** `Qwen/Qwen3.5-4B` (LoRA `r=32`, `alpha=64`, `dropout=0.05`, `sft`).
- **Experiment ID:** `52dc3105-b0d7-4657-8035-956d57770d44` (`succeeded`, `3/3` iterations, `best_win_rate: 0.75`, `0 Credits` spent).

## 4. Evaluation & Limitations
- **Authoritative Baseline (`google/gemma-3-4b-it`, `eval_249_blind.jsonl`):** `100%` JSON parseable, `97.99%` strict JSON, `0.2359` disposition macro-F1, `0.1026` MITRE micro-F1, `14.61%` hallucinated ID rate.
- **Qwen3.5-4B LoRA Blind Benchmark:** Reproducible Colab notebook ready (`notebooks/phase_5_5_colab_blind_evaluation.ipynb`); execution on Colab GPU is pending.
- **Provenance Note:** `52dc3105-b0d7-4657-8035-956d57770d44` recorded `dataset_id: b8ff4f20-1c04-46bd-ae48-de874c19b108` and `togethercomputer/Qwen3.5-4B` in `adapter_config.json`.
