# Evaluation Protocol — `SOC-Triage-LM`

- **Authoritative Benchmark:** `data/processed/eval_249_blind.jsonl` (`199` original test + `50` independent edge cases; `ALT-23DCCC6A` excluded as development-exposed).
- **Inference Parity:** `temperature=0`, `do_sample=false`, `max_new_tokens=512`, identical system prompt (`SHA-256: dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`).
- **Metrics:**
  1. `json_parseable_rate`: Single parseable JSON object without markdown fences.
  2. `strict_json_validity_rate`: Passes `research/output-json-schema.json`.
  3. `disposition_macro_f1`: Unweighted macro-F1 across 5 disposition classes.
  4. `severity_weighted_f1`: Support-weighted F1 across 5 severity classes.
  5. `mitre_technique_micro_f1`: Multi-label micro-F1 over `mitre_technique_ids`.
  6. `hallucinated_technique_id_rate`: Fraction of predicted IDs missing/deprecated/revoked in v20.1.
  7. `evidence_grounding_rate`: Fraction of predicted `evidence_indicators` appearing verbatim in input.
