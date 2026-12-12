# Project Audit — `SOC-Triage-LM`

**Audit Date:** December 12, 2026  
**Repository:** `c:\Users\LENOVO\OneDrive\Desktop\Adaptive challenge` (`https://github.com/rajat552/Adaptive-challenge.git`)  
**Audited Commit Base:** `dcb4882` (plus uncommitted Phase 0 / 0.1 / Colab transfer artifacts)

---

## 1. Original Repository Inventory (Pre-Reorganization)

| Path | Size (bytes) | Git Status | Category | Action Plan |
|---|---:|---|---|---|
| `.gitignore` | 19 | Tracked | Config | Expand to protect private evals, raw predictions, `.env`, checkpoints, Colab transfer |
| `workflows.md` | 57,445 | Modified | Process Guide | Preserve in root as reference |
| `colab_transfer/soc_triage_colab_assets.zip` | 9,592,944 | Untracked | Transfer Bundle | Preserve locally; ignore in `.gitignore` |
| `data/raw/soc-alert-attack-dataset/manifest.json` | 139 | Tracked | Raw Data | Preserve |
| `data/raw/soc-alert-attack-dataset/README.md` | 1,346 | Tracked | Raw Data | Preserve (source attribution & Apache-2.0) |
| `data/raw/soc-alert-attack-dataset/train.jsonl` | 1,466,487 | Tracked | Raw Data | Preserve |
| `data/raw/soc-alert-attack-dataset/test.jsonl` | 260,128 | Tracked | Raw Data | Preserve |
| `data/raw/soc-alert-attack-dataset/validation_summary.json` | 18,464 | Tracked | Raw Data | Preserve |
| `data/processed/eval_250.jsonl` | 232,922 | Untracked | Locked Eval (250) | **Preserve untouched** (`lf_sha=23a17fd4...`) |
| `data/processed/eval_250_hashes.json` | 23,026 | Untracked | Locked Eval Manifest | **Preserve untouched** |
| `data/processed/train_non_overlapping_templates.jsonl` | 11,968 | Untracked | Processed Train (11) | Preserve |
| `data/taxonomy/enterprise-attack-20.1.json` | 55,277,605 | Tracked | MITRE STIX v20.1 | **Preserve untouched** (`sha=539a843a...`) |
| `experiments/baseline-results.md` | 3,594 | Untracked | Phase 0.1 Doc | Supersede with `experiments/baseline/gemma-3-4b-it-nf4-249/baseline-results.md`; keep or archive |
| `experiments/dataset-audit.md` | 3,868 | Untracked | Phase 0 Doc | Copy/organize into `experiments/phase-0-dataset-audit/dataset-audit.md` |
| `experiments/evaluation-results.json` | 915 | Untracked | Phase 0.1 Placeholder | Update with verified 249-row blind baseline results in `experiments/baseline/gemma-3-4b-it-nf4-249/` |
| `notebooks/baseline-evaluation.ipynb` | 7,688 | Untracked | Colab Notebook | Preserve & keep compatible with repo paths |
| `research/credit-budget-report.md` | 5,905 | Untracked | Budget Audit | Preserve |
| `research/dataset-research.md` | 10,629 | Tracked | Research Doc | Preserve |
| `research/dataset-validation-report.md` | 6,418 | Tracked | Research Doc | Preserve |
| `research/execution-roadmap.md` | 4,247 | Modified | Roadmap | Preserve |
| `research/idea-comparison.md` | 11,317 | Tracked | Research Doc | Preserve |
| `research/model-selection.md` | 4,574 | Tracked | Research Doc | Preserve |
| `research/official-documentation.md` | 15,680 | Modified | Platform Docs | Preserve |
| `research/output-json-schema.json` | 2,983 | Tracked | Output Contract | **Preserve untouched** (`sha=bb2fa313...`) |
| `research/sources.md` | 7,263 | Tracked | References | Preserve |
| `scripts/prepare_dataset.py` | 28,415 | Untracked | Data Prep Script | Preserve & verify |
| `scripts/evaluate.py` | 10,539 | Untracked | Eval Harness | Preserve & verify |
| `scripts/validate_dataset.py` | 7,979 | Tracked | Audit Script | Preserve & verify |
| `scripts/validate_mitre_ids.py` | 6,483 | Tracked | MITRE Validator | Preserve & verify |

