# Methodology — `SOC-Triage-LM`

1. **Leakage-Safe Dataset Partitioning:** Collapse raw corpus templates, lock a held-out evaluation benchmark ([`data/processed/eval_250.jsonl`](../data/processed/eval_250.jsonl) and the authoritative 249-row blind split `data/processed/eval_249_blind.jsonl` excluding development-exposed `ALT-23DCCC6A`), and exclude all overlapping templates (`1,971` rows) from training.
2. **Deterministic Taxonomy Resolution:** Never trust raw `attack_tactic` labels; resolve `mitre_tactic` deterministically from `enterprise-attack-20.1.json` `kill_chain_phases` via [`scripts/validate_mitre_ids.py`](../scripts/validate_mitre_ids.py).
3. **Authoritative Baseline:** Benchmark unmodified `google/gemma-3-4b-it` (NF4 4-bit weights, FP32 compute, Tesla T4) on the 249-row blind benchmark before spending any Adaption credits.
4. **Controlled Data Synthesis (Planned):** Run a 50-row Adaption `datasets.invent` pilot (`5` credits), validate JSON schema, MITRE v20.1 IDs, and `0%` eval overlap locally, then scale to `2,000–2,350` diverse rows covering all `15` v20.1 tactics and all `5` dispositions.
5. **SFT + LoRA Adaptation & Parity Evaluation (Planned):** Fine-tune `google/gemma-3-4b-it` via AutoScientist SFT + LoRA while preserving the `≥ 350` credit reserve, then re-evaluate on `eval_249_blind.jsonl` under identical decoding settings.
