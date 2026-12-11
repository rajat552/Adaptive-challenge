# Reproducibility Guide — `SOC-Triage-LM`

## 1. Environment & Dependencies
- Python `>= 3.10`
- Authoritative dependency specification: [`pyproject.toml`](../pyproject.toml) (`requirements.txt` is a pip-compatible mirror of core + dev dependencies)
- Local validation/evaluation dependencies: `pip install -e ".[dev]"` (or `pip install -r requirements.txt`)
- Confirmed Colab Phase 1 GPU stack: `torch==2.14.1+cu130`, `transformers==5.24.1`, `bitsandbytes==0.50.2`, NVIDIA Tesla T4, `NF4 4-bit` weights, `FP32` compute

## 2. Locked Checksums & Provenance
- **MITRE ATT&CK Enterprise v20.1:** `data/taxonomy/enterprise-attack-20.1.json` (`SHA-256: 539a843a7b53ed97...`)
- **Locked 250-Row Eval:** `data/processed/eval_250.jsonl` (`UTF-8 LF SHA-256: 23a17fd4ad95c902654b6136d08715489c5c921dedbb090baf76631fbe7db495`)
- **Authoritative 249-Row Blind Eval:** `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`, `ALT-23DCCC6A` excluded; `PENDING_IMPORT_FROM_COLAB`)
- **Frozen System Prompt SHA-256:** `dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`
- **Model Revision:** `google/gemma-3-4b-it` @ `093f9f388b31de276ce2de164bdc2081324b9767`

## 3. Reproducing Verification & Baseline Scoring
```bash
# 1. Run automated unit tests (schema, MITRE v20.1, grounding, integrity, evaluator)
python -m pytest -v

# 2. Validate raw source corpus & MITRE v20.1 IDs
python scripts/validate_dataset.py

# 3. Run baseline inference on Google Colab T4 GPU
# Open notebooks/baseline-evaluation.ipynb and run all cells with HF_TOKEN set.
```
