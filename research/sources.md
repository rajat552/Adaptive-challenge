# Verified Sources & Reference Log

**Last Updated:** December 11, 2026

## 1. Official Hackathon & Platform Sources

| Source | URL | Status | Verification Notes |
|---|---|---|---|
| HackCulture Event Page | https://hackculture.io/hackathons/adaptive-intelligence-challenge | **VERIFIED** (HTTP 200) | Schedule, prizes, individual rule, referral onboarding, 5 judging criteria, HF + Kaggle open-weight requirement. FAQ accordion bodies not expanded. |
| HackCulture Official Explainer | https://hackculture.io/blog/build-your-own-ai-model-adaptive-intelligence-challenge | Referenced in `workflows.md` | Not directly fetched in browser session; listed in `workflows.md`. |
| Adaption Homepage | https://adaptionlabs.ai/ | **VERIFIED** (DOM rendered) | Partial 10s navigation timeout, full accessibility snapshot captured. |
| Adaptive Data Product Page | https://adaptionlabs.ai/adaptive-data | **VERIFIED** (HTTP 200) | Core Adaptive Data workflow and capabilities. |
| Invent a Dataset Product Page | https://adaptionlabs.ai/invent-a-dataset | **VERIFIED** (HTTP 200) | Zero-data dataset generation overview. |
| AutoScientist Product Page | https://adaptionlabs.ai/auto-scientist | **VERIFIED** (HTTP 200) | Autonomous R&D training loop overview. |
| Visualize Announcement | https://adaptionlabs.ai/blog/visualize | **VERIFIED** (HTTP 200) | Plain-language querying, Highlight, row click-through, Visualize Collections. |
| Adaption Docs Home | https://docs.adaptionlabs.ai/ | **VERIFIED** (HTTP 200) | Verified sidebar and 10+ technical documentation pages. |
| Supported Models | https://docs.adaptionlabs.ai/autoscientist/supported-models/ | **VERIFIED** (HTTP 200) | Full table of 19 models (14 text + 5 multimodal), sizes, min rows, context, batch, LoRA limits. |
| Running AutoScientist | https://docs.adaptionlabs.ai/autoscientist/running-autoscientist/ | **VERIFIED** (HTTP 200) | SFT/DPO split (`alignment_dpo_fraction`), hyperparameters, `max_iterations`, `target_win_rate`; `create` has no `estimate=True`. |
| Recommend Hyperparameters | https://docs.adaptionlabs.ai/autoscientist/recommended-hyperparameters/ | **VERIFIED** (HTTP 200) | `recommend_hyperparams` returns derived config without launching a run. |
| Download the Model | https://docs.adaptionlabs.ai/autoscientist/download-the-model/ | **VERIFIED** (HTTP 200) | `.tgz` best-iteration checkpoint export (`adapter_config.json`, `adapter_model.safetensors`, etc.). |
| Train from Your Checkpoint | https://docs.adaptionlabs.ai/autoscientist/train-from-your-checkpoint/ | **VERIFIED** (HTTP 200) | Warm-start specs for 6 supported models. |
| Recommended Hyperparameters | https://docs.adaptionlabs.ai/autoscientist/recommended-hyperparameters/ | **VERIFIED** (HTTP 200) | Learning rate, epochs, warmup, LoRA rank/alpha rules. |
| Create a Dataset | https://docs.adaptionlabs.ai/adaptive-data/create-a-dataset/ | **VERIFIED** (HTTP 200) | Local, HF, Kaggle ingestion; `processing_mode="raw"`. |
| Invent a Dataset Docs | https://docs.adaptionlabs.ai/adaptive-data/invent-a-dataset/ | **VERIFIED** (HTTP 200) | Plan row limits (5k / 50k / 500k), schema fields. |
| Configure Adaptive Data | https://docs.adaptionlabs.ai/adaptive-data/configure-adaptive-data/ | **VERIFIED** (HTTP 200) | Blueprint, `brand_controls`, `reasoning_traces`, 8-step pipeline order. |
| Expand Data | https://docs.adaptionlabs.ai/adaptive-data/expand-data/ | **VERIFIED** (HTTP 200) | 242 languages, `domain_rows`, `general_rows`, `translation_join_id`. |
| Processing Unstructured Documents | https://docs.adaptionlabs.ai/runbooks/processing-unstructured-documents/ | **VERIFIED** (HTTP 200) | Forge `per_document` / `per_page`, `get_preprocessing_credits`. |
| Adaption FAQ | https://docs.adaptionlabs.ai/resources/faq/ | **VERIFIED** (HTTP 200) | Non-expiring credits, `estimate=True` pre-flight check. |

