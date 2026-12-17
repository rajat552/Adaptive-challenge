# End-to-End Project Understanding — `SOC-Triage-LM`

**Project Name:** `SOC-Triage-LM` (Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK® Mapper)  
**Primary Model:** `google/gemma-3-4b-it`  
**Pinned Taxonomy:** MITRE ATT&CK® Enterprise **v20.1**  
**Hackathon Target:** Adaptive Intelligence Challenge (HackCulture — deadline **December 17, 2026, 11:59 PM**)  
**Scope:** Strictly defensive cybersecurity triage, containment recommendation, and MITRE ATT&CK mapping.

---

## 1. Executive Summary

`SOC-Triage-LM` is designed to transform raw, heterogeneous Security Operations Center (SOC) alerts (`sigma`, `zeek`, `suricata`, `waf`, `linux`, `wazuh`, `windows`) into **strict, evidence-grounded, SOAR-ready JSON** validated against [`research/output-json-schema.json`](research/output-json-schema.json) and MITRE ATT&CK® Enterprise **v20.1**.

As of **December 14, 2026**:
- **Completed:** Phase 0 (Dataset Audit & 250-row Eval Lock), Phase 0.1 (Colab Readiness & Evaluation Harness), Phase 1 (Authoritative 249-row Blind Baseline Benchmark on Google Colab T4, imported from `soc_triage_phase1_import.zip` and 8/8 SHA-256 verified), Phase 2 Preparation, Generation (`soc_alert_triage_mitre`, `50` rows, `5` credits), and Local Quality Audit (**`CONDITIONAL PASS`**: `31/50` clean, `19/50` quarantined, `0%` eval leakage), plus repository organization (`48` commits pushed to `origin/main`).
- **Verified Balance:** **1,245** Adaption Free-plan credits (`5` spent on `invent-50`; **≥ 350** mandatory reserve intact).
- **Planned (Not Yet Started):** Phase 3 multi-batch main dataset synthesis (`2,000–2,350` rows), Visualize inspection, Phase 4 AutoScientist SFT + LoRA training, Phase 5 adapted-model evaluation, and Phase 6 Hugging Face/Kaggle open-weight release.

---

## 2. Problem Statement & Source Dataset Findings

Tier-1 SOC analysts and SOAR pipelines require deterministic structured outputs, accurate dispositioning, calibrated severity, and valid MITRE ATT&CK technique IDs. Auditing the primary public corpus ([`alirezaaminzadeh/soc-alert-attack-dataset`](https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset), Apache-2.0) uncovered five critical issues ([`experiments/phase-0-dataset-audit/dataset-audit.md`](experiments/phase-0-dataset-audit/dataset-audit.md)):

1. **Severe Template Duplication & 100% Test Leakage:** The `2,500` records (`2,125` train / `375` test) collapse to only **65 unique `raw_event`/`text` templates** (`~95.6%` synthetic). **100%** of `test.jsonl` (`62` unique templates) appears verbatim in `train.jsonl`.
2. **Missing & Inconsistent Tactics:** `attack_tactic` is empty on **72.4%** (`1,810/2,500`) of rows. Of the `690` populated rows, **445** are inconsistent with MITRE ATT&CK Enterprise v20.1 `kill_chain_phases`.
3. **Missing IOCs:** `ioc_list` is empty on **70.0%** (`1,750/2,500`) of rows.
4. **Narrow Taxonomy Coverage:** Only **17** unique MITRE technique IDs and **9 of 15** tactics appear; `Reconnaissance`, `Resource Development`, `Defense Impairment`, `Collection`, `Exfiltration`, and `Impact` have **0** rows.
5. **Single-Class Bias:** `100%` of source rows are `true_positive` alerts (`0` `benign_positive`, `false_positive`, `insufficient_evidence`, or `out_of_scope` examples).

---

## 3. End-to-End System Architecture

```text
Raw Alert / Log Payload
        │
        ▼
[1] Deterministic Prompt Formatter (scripts/prepare_dataset.py)
        │  Builds "### Security Alert" from non-null fields + sorted raw_event
        ▼
[2] Language Model Inference (google/gemma-3-4b-it)
        │  Frozen system prompt (SHA-256: dd955786...)
        │  temperature=0.0, do_sample=false, max_new_tokens=512
        ▼
[3] Strict SOAR JSON Contract (research/output-json-schema.json)
        │  7 required keys, additionalProperties=false, no markdown fences
        ▼
[4] MITRE ATT&CK v20.1 Validator (scripts/validate_mitre_ids.py)
        │  Rejects missing/deprecated/revoked IDs; resolves official tactics
        ▼
[5] Deterministic Evaluation Harness (scripts/evaluate.py & evaluate_blind.py)
        │  Scores 7 metrics across overall, original-test, and edge-case splits
```

