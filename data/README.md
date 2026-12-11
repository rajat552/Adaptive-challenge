# Data Directory — `SOC-Triage-LM`

## 1. Source Attribution & Licensing
- **Primary Corpus:** [`alirezaaminzadeh/soc-alert-attack-dataset`](https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset) (Apache-2.0, Aria AI). ~95.6% synthetic; not production SIEM ground truth.
- **Taxonomy:** MITRE ATT&CK® Enterprise **v20.1** ([enterprise-attack-20.1.json](taxonomy/enterprise-attack-20.1.json), Apache-2.0 / MITRE TOU).

## 2. Directory Layout
| Path | Status | Description |
|---|---|---|
| `data/raw/soc-alert-attack-dataset/` | Present | Raw downloaded corpus (`2,125` train / `375` test) |
| `data/taxonomy/enterprise-attack-20.1.json` | Present | Pinned MITRE ATT&CK Enterprise v20.1 STIX 2.1 bundle |
| `data/processed/eval_250.jsonl` | Present (gitignored) | Locked 250-row eval set (`200` test + `50` edge; `lf_sha=23a17fd4...`) |
| `data/processed/eval_250_hashes.json` | Present (gitignored) | Per-row SHA-256 manifest for `eval_250.jsonl` |
| `data/processed/eval_249_blind.jsonl` | `PENDING_IMPORT_FROM_COLAB` | Authoritative 249-row blind eval set (`ALT-23DCCC6A` excluded; `sha=caa5efaa...`) |
| `data/processed/train_non_overlapping_templates.jsonl` | Present | `11` unique `train.jsonl` templates with 0% overlap against `eval_250.jsonl` |
