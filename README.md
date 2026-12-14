# SOC-Triage-LM

**Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK® Enterprise v20.1 Mapper**

`SOC-Triage-LM` is a defensive cybersecurity language-model project built on `google/gemma-3-4b-it`. It analyzes Tier-1 SOC security alerts and log payloads and outputs a strict, evidence-grounded, SOAR-ready JSON object validated against [output-json-schema.json](research/output-json-schema.json) and MITRE ATT&CK® Enterprise **v20.1**.

---

## 1. Problem Statement & Proposed Solution

Tier-1 SOC analysts face high alert volumes with inconsistent log schemas, missing tactic labels, and noisy false positives. General-purpose LLMs often hallucinate deprecated or non-existent MITRE ATT&CK IDs and fail strict SOAR JSON contracts.

**Proposed Solution:**
1. **Strict Output Contract:** Enforce a 7-field JSON schema (`disposition`, `severity`, `mitre_tactic`, `mitre_technique_ids`, `evidence_indicators`, `recommended_containment`, `needs_human_review`).
2. **MITRE ATT&CK Enterprise v20.1 Grounding:** Validate every technique/sub-technique ID against the pinned STIX 2.1 bundle (`enterprise-attack-20.1.json`), rejecting deprecated/revoked IDs and resolving tactics deterministically.
3. **Leakage-Safe Evaluation:** Lock a 249-row blind benchmark (`199` original test + `50` independent edge cases; `ALT-23DCCC6A` excluded) never uploaded to training platforms.
4. **Targeted SFT + LoRA Adaptation (Planned):** Use Adaption **Invent a Dataset** + **Adaptive Data** + **AutoScientist** (`google/gemma-3-4b-it`, LoRA) to close the zero-shot classification and MITRE recall gap.

---

## 2. Output JSON Example

```json
{
  "disposition": "true_positive",
  "severity": "critical",
  "mitre_tactic": ["Credential Access"],
  "mitre_technique_ids": ["T1003.001"],
  "evidence_indicators": ["mimikatz lsass dump", "10.1.98.42"],
  "recommended_containment": "Isolate sigma-host-22, revoke affected credentials, and escalate to IR.",
  "needs_human_review": true
}
```

---

## 3. Model & Dataset Information

- **Base Model:** `google/gemma-3-4b-it` (4B parameters, text-only `SFT / Alignment`, 131,072 SFT context)
- **Authoritative Baseline Revision:** `093f9f388b31de276ce2de164bdc2081324b9767`
- **Source Dataset:** [`alirezaaminzadeh/soc-alert-attack-dataset`](https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset) (Apache-2.0; 2,125 train / 375 test; ~95.6% synthetic)
- **Taxonomy:** MITRE ATT&CK® Enterprise **v20.1** (`706` active attack-patterns across `15` tactics)

---

## 4. Installation & Setup

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```

For GPU inference (Google Colab T4/L4/A100), use [baseline-evaluation.ipynb](notebooks/baseline-evaluation.ipynb) with an `HF_TOKEN` that has accepted the `google/gemma-3-4b-it` license.

---

## 5. Reproducible Evaluation

```bash
python scripts/evaluate.py \
  --eval-file data/processed/eval_249_blind.jsonl \
  --outputs experiments/baseline/gemma-3-4b-it-nf4-249/raw-predictions.jsonl \
  --model-id google/gemma-3-4b-it \
  --model-revision 093f9f388b31de276ce2de164bdc2081324b9767
```

---

## 6. Authoritative Baseline Results (`gemma-3-4b-it-nf4-249`)

Evaluated on `eval_249_blind.jsonl` (199 original test + 50 edge cases; `ALT-23DCCC6A` excluded; NF4 4-bit weights, FP32 compute, NVIDIA Tesla T4, `temperature=0`, `do_sample=false`, `max_new_tokens=512`):

| Metric | Result |
|---|---:|
| JSON parseable rate | `100%` (249/249) |
| Strict JSON validity | `97.99%` (244/249) |
| Disposition macro-F1 | `0.2359` |
| Severity weighted-F1 | `0.0981` |
| MITRE technique micro-F1 | `0.1026` (18 TP, 71 FP, 244 FN) |
| Hallucinated technique ID rate | `14.61%` (13/89) |
| Evidence grounding rate | `100%` |

See [baseline-results.md](experiments/baseline/gemma-3-4b-it-nf4-249/baseline-results.md) for full error analysis and limitations.

---

## 7. Project Status & Roadmap

- [x] **Phase 0:** Dataset audit, MITRE v20.1 validation, 250-row eval lock
- [x] **Phase 0.1:** Colab evaluation harness & transfer bundle
- [x] **Phase 1:** Unmodified `google/gemma-3-4b-it` 249-row blind baseline benchmark
- [x] **Phase 2:** Adaption `invent-50` 50-row pilot (`5` credits — **`CONDITIONAL PASS`**: `31/50` clean, `19` quarantined, `0%` eval leakage)
- [ ] **Phase 3:** Main dataset generation (2,000–2,350 rows) + Adapt/Blueprint + Visualize
- [ ] **Phase 4:** AutoScientist SFT + LoRA training (`google/gemma-3-4b-it`)
- [ ] **Phase 5:** Adapted model evaluation & base-vs-adapted comparison
- [ ] **Phase 6:** Open-weight LoRA release on Hugging Face & Kaggle

## 8. Licensing & Provenance

- **Project-Authored Code:** Apache-2.0 ([`LICENSE`](LICENSE)).
- **Source Dataset:** [`alirezaaminzadeh/soc-alert-attack-dataset`](https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset) — Apache-2.0 (Aria AI).
- **Base Model:** `google/gemma-3-4b-it` — governed by Google's **Gemma Terms of Use** (`https://ai.google.dev/gemma/terms`), separate from Apache-2.0.
- **MITRE ATT&CK® Enterprise v20.1:** STIX 2.1 snapshot ([`data/taxonomy/enterprise-attack-20.1.json`](data/taxonomy/enterprise-attack-20.1.json)) — Apache-2.0 / MITRE Terms of Use. MITRE ATT&CK® and ATT&CK® are registered trademarks of The MITRE Corporation.

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md), [PROJECT_AUDIT.md](PROJECT_AUDIT.md), [experiments/README.md](experiments/README.md), [docs/reproducibility.md](docs/reproducibility.md), and [docs/security-and-privacy.md](docs/security-and-privacy.md).