### Strict 7-Field Output Contract ([`research/output-json-schema.json`](research/output-json-schema.json), [`docs/output-contract.md`](docs/output-contract.md))
| Field | Allowed Values / Rules |
|---|---|
| `disposition` | `true_positive` (malicious), `benign_positive` (valid detection on authorized/legitimate activity), `false_positive` (erroneous/unsupported detection — never merged with `benign_positive`), `insufficient_evidence`, `out_of_scope` |
| `severity` | `low`, `medium`, `high`, `critical`, `unknown` (`unknown` for `insufficient_evidence` / `out_of_scope`; `low` for `benign_positive` / `false_positive`) |
| `mitre_tactic` | Official Enterprise v20.1 tactic names (including `Stealth` & `Defense Impairment`), or `["None"]` |
| `mitre_technique_ids` | Active Enterprise v20.1 IDs (`^T[0-9]{4}(\.[0-9]{3})?$`), or `[]` when non-malicious / insufficient / out-of-scope |
| `evidence_indicators` | Short, exact verbatim substrings copied from the input alert (never copy the entire event; never fabricate IPs/users/hosts) |
| `recommended_containment` | Concise Tier-1 containment action, missing-telemetry request, or out-of-scope refusal |
| `needs_human_review` | `true` for `insufficient_evidence` or `high`/`critical` `true_positive`; `false` otherwise |

---

## 4. MITRE ATT&CK® Enterprise v20.1 Grounding

- **Pinned STIX Bundle:** [`data/taxonomy/enterprise-attack-20.1.json`](data/taxonomy/enterprise-attack-20.1.json) (`867` attack-patterns: `706` active [`227` techniques, `479` sub-techniques], `12` deprecated, `149` revoked; `15` tactics).
- **Why v20.1 Matters:** Newer v20.1 tactics such as `Stealth` and `Defense Impairment` reorganized older mappings: per `revoked-by` relationships in `enterprise-attack-20.1.json`, `T1562.001` is replaced by `T1685` (*Disable or Modify Tools*), `T1070.001` by `T1685.005` (*Clear Windows Event Logs*), and `T1070.002` by `T1685.006` (*Clear Linux or Mac System Logs*), all under `Defense Impairment` (distinct from `T1685.001`/`T1685.004` log-service tampering and `T1686.003` Windows Host Firewall). See [`research/mitre-v20.1-migration-audit.md`](research/mitre-v20.1-migration-audit.md).
- **Validator ([`scripts/validate_mitre_ids.py`](scripts/validate_mitre_ids.py)):** Checks active status, parent technique validity for sub-techniques, and resolves `mitre_tactic` deterministically from STIX `kill_chain_phases`.

---

## 5. Dataset Engineering & Leakage-Safe Splits

Generated deterministically by [`scripts/prepare_dataset.py`](scripts/prepare_dataset.py):

1. **Original 250-Row Locked Set (`data/processed/eval_250.jsonl`, gitignored):**
   - **200** stratified `test.jsonl` records + **50** independently constructed edge cases (`12` `benign_positive`, `10` `false_positive`, `10` `insufficient_evidence`, `8` `out_of_scope`, `10` underrepresented v20.1 tactics).
   - UTF-8 LF SHA-256: `23a17fd4ad95c902654b6136d08715489c5c921dedbb090baf76631fbe7db495` (manifest: `data/processed/eval_250_hashes.json`).
   - Corrected **38** source `attack_tactic` mismatches in the 200 sampled test rows.
2. **Authoritative 249-Row Blind Set (`data/processed/eval_249_blind.jsonl`, gitignored):**
   - Excludes development-exposed record `ALT-23DCCC6A` (`199` original test + `50` edge cases = `249` records).
   - SHA-256: `caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab` (manifest: `experiments/eval_249_blind_manifest.json`).
3. **Non-Overlapping Source Training Templates ([`data/processed/train_non_overlapping_templates.jsonl`](data/processed/train_non_overlapping_templates.jsonl)):**
   - Excluded all **1,971** `train.jsonl` rows whose `raw_event` template overlapped `eval_250.jsonl`, leaving **11** unique non-overlapping source templates. Training diversity will therefore come from Adaption **Invent a Dataset**.

