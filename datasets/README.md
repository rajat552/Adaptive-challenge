# Datasets — `SOC-Triage-LM`

## 1. Source Attribution & Licensing

- **Source Corpus:** [`alirezaaminzadeh/soc-alert-attack-dataset`](https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset)
  - **License:** Apache-2.0
  - **Author:** Aria AI (`https://aria-ai.ir`)
  - **Disclosure:** Per the upstream dataset card, the corpus is ~95.6% synthetic and is not production SIEM ground truth.
- **Taxonomy Reference:** MITRE ATT&CK® Enterprise **v20.1** ([enterprise-attack-20.1.json](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/data/taxonomy/enterprise-attack-20.1.json))
  - **License / Terms:** Apache-2.0 / MITRE Terms of Use (`https://github.com/mitre-attack/attack-stix-data`)

## 2. Processed Artifacts (`data/processed/`)

Generated deterministically by [prepare_dataset.py](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/scripts/prepare_dataset.py):

| File | Rows | Purpose | Upload to Adaption? |
|---|---:|---|---|
| `data/processed/eval_250.jsonl` | 250 | Locked held-out evaluation benchmark (`200` stratified `test.jsonl` + `50` independent edge cases) | **NEVER** |
| `data/processed/eval_250_hashes.json` | 250 hashes | SHA-256 integrity manifest & split statistics | **NEVER** |
| `data/processed/train_non_overlapping_templates.jsonl` | 11 | Deduplicated `train.jsonl` templates with 0% overlap against `eval_250.jsonl` | Optional reference only |
