# Project Structure — `SOC-Triage-LM`

```text
Adaptive challenge/
├── .env.example
├── .gitignore
├── LICENSE
├── PROJECT_AUDIT.md
├── PROJECT_STRUCTURE.md
├── README.md
├── pyproject.toml
├── requirements.txt
├── workflows.md
├── configs/
│   ├── dataset/dataset-config.yaml
│   ├── evaluation/evaluation-config.yaml
│   ├── inference/baseline-inference.yaml
│   ├── model/gemma-3-4b-it.yaml
│   └── training/sft-lora.yaml
├── data/
│   ├── README.md
│   ├── processed/
│   │   ├── eval_249_blind.jsonl              (gitignored, imported & verified)
│   │   ├── eval_250.jsonl                    (gitignored)
│   │   ├── eval_250_hashes.json              (gitignored)
│   │   └── train_non_overlapping_templates.jsonl
│   ├── raw/soc-alert-attack-dataset/
│   └── taxonomy/enterprise-attack-20.1.json
├── docs/
│   ├── architecture.md
│   ├── data-documentation.md
│   ├── evaluation-protocol.md
│   ├── methodology.md
│   ├── model-documentation.md
│   ├── problem-statement.md
│   ├── reproducibility.md
│   └── security-and-privacy.md
├── experiments/
│   ├── README.md
│   ├── baseline-results.md                   (superseded pointer)
│   ├── dataset-audit.md                      (superseded pointer)
│   ├── evaluation-results.json               (superseded pointer)
│   ├── adapted-model/README.md               (planned)
│   ├── eval_249_blind_manifest.json          (gitignored, imported & verified)
│   ├── baseline/gemma-3-4b-it-nf4-249/
│   │   ├── README.md
│   │   ├── baseline-results.md
│   │   ├── evaluation-results.json
│   │   ├── import-manifest.json
│   │   ├── inference-failures.json
│   │   ├── raw-predictions.jsonl             (gitignored, imported & verified)
│   │   ├── run-metadata.json
│   │   └── system-prompt.md
│   ├── comparison/README.md                  (planned)
│   ├── phase-0-dataset-audit/
│   │   ├── README.md
│   │   └── dataset-audit.md
│   ├── phase-0.1-baseline-readiness/
│   │   └── baseline-readiness.md
│   ├── pilot/invent-50/
│   │   ├── README.md
│   │   ├── accepted-pilot-dataset.jsonl
│   │   ├── class-distribution.json
│   │   ├── generation-metadata.json
│   │   ├── generation-prompt-v2.md
│   │   ├── generation-prompt.md
│   │   ├── mitre-validation-report.json
│   │   ├── overlap-report.json
│   │   ├── phase-2-remediation-report.md
│   │   ├── pilot-dataset.jsonl
│   │   ├── pilot-results.md
│   │   ├── pilot-specification.yaml
│   │   ├── quarantined-invalid-rows.jsonl
│   │   ├── quarantined-rows.jsonl
│   │   ├── record-manifest.json
│   │   ├── validation-report.json
│   │   └── validation-report.md
│   └── training/
│       ├── README.md
│       ├── main-dataset-batch-plan.yaml
│       ├── main-dataset-generation-strategy.md
│       └── prompts/
│           ├── batch-a-true-positive-core.md
│           ├── batch-b-true-positive-underrep.md
│           ├── batch-c-benign-positive.md
│           ├── batch-d-false-positive.md
│           ├── batch-e-insufficient-evidence.md
│           └── batch-f-out-of-scope.md
├── notebooks/
│   └── baseline-evaluation.ipynb
├── research/
│   ├── credit-budget-report.md
│   ├── dataset-research.md
│   ├── dataset-validation-report.md
│   ├── execution-roadmap.md
│   ├── idea-comparison.md
│   ├── model-selection.md
│   ├── official-documentation.md
│   ├── output-json-schema.json
│   └── sources.md
├── scripts/
│   ├── evaluate.py
│   ├── evaluate_blind.py
│   ├── prepare_dataset.py
│   ├── validate_dataset.py
│   └── validate_mitre_ids.py
└── tests/
    ├── test_dataset_integrity.py
    ├── test_evaluation.py
    ├── test_evidence_grounding.py
    ├── test_mitre_validation.py
    └── test_output_schema.py
```

*Note: Active Python modules live in `scripts/` (no empty `src/` placeholder directory was created). All 8 Phase 1 Colab artifacts from `soc_triage_phase1_import.zip` have been imported and SHA-256 verified.*
