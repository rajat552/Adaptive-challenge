# Security, Privacy & Data Integrity Policy — `SOC-Triage-LM`

## 1. Defensive Scope
`SOC-Triage-LM` is strictly defensive (Tier-1 SOC alert triage, containment recommendations, and MITRE ATT&CK v20.1 mapping). No offensive, exploitation, or attack-generation capabilities are permitted.

## 2. Evaluation Data Protection
- `data/processed/eval_250.jsonl`, `data/processed/eval_250_hashes.json`, `data/processed/eval_249_blind.jsonl`, and `experiments/eval_249_blind_manifest.json` are **NEVER** uploaded to Adaption, included in training sets, or published to public repositories.
- Raw model predictions (`raw-predictions.jsonl`) are gitignored and never modified post-inference.

## 3. Credential Hygiene
- All API keys (`HF_TOKEN`, `ADAPTION_API_KEY`, `KAGGLE_KEY`) must stay in `.env` (gitignored) or Colab Secrets.
- Never commit `.env`, `*.pem`, `*.key`, or `colab_transfer/` archives.

## 4. Separate Licensing & Provenance
- **Project-Authored Code:** Apache-2.0 ([`LICENSE`](../LICENSE)).
- **Source Dataset (`alirezaaminzadeh/soc-alert-attack-dataset`):** Apache-2.0 (Aria AI).
- **Base Model (`google/gemma-3-4b-it`):** Governed by Google's Gemma Terms of Use (`https://ai.google.dev/gemma/terms`), separate from Apache-2.0.
- **MITRE ATT&CK® Enterprise v20.1 STIX Snapshot:** Apache-2.0 / MITRE Terms of Use (`https://github.com/mitre-attack/attack-stix-data`); MITRE ATT&CK® and ATT&CK® are registered trademarks of The MITRE Corporation.
