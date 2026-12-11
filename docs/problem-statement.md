# Problem Statement — `SOC-Triage-LM`

Tier-1 Security Operations Center (SOC) analysts must triage high-volume alerts across heterogeneous log sources (`sigma`, `zeek`, `suricata`, `waf`, `linux`, `wazuh`, `windows`) while classifying disposition, calibrating severity, extracting verifiable indicators, and mapping activity to MITRE ATT&CK® Enterprise v20.1.

Public alert corpora (such as `alirezaaminzadeh/soc-alert-attack-dataset`) suffer from template duplication (`65` unique templates across `2,500` rows, `100%` test-template overlap), missing or outdated tactic labels (`72.4%` empty `attack_tactic`, `445/690` populated mismatches against v20.1), and single-class bias (`100%` `true_positive`). Zero-shot `google/gemma-3-4b-it` formats JSON well (`97.99%` strict validity) but exhibits weak triage classification (`0.2359` disposition macro-F1, `0.0981` severity weighted-F1) and low MITRE recall (`0.1026` micro-F1, `14.61%` hallucinated ID rate).

**Objective:** Build a reproducible, leakage-safe benchmark and adapt `google/gemma-3-4b-it` via SFT + LoRA so outputs are strictly schema-valid, grounded in verbatim alert evidence, and restricted to active MITRE ATT&CK Enterprise v20.1 techniques.