---

## 6. Model Selection & Training Strategy

Documented in [`research/model-selection.md`](research/model-selection.md) and [`configs/model/gemma-3-4b-it.yaml`](configs/model/gemma-3-4b-it.yaml):

- **Primary Candidate:** `google/gemma-3-4b-it` (4B parameters, verified text-only `SFT / Alignment` table on Adaption, `131,072` SFT context, `lora` & `full` supported, `1,000` minimum effective SFT rows, `max_batch_size=8`).
- **Why Not `Qwen/Qwen3.5-4B`:** Listed only under multimodal `SFT / Alignment (multimodal)` on Adaption; text-only SFT compatibility is unverified and multimodal datasets cannot currently be augmented.
- **Fallback:** `Qwen/Qwen3.5-0.8B` (verified text-only).
- **Planned Training Recipe ([`configs/training/sft-lora.yaml`](configs/training/sft-lora.yaml)):** AutoScientist SFT + LoRA (`batch_size="max"`, `max_iterations=3`, `target_win_rate=0.75`, `n_epochs=2–3`, `lora_r=16–32`, `lora_alpha=2*lora_r`).

---

## 7. Adaption Account & Credit Budget Governance

Documented in [`research/credit-budget-report.md`](research/credit-budget-report.md):

| Item | Verified Status |
|---|---|
| **Plan & Balance** | **Free** plan, **1,245 credits** remaining (`1,250` initial − `5` spent on `invent-50`, verified on `/app/plans`), credits never expire, no payment method |
| **Mandatory Reserve** | **≥ 350 credits** (hard floor; max planned spend **≤ 900 credits**) |
| **Invent Pilot (50 rows)** | **5 credits** (**VERIFIED** in-app quote: `0.1 credits/row` for Text `instruction_dataset`) |
| **Invent Main (2,000–2,350 rows)** | **200–235 credits** (**VERIFIED** in-app quote) |
| **Adapt + Blueprint / Expand** | **UNVERIFIED** (requires dataset upload + `estimate=True` before execution) |
| **AutoScientist SFT + LoRA** | **UNVERIFIED** (`autoscientist.create` has **no** `estimate=True` parameter; verify balance ≥ 350 reserve before launch) |

---

## 8. Phase 1 Authoritative Baseline Results (`gemma-3-4b-it-nf4-249`)

Executed on Google Colab **NVIDIA Tesla T4** (`4-bit NF4` weights, `FP32` compute, `PyTorch 2.14.1+cu130`, `Transformers 5.24.1`, `BitsAndBytes 0.50.2`, `temperature=0`, `do_sample=false`, `max_new_tokens=512`), imported and SHA-256 verified in [`experiments/baseline/gemma-3-4b-it-nf4-249/`](experiments/baseline/gemma-3-4b-it-nf4-249/README.md):

| Metric | Overall (`n=249`) | Original Test (`n=199`) | Edge Cases (`n=50`) |
|---|---:|---:|---:|
| **JSON Parseable Rate** | `100%` | `100%` | `100%` |
| **Strict JSON Validity Rate** | `97.99%` (`244/249`) | `97.49%` (`194/199`) | `100%` (`50/50`) |
| **Disposition Macro-F1** | `0.2359` | `0.0938` | `0.4511` |
| **Severity Weighted-F1** | `0.0981` | `0.0582` | `0.3361` |
| **MITRE Technique Micro-F1** | `0.1026` (`18` TP, `71` FP, `244` FN) | `0.1078` | `0.0` |
| **Hallucinated Technique ID Rate** | `14.61%` (`13/89`) | `10.98%` (`9/82`) | `57.14%` (`4/7`) |
| **Evidence Grounding Rate** | `100%` | `100%` | `100%` |

**Key Takeaway:** Unmodified `google/gemma-3-4b-it` follows JSON syntax reliably (`97.99%`) and grounds indicators verbatim (`100%`), but its domain triage classification (`0.2359` disposition macro-F1, `0.0981` severity weighted-F1) and MITRE ATT&CK recall (`0.1026` micro-F1, `14.61%` hallucinated IDs) are weak—establishing a clear, quantitative baseline for SFT + LoRA adaptation.

---

## 9. Testing, Privacy & Licensing Controls

