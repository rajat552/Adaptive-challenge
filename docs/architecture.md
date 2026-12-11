# Architecture — `SOC-Triage-LM`

`SOC-Triage-LM` is a defensive Tier-1 SOC alert triage pipeline built around `google/gemma-3-4b-it` and a pinned MITRE ATT&CK® Enterprise v20.1 validator:

1. **Ingestion & Prompt Formatting ([`scripts/prepare_dataset.py`](../scripts/prepare_dataset.py)):** Converts raw SIEM/EDR/WAF/IDS fields (`log_source`, `timestamp`, `hostname`, `user`, `src_ip`, `dst_ip`, `process`, `command_line`, `text`, `raw_event`) into a deterministic `### Security Alert` prompt block.
2. **Inference (`google/gemma-3-4b-it`):** Processes the alert under a frozen system prompt (`SHA-256: dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`) with deterministic decoding (`temperature=0`, `do_sample=false`, `max_new_tokens=512`).
3. **Strict Output Contract ([`research/output-json-schema.json`](../research/output-json-schema.json)):** Enforces 7 required keys (`disposition`, `severity`, `mitre_tactic`, `mitre_technique_ids`, `evidence_indicators`, `recommended_containment`, `needs_human_review`) with `additionalProperties: false`.
4. **MITRE ATT&CK v20.1 Validator ([`scripts/validate_mitre_ids.py`](../scripts/validate_mitre_ids.py)):** Validates predicted technique IDs against [`data/taxonomy/enterprise-attack-20.1.json`](../data/taxonomy/enterprise-attack-20.1.json), rejecting missing, deprecated, or revoked IDs and resolving official v20.1 tactics.
5. **Evaluation Harness ([`scripts/evaluate.py`](../scripts/evaluate.py)):** Scores JSON parseability, strict schema validity, disposition macro-F1, severity weighted-F1, MITRE technique micro-F1, hallucinated ID rate, and verbatim evidence grounding.
