# Data Documentation — `SOC-Triage-LM`

- **Source Corpus:** `alirezaaminzadeh/soc-alert-attack-dataset` (Apache-2.0, Aria AI; `2,125` train + `375` test = `2,500` rows; ~95.6% synthetic).
- **Known Limitations:** `100%` of `test.jsonl` templates overlap `train.jsonl`; `72.4%` missing `attack_tactic` (`445/690` populated mismatches against v20.1); `70.0%` empty `ioc_list`; only `17` techniques and `9/15` tactics.
- **Leakage Prevention:** `scripts/prepare_dataset.py` excludes all `1,971` `train.jsonl` rows overlapping `eval_250.jsonl`, leaving `11` non-overlapping source templates (`data/processed/train_non_overlapping_templates.jsonl`). Future training diversity relies on Adaption **Invent a Dataset**.
- **Taxonomy:** Pinned to MITRE ATT&CK Enterprise **v20.1** (`data/taxonomy/enterprise-attack-20.1.json`; `706` active attack-patterns across `15` tactics).
