# SOC-Triage-LM — Final Model Evaluation Report

## 1. Authoritative Baseline (`google/gemma-3-4b-it`, NF4 4-bit)
- **Dataset:** `data/processed/eval_249_blind.jsonl` (`249` records: `199` original test + `50` edge cases, SHA-256 `caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`)
- **Model Revision:** `093f9f388b31de276ce2de164bdc2081324b9767`
- **Settings:** `temperature=0`, `do_sample=False`, `max_new_tokens=512`, Tesla T4

| Metric | Gemma 3 4B IT Baseline | Qwen3.5-4B LoRA (`52dc3105`) |
|---|---:|---:|
| JSON parseable rate | `100%` | *Pending Colab GPU run (`notebooks/phase_5_5_colab_blind_evaluation.ipynb`)* |
| Strict JSON validity | `97.99%` (`244/249`) | *Pending* |
| Disposition macro-F1 | `0.2359` | *Pending* |
| Severity weighted-F1 | `0.0981` | *Pending* |
| MITRE technique micro-F1 | `0.1026` | *Pending* |
| Hallucinated technique ID rate | `14.61%` (`13/89`) | *Pending* |
| Evidence grounding rate | `100%` | *Pending* |

## 2. Limitations & Transparency
- No local CUDA GPU is attached in this environment, so `notebooks/phase_5_5_colab_blind_evaluation.ipynb` is provided for reproducible Colab GPU execution. No benchmark metrics have been fabricated.
- Cross-model comparison note: the baseline uses `google/gemma-3-4b-it` while the trained adapter uses `Qwen/Qwen3.5-4B`.
