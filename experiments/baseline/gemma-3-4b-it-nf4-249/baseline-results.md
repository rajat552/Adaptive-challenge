# Authoritative Baseline Results — `google/gemma-3-4b-it` (NF4 4-bit, 249 Blind Records)

**Experiment ID:** `gemma-3-4b-it-nf4-249`  
**Model:** `google/gemma-3-4b-it` (revision `093f9f388b31de276ce2de164bdc2081324b9767`)  
**Hardware & Precision:** NVIDIA Tesla T4 | NF4 4-bit weights | FP32 compute  
**Software Stack:** PyTorch `2.14.1+cu130` | Transformers `5.24.1` | BitsAndBytes `0.50.2`  
**Inference Settings:** `temperature=0`, `do_sample=false`, `max_new_tokens=512`  
**Frozen System Prompt SHA-256:** `dd95578608aedb2f134a502af1d47baa3495f376deb62bfc89c66637d57220c2`  
**Evaluation Dataset:** `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`)  
- **199** original test records + **50** independently constructed edge cases = **249** blind records  
- **Excluded Record:** `ALT-23DCCC6A` (development-exposed record excluded from primary blind benchmark)

---

## 1. Verified Baseline Metrics

| Metric | Actual Result |
|---|---:|
| **JSON parseable rate** | **100%** |
| **Strict JSON validity** | **97.99%** |
| **Disposition macro-F1** | **0.2359** |
| **Severity weighted-F1** | **0.0981** |
| **MITRE technique micro-F1** | **0.1026** |
| **Hallucinated technique ID rate** | **14.61%** |
| **Evidence grounding rate** | **100%** |

### Additional Actual Counts
- **Predictions generated:** `249`
- **Inference failures:** `0`
- **Strictly schema-valid responses:** `244`
- **Schema-invalid responses:** `5`
- **MITRE true positives:** `18`
- **MITRE false positives:** `71`
- **MITRE false negatives:** `244`
- **Total predicted MITRE IDs:** `89`
- **Hallucinated MITRE IDs:** `13`

---

## 2. Interpretation & Limitations

While the unmodified `google/gemma-3-4b-it` model formats output reliably (`100%` parseable JSON, `97.99%` strict schema validity) and copies input substrings cleanly (`100%` evidence grounding), **its domain triage and MITRE ATT&CK mapping performance is weak**:

1. **Weak Classification Performance:** Disposition macro-F1 (`0.2359`) and severity weighted-F1 (`0.0981`) show that zero-shot Gemma 3 4B IT struggles to separate `true_positive`, `benign_positive`, `false_positive`, `insufficient_evidence`, and `out_of_scope` or calibrate SOC severity levels.
2. **Low MITRE Technique Recall:** With `18` true positives vs. `244` false negatives (`0.1026` micro-F1), the base model misses the vast majority of ground-truth MITRE ATT&CK v20.1 techniques.
3. **Incorrect & Hallucinated Technique IDs:** `14.61%` (`13/89`) of predicted technique IDs are invalid/deprecated/revoked against Enterprise ATT&CK v20.1, and `71` predicted IDs are false positives even when syntactically valid active IDs.
4. **Schema Failures:** `5` of `249` predictions fail strict JSON schema validation against [output-json-schema.json](../../../research/output-json-schema.json).
5. **Grounding Metric Scope:** `100%` evidence grounding verifies that predicted `evidence_indicators` appear verbatim in the input alert, but it does **not** measure evidence completeness.
6. **Edge-Case Subset Scope:** Edge-case evaluation relies on a 50-row synthetic subset and must not be overgeneralized to production SIEM distributions.