- **Automated Test Suite ([`tests/`](tests/)):** `python -m pytest -v` passes **9/9 tests** covering strict JSON schema validation, MITRE v20.1 (`15` tactics + active vs. revoked/missing IDs), evidence grounding, `eval_250.jsonl` SHA-256 & zero-overlap integrity, evaluator scoring, and `validate_invent_pilot.py` quarantine/leakage checks.
- **Privacy & Git Protection ([`.gitignore`](.gitignore)):** Private evaluation datasets (`eval_250.jsonl`, `eval_250_hashes.json`, `eval_249_blind.jsonl`), manifests (`eval_249_blind_manifest.json`), raw predictions (`raw-predictions.jsonl`), `.env`, checkpoints, and transfer ZIPs (`colab_transfer/`, `soc_triage_phase1_import.zip`) are gitignored (`git check-ignore -v` verified) and never pushed to GitHub or uploaded to Adaption.
- **Separate Licensing ([`LICENSE`](LICENSE), [`docs/security-and-privacy.md`](docs/security-and-privacy.md)):** Project code is Apache-2.0; `alirezaaminzadeh/soc-alert-attack-dataset` is Apache-2.0; `google/gemma-3-4b-it` is governed by Google's Gemma Terms of Use; MITRE ATT&CK® v20.1 STIX data is governed by MITRE Terms of Use / Apache-2.0.

---

## 10. Phase 2 Pilot Readiness & Roadmap

### Phase 2 Pilot Acquisition & Remediation (`CONDITIONAL PASS — AUDITED`)
- **Generated Dataset:** `soc_alert_triage_mitre` (`4a431d9c-a716-4445-810e-a2f11676e49d`, `50` rows, `5` credits spent, `1,245` credits remaining).
- **Reconciled Audit ([`phase-2-remediation-report.md`](experiments/pilot/invent-50/phase-2-remediation-report.md)):** `31/50` (`62%`) clean rows accepted ([`accepted-pilot-dataset.jsonl`](experiments/pilot/invent-50/accepted-pilot-dataset.jsonl)), `19/50` unique rows quarantined (`5` `'Defense Evasion'` schema failures + `12` tactic mismatches + `3` ungrounded evidence rows, with Row 16 failing both tactic & evidence; `0` revoked IDs; `0` eval leakage; `0` `false_positive` rows). Created corrected [`generation-prompt-v2.md`](experiments/pilot/invent-50/generation-prompt-v2.md) with a versioned **38-technique Enterprise v20.1 allowlist**.

### Phase 3 Main Dataset Generation & Validation (`COMPLETE` — `1,795` Clean SFT Rows)
- **Generated (`220` Credits, `1,017` Remaining):** All 6 batches (`2,200` raw rows) succeeded and passed local validation ([`main-validation-report.md`](experiments/training/main-validation-report.md)): **`1,712` accepted** (`77.82%` yield; `488` quarantined; `0` invalid/revoked MITRE IDs; `0` eval leakage).
- **Final SFT Training Corpus ([`soc-triage-lm-sft-train-v1.jsonl`](experiments/training/soc-triage-lm-sft-train-v1.jsonl)):** **`1,795` deduplicated clean rows** (SHA-256: `5bde0d28bfd266345bbd9e2e4f3cc3cdd90d3e72060128da4137d2acea5b579b`), clearing `google/gemma-3-4b-it`'s `1,000`-row minimum by `+795` rows.
- **Next (Phase 4 — AutoScientist SFT + LoRA, Ready for Training Approval):** Finalized `soc_alert_triage_json` (`967b635d-ca99-449b-8d25-226f72aa1b68`, `Success`, `1,795` rows, `18` credits spent, **`999` credits remaining**). AutoScientist itemized order summary (`/finetune/credits?entry=autoscientist`) for `google/gemma-3-4b-it` (`sft`, `lora`, `0` augmentation) shows **`0 Credits` total** (Voucher `AdaptYourWorld` Activated; `1x NVIDIA H100 80GB`). Awaiting explicit user approval to click `Launch`.
3. **Phase 4 (AutoScientist SFT + LoRA):** Call `recommend_hyperparams`, verify `≥ 350` credit reserve, and launch SFT + LoRA on `google/gemma-3-4b-it`.
4. **Phase 5 & 6 (Parity Eval & Release):** Evaluate downloaded LoRA checkpoint on `eval_249_blind.jsonl` using identical inference settings (`temperature=0`, `do_sample=false`, `max_new_tokens=512`), document base-vs-adapted deltas in `experiments/comparison/`, and publish open-weight LoRA adapters to Hugging Face & Kaggle before December 17, 2026.
