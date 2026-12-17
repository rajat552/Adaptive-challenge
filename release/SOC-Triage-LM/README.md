---
license: apache-2.0
base_model: Qwen/Qwen3.5-4B
tags:
  - cybersecurity
  - soc-triage
  - mitre-attack
  - lora
  - peft
---

# SOC-Triage-LM (LoRA Adapter)

**Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK Mapper**

- **Base Model (Experimental Public Candidate):** `Qwen/Qwen3.5-4B` (`sha: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- **Adapter Recorded Base:** `togethercomputer/Qwen3.5-4B`
- **Training Experiment:** Adaption AutoScientist `52dc3105-b0d7-4657-8035-956d57770d44` (`instruction` SFT, LoRA `r=32`, `alpha=64`, `dropout=0.05`, `best_win_rate=0.75`)
- **MITRE Taxonomy:** Enterprise ATT&CK v20.1
- **Output Contract:** 7-field strict JSON (`disposition`, `severity`, `mitre_tactic`, `mitre_technique_ids`, `evidence_indicators`, `recommended_containment`, `needs_human_review`)

## Limitations & Provenance Note
- `adapter_config.json` references `togethercomputer/Qwen3.5-4B` (private internal repository); `Qwen/Qwen3.5-4B` is used as the public experimental base.
- Defensive cybersecurity use only. Always enforce `enable_thinking=False` at inference time.