---

## 2. Audit Findings & Identified Gaps

1. **Missing Top-Level Engineering Files:** No `README.md`, `LICENSE`, `requirements.txt`, `pyproject.toml`, `.env.example`, `configs/`, `docs/`, `src/`, or `tests/`.
2. **`.gitignore` Too Minimal:** Currently only ignores `__pycache__/` and `*.pyc`. It does **not** protect `data/processed/eval_*`, `experiments/**/raw-predictions.jsonl`, `.env`, `colab_transfer/`, or model checkpoints.
3. **Phase 1 Colab Artifacts Imported & Verified (`soc_triage_phase1_import.zip`):**
   - `data/processed/eval_249_blind.jsonl` (`SHA-256: caa5efaa87943e369b52512fa8fb07d914c5a65d34240df65cff32adc7683aab`, Private/gitignored)
   - `experiments/eval_249_blind_manifest.json` (`SHA-256: 3d75e777...`, Private/gitignored)
   - `experiments/baseline/gemma-3-4b-it-nf4-249/raw-predictions.jsonl` (`SHA-256: 2fd80639...`, Private/gitignored)
   - `experiments/baseline/gemma-3-4b-it-nf4-249/{run-metadata.json,inference-failures.json,evaluation-results.json,system-prompt.md,import-manifest.json}` (Public-safe, verified)
   - `scripts/evaluate_blind.py` (`SHA-256: 1228c230...`, Public-safe, verified)
4. **Experiment Organization:** `experiments/` currently has flat Phase 0 / 0.1 placeholder files instead of a structured experiment registry (`experiments/README.md`, `phase-0-dataset-audit/`, `phase-0.1-baseline-readiness/`, `baseline/gemma-3-4b-it-nf4-249/`, `pilot/invent-50/`, `training/`, `adapted-model/`, `comparison/`).
5. **No Automated Test Suite:** Schema validation, MITRE ATT&CK v20.1 active/deprecated/revoked checks, evidence grounding, dataset integrity, and evaluation metric edge cases have no `pytest`/`unittest` suite.

---

## 3. Reorganization Plan (Non-Destructive)

1. **Preserve Core Paths:** Keep `research/output-json-schema.json`, `data/taxonomy/enterprise-attack-20.1.json`, `data/processed/eval_250.jsonl`, `data/processed/eval_250_hashes.json`, and existing `scripts/*.py` in place so all existing imports and notebook references continue to work without breaking.
2. **Add Missing Project Scaffolding:** Create `README.md`, `PROJECT_STRUCTURE.md`, `LICENSE`, `requirements.txt`, `pyproject.toml`, `.env.example`, `data/README.md`, and `configs/` YAML files.
3. **Organize `experiments/`:** Create `experiments/README.md`, `experiments/phase-0-dataset-audit/`, `experiments/phase-0.1-baseline-readiness/`, `experiments/baseline/gemma-3-4b-it-nf4-249/` (recording all verified 249-row blind baseline metrics, confirmed `PyTorch 2.14.1+cu130` / `Transformers 5.24.1` / `BitsAndBytes 0.50.2` stack, frozen prompt SHA-256, and `PENDING_IMPORT_FROM_COLAB` checklist), and mark `pilot/invent-50/`, `training/`, `adapted-model/`, and `comparison/` as **PLANNED / NOT STARTED**. Label root-level `experiments/{baseline-results.md,dataset-audit.md,evaluation-results.json}` as **superseded pointers** without deleting them.
4. **Add `docs/`:** Write `architecture.md`, `problem-statement.md`, `methodology.md`, `data-documentation.md`, `evaluation-protocol.md`, `model-documentation.md`, `security-and-privacy.md`, and `reproducibility.md`.
5. **Add `tests/`:** Write automated unit tests covering output schema, MITRE v20.1 validation, evidence grounding, dataset integrity, and evaluation harness metrics, and run them.
6. **Harden `.gitignore` & Relative Links:** Protect private evaluation sets, raw predictions, evaluation manifests, `.env`, checkpoints, `colab_transfer/`, and temporary notebook outputs; convert all `file:///` URIs in Markdown files to repository-relative links.