---

## 2. Public Datasets & External Technical Sources (Researched via Web Search)

| Dataset / Resource | URL | License | Size / Rows | Verification Notes |
|---|---|---|---|---|
| `alirezaaminzadeh/soc-alert-attack-dataset` | https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset | Apache-2.0 | 2,500 rows (2,125 train / 375 test; **65 unique templates**, ~95.6% synthetic) | **VERIFIED (Downloaded & Validated):** Inspected `train.jsonl`, `test.jsonl`, `manifest.json`, `README.md`. 100% of test templates overlap train; requires deduplication & augmentation. |
| MITRE ATT&CK Enterprise v20.1 STIX | https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack-20.1.json | Apache-2.0 / MITRE TOU | 867 attack-patterns (706 active, 15 tactics) | **VERIFIED (Downloaded & Validated):** Pinned official taxonomy used by `scripts/validate_mitre_ids.py`. |
| `ismailtasdelen/mitre-attack-techniques-qa` | https://huggingface.co/datasets/ismailtasdelen/mitre-attack-techniques-qa | MIT | 475 technique/sub-technique IDs (16 tactics) | **RESEARCH FINDING:** Verified via HF search; single Parquet file. |
| `AYI-NEDJIMI/mitre-attack-en` | https://huggingface.co/datasets/AYI-NEDJIMI/mitre-attack-en | Apache-2.0 | MITRE Enterprise tactics & mitigations | **RESEARCH FINDING:** Verified via HF search. |
| `theatticusproject/cuad` / `cuad-qa` | https://huggingface.co/datasets/theatticusproject/cuad | CC-BY-4.0 | 511 commercial contracts | **RESEARCH FINDING:** Verified via HF search. |
| `hitoshura25/cvefixes` | https://huggingface.co/datasets/hitoshura25/cvefixes | Apache-2.0 | 12,987 rows (11,726 CVEs) | **RESEARCH FINDING:** Verified via HF search. |
| `starsofchance/CVEfixes_v1.0.8` | https://huggingface.co/datasets/starsofchance/CVEfixes_v1.0.8 | CC-BY-4.0 | CVEfixes v1.0.8 splits | **RESEARCH FINDING:** Verified via HF search. |
| `TheTokenFactory/sec-contracts-financial-extraction-instructions` | https://huggingface.co/datasets/TheTokenFactory/sec-contracts-financial-extraction-instructions | CC-BY-4.0 | ~23,000 rows | **RESEARCH FINDING:** Verified via HF search. |
| `TheFinAI/en-finqa` | https://huggingface.co/datasets/TheFinAI/en-finqa | CC-BY-4.0 / MIT (varies by mirror) | 8,281 rows (6,251/1,147/883) | **RESEARCH FINDING:** Verified via HF search. |
| `takala/financial_phrasebank` | https://huggingface.co/datasets/takala/financial_phrasebank | CC-BY-NC-SA-3.0 | ~4,840 sentences | **RESEARCH FINDING:** Non-commercial license (`NC`); excluded for open-weight commercial-compatible release. |
| `bigbio/pubmed_qa` | https://huggingface.co/datasets/bigbio/pubmed_qa | MIT | PQA-L ~1k, PQA-U ~61.2k, PQA-A ~211.3k | **RESEARCH FINDING:** Verified via HF search. |
| `bitext/Bitext-customer-support-llm-chatbot-training-dataset` | https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset | CDLA-Sharing-1.0 | ~26,900 rows | **RESEARCH FINDING:** Verified via HF search. |
| `PolyAI/banking77` | https://huggingface.co/datasets/PolyAI/banking77 | CC-BY-4.0 | 13,083 rows | **RESEARCH FINDING:** Verified via HF search. |

---

## 3. Release Destinations

| Platform | URL | Status |
|---|---|---|
| Hugging Face Hub | https://huggingface.co/ | **VERIFIED** (required by HackCulture) |
| Kaggle Models | https://www.kaggle.com/models | **VERIFIED** (required by HackCulture) |
