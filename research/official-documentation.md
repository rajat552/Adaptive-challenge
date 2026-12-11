# Official Documentation & Platform Verification — Adaption & HackCulture

**Research Date:** December 11, 2026  
**Verification Method:** Live browser inspection of official HackCulture and Adaption web pages and technical documentation (`docs.adaptionlabs.ai`).  

> **Legend:**  
> - **VERIFIED:** Directly observed in official HackCulture or Adaption documentation/pages during this session.  
> - **UNVERIFIED:** Could not be confirmed from public documentation (requires in-app check after login).

---

## 1. Adaptive Intelligence Challenge (HackCulture)

**Source:** `https://hackculture.io/hackathons/adaptive-intelligence-challenge` (**VERIFIED**, HTTP 200)

### 1.1 Timeline & Milestones (2026)
- **Hackathon Window:** Nov 19, 2026 – Dec 21, 2026 (**VERIFIED**)
- **Registration:** Nov 19, 2026, 06:00 PM – Dec 17, 2026, 11:59 PM (**VERIFIED**)
- **Build & Final Submission Window:** Dec 10, 2026, 06:00 PM – Dec 17, 2026, 11:59 PM (**VERIFIED**)
  - *Constraint:* Solutions **cannot be modified** after submission, and no changes are accepted after the deadline. (**VERIFIED**)
- **Evaluations & Judging:** Dec 18, 2026, 10:00 AM – Dec 19, 2026, 10:00 PM (**VERIFIED**)
- **Top 10 Performers Announcement:** Dec 19, 2026, 11:00 AM – 06:00 PM (**VERIFIED**)
- **Winner Announcement:** Dec 21, 2026, 10:00 AM – 10:00 PM (**VERIFIED**)
- **AMA Sessions:** Dec 11, 2026, 06:00 PM & Dec 16, 2026, 06:00 PM (**VERIFIED**)

### 1.2 Participation, Credits & Weekly Challenges
- **Participation:** Online, global, **individual participation only** (**VERIFIED**).
- **Mandatory Onboarding:** Register on HackCulture AND sign up on Adaption via the official referral link (`https://adaptionlabs.ai/app/auth/referral?ref=4e76f83e0a2f39bc8a15d5c2`) (**VERIFIED**).
- **Allocated Credits:** 1,000 Adaption credits on sign-up (event guidelines also note `1,000 + 250 credits`), plus bonus credits via social media posts and weekly challenges. No additional credits are provided beyond allocated credits (**VERIFIED**).
- **Weekly Challenges (3 weeks):** Winners announced on Saturdays based on (1) tokens utilized on Adaption + (2) a LinkedIn post showcasing the build. No separate HackCulture submission is required (**VERIFIED**).

### 1.3 Prizes
- **Total Pool:** ₹3,00,000 cash + ₹3,00,000 Adaption credits (**VERIFIED**)
  - **Winner (1):** ₹1,50,000 cash + ₹1,50,000 credits
  - **1st Runner Up (1):** ₹1,00,000 cash + ₹1,00,000 credits
  - **2nd Runner Up (1):** ₹50,000 cash + ₹50,000 credits
  - **Weekly Challenge Goodies (3):** 1 winner per week across 3 weeks

### 1.4 Submission Requirements & Judging Criteria
- **Required Deliverables:** Idea description, **Kaggle model link**, **Hugging Face model link**, project repository, and supporting resources (**VERIFIED**).
- **Open Release Mandate:** Final model **must** be released with **open weights** on **both Kaggle and Hugging Face**, accompanied by a **model card**, documentation, and reproducible results (**VERIFIED**).
- **5 Judging Criteria (VERIFIED):**
  1. Measurable performance improvement over baseline (test base model *before* training).
  2. Quality and originality of the adapted training dataset.
  3. Real-world applicability and impact.
  4. Technical implementation and use of **Adaptive Data**, **AutoScientist**, and **Visualize**.
  5. Open release quality (model card, documentation, reproducibility) and submission on Kaggle and Hugging Face.

---

## 2. Adaptive Data Platform (`adaptionlabs.ai/adaptive-data`, `docs.adaptionlabs.ai`)

### 2.1 Dataset Ingestion & Supported Formats (`datasets.create` / `datasets.upload_file`)
- **Sources (VERIFIED):** Local file upload, Hugging Face dataset URL (async server-side import), Kaggle dataset URL (requires Kaggle credentials in `Settings → API keys`).
- **Supported Formats (VERIFIED):** Tabular data, spreadsheets, PDFs (including scanned/OCR'd), word-processing docs (DOCX), slide decks (PPTX), email threads, HTML, ZIP, TXT, CSV, JSON, JSONL, Parquet.
- **Raw Passthrough (`processing_mode="raw"`):** Supported **only** for local file uploads (not HF or Kaggle URLs) (**VERIFIED**).

### 2.2 Forge — Unstructured Document Processing
- Detects document-style uploads and counts pages in the background (`awaiting_input` status) (**VERIFIED**).
- Pre-flight cost check via `get_preprocessing_credits(dataset_id)` returning `total_pages`, `extraction_cost`, `available_credits`, `insufficient_credits` (**VERIFIED**).
- **Splitting Modes (`preprocessing_mode`) (VERIFIED):**
  - `per_document` (default): 1 row per file; typically mapped to `Context` with a universal prompt.
  - `per_page`: 1 row per page; typically mapped to `Completion` for prompt generation.
- Supports partial extraction via `pages_to_process` or `documents_to_process` (mutually exclusive). Extraction can only be launched once per dataset (HTTP 409 on repeat, 402 if insufficient credits, 503 if page count incomplete) (**VERIFIED**).

### 2.3 Invent a Dataset (`datasets.invent`)
- Generates `instruction_dataset` or `preference_pairs` from a text `dataset_prompt` (up to 10,000 characters in API docs) + optional `domains` and `subdomains` (**VERIFIED**).
- **Per-Request Row Limits by Plan (VERIFIED):**
  - **Free:** up to **5,000 rows**
  - **Builder:** up to **50,000 rows**
  - **Enterprise:** up to **500,000 rows**
  - *Note:* Rows added by translation or localization do **not** count toward these limits (**VERIFIED**).
- **Exported Schema (VERIFIED):**
  - `instruction_dataset`: `enhanced_prompt`, `enhanced_completion`
  - `preference_pairs`: `enhanced_prompt`, `chosen`, `rejected`

### 2.4 Blueprint, Brand Controls & Adaptation Pipeline (`datasets.adapt`)
- **`brand_controls.blueprint`:** Freeform system prompt injected into every generated completion for tone, persona, or policy rules (**VERIFIED**).
- **Structured `brand_controls` (VERIFIED):**
  - `length`: `"minimal" | "concise" | "detailed" | "extensive"` (applies only when `prompt_rephrase` is enabled).
  - `safety_categories`: e.g., `["harassment", "hate"]`.
  - `hallucination_mitigation`: `True` enables web-search grounding for text datasets.
- **Reasoning Traces:** `recipe_specification={"recipes": {"reasoning_traces": True}}` uses reasoning models and saves reasoning traces alongside completions (**VERIFIED**).
- **Fixed Pipeline Execution Order (VERIFIED):**
  1. Map columns (`prompt`, `completion`, `chat`, `context`, `image`)
  2. Limit rows (`job_specification.max_rows`)
  3. Deduplicate exact rows
  4. Expand languages (`translate` / `localize`)
  5. Rephrase prompts (`prompt_rephrase`, skipped for `chat` column)
  6. Generate completions (`blueprint`, `hallucination_mitigation`)
  7. Capture reasoning traces
  8. Review safety

### 2.5 Expand (`datasets.augment`, `translate`, `localize`, `expand`)
- **Languages:** **242 languages**, localized to country/region (e.g., `es-Latn-MX`, `fr-Latn-CA`) (**VERIFIED**).
- **Augmentation Modes (VERIFIED):** `domain_rows` (topic-matched) and `general_rows` (broader diversity).
- **Parallel Tracking (VERIFIED):** Translated/localized rows include `translation_join_id` and `target_language_code` (preserved across `datasets.combine`).

### 2.6 Dataset Export
- **SDK (`datasets.download`):** `CSV` (default), `JSON`, `JSON Lines` (`jsonl`), or `Parquet` (`.tar.gz` archive) (**VERIFIED**).
- **App UI Export:** Direct export to **Hugging Face**, **Kaggle**, or **Google Sheets** (**VERIFIED**).
  - *Important:* Exporting a dataset is separate from publishing trained model weights.

### 2.7 Visualize (`adaptionlabs.ai/blog/visualize`)
- Interactive data exploration for text and tabular datasets (**VERIFIED**).
- Capabilities: plain-language querying + auto-suggested questions, interactive charts with click-through to underlying rows, **Highlight** (sub-selecting chart bars/segments for drill-down), chart customization, and **Visualize Collections** (publishable/shareable multi-chart views) (**VERIFIED**).

---

## 3. AutoScientist (`adaptionlabs.ai/auto-scientist`, `docs.adaptionlabs.ai/autoscientist/*`)

### 3.1 Model-Size Modes
- **All sizes:** Searches across all eligible supported models (**VERIFIED**).
- **Tiny (App):** Constrains model selection to models **< 10B parameters** (0.8B–9B range). Via SDK, pass an eligible `model` ID explicitly (**VERIFIED**).

### 3.2 Supported Models (19 Total — VERIFIED)

#### Text Models (14)
| Model ID | Size | Methods | `training_type` | Reasoning | Min Rows | Warm Start | SFT Ctx | DPO Ctx | Max Batch (SFT/DPO) | Grad Accum | Max `lora_r` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `google/gemma-3-4b-it` | 4B | SFT, DPO | lora, full | false | 1,000 | no | 131,072 | 65,536 | 8 / 8 | 1 | 64 |
| `google/gemma-4-31B-it` | 31B | SFT, DPO | lora, full | true | 10,000 | yes | 49,152 | 24,576 | 4 / 4 | 2 | 64 |
| `openai/gpt-oss-20b` | 20B | SFT, DPO | lora | true | 1,000 | yes | 131,072 | 65,536 | 1 / 1 | 8 | 64 |
| `openai/gpt-oss-120b` | 120B | SFT, DPO | lora | true | 1,000 | no | 65,536 | 32,768 | 2 / 2 | 8 | 64 |
| `meta-llama/Llama-3.3-70B-Instruct-Reference` | 70B | SFT, DPO | lora, full | false | 1,000 | no | 24,576 | 12,288 | 8 / 8 | 1 | 64 |
| `meta-llama/Llama-4-Scout-17B-16E-Instruct` | 109B | SFT, DPO | lora | false | 1,000 | no | 65,536 | 12,288 | 8 / 8 | 1 | 64 |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | SFT, DPO | lora, full | false | 1,000 | no | 131,072 | 65,536 | 8 / 8 | 1 | 64 |
| `mistralai/Mistral-7B-Instruct-v0.2` | 7B | SFT, DPO | lora | false | 1,000 | no | 32,768 | 32,768 | 16 / 8 | 1 | 64 |
| `mistralai/Mixtral-8x7B-Instruct-v0.1` | 46.7B | SFT, DPO | lora, full | false | 1,000 | yes | 32,768 | 16,384 | 8 / 8 | 1 | 64 |
| `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16` | 30B | SFT, DPO | lora | true | 10,000 | no | 65,536 | 32,768 | 8 / 8 | 1 | 64 |
| `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` | 120B | SFT, DPO | lora | false | 10,000 | no | 49,152 | 24,576 | 2 / 2 | 4 | 64 |
| `Qwen/Qwen3.5-0.8B` | 0.8B | SFT, DPO | lora | false | 1,000 | no | 131,072 | 131,072 | 8 / 8 | 1 | 64 |
| `Qwen/Qwen3.5-122B-A10B` | 122B | SFT, DPO | lora | true | 10,000 | no | 65,536 | 32,768 | 16 / 16 | 1 | 64 |
| `Qwen/Qwen3.6-35B-A3B` | 35B | SFT, DPO | lora | true | 10,000 | yes | 65,536 | 32,768 | 8 / 8 | 1 | 64 |

#### Multimodal Models (5)
| Model ID | Size | Methods | `training_type` | Reasoning | Min Rows | Warm Start | SFT Ctx | DPO Ctx | Max Batch (SFT/DPO) | Grad Accum | Max `lora_r` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `google/gemma-3-4b-it-VLM` | 4B | SFT, DPO | lora | false | 1,000 | no | 32,768 | 32,768 | 8 / 8 | 1 | 64 |
| `google/gemma-3-27b-it-VLM` | 27B | SFT, DPO | lora | false | 1,000 | no | 32,768 | 24,576 | 8 / 8 | 1 | 64 |
| `google/gemma-4-31B-it-VLM` | 31B | SFT, DPO | lora | false | 1,000 | no | 24,576 | 12,288 | 8 / 8 | 1 | 64 |
| `Qwen/Qwen3.5-4B` | 4B | SFT, DPO | lora | true | 1,000 | yes | 131,072 | 65,536 | 8 / 8 | 1 | 64 |
| `Qwen/Qwen3.5-9B` | 9B | SFT, DPO | lora | false | 1,000 | yes | 65,536 | 49,152 | 8 / 8 | 1 | 64 |

### 3.3 SFT & DPO Requirements & Hyperparameters
- **Minimum Effective Rows (base + augmentation) (VERIFIED):**
  - **SFT (`instruction`):** **1,000 rows** (standard) or **10,000 rows** (Gemma ≥26B, Qwen ≥35B, NVIDIA).
  - **Alignment (`alignment`):** **12,000 preference pairs** (`prompt`, `chosen`, `rejected`) regardless of model.
  - **Recommended quality target:** 20,000 rows.
  - **Multimodal:** Cannot currently be augmented; must already meet the row requirement.
- **SFT + DPO Split (`alignment_dpo_fraction`) (VERIFIED):**
  - `1` (default): DPO only from base model.
  - `0 < x < 1`: SFT on `(1 - x)` of post-holdout pairs, then DPO on `x` from the SFT checkpoint.
  - `0`: SFT only on `chosen` responses.
  - Each active stage must have **≥1,000 rows** after holdout (HTTP 400 otherwise).
- **Hyperparameters & Run Controls (VERIFIED):**
  - `max_iterations`: 1–5; `target_win_rate`: `> 0.5` to `1.0` (early stop).
  - `learning_rate`: `[1e-6, 5e-4]`; `n_epochs`: `1–5`; `lr_scheduler_type`: `"linear" | "cosine"`; `warmup_ratio`: `0.0–1.0` (typically `0.03–0.1`).
  - `batch_size`: `"max"` (required for SFT; resolves to model-specific value) or power-of-2 integer ≥1 for DPO.
  - `lora_r`: `1–64`; `lora_alpha`: must equal `lora_r` or `2 * lora_r`.
  - `wait_for_completion` default timeout: 4 hours (polling backoff 10–60s).

### 3.4 Checkpoints, Warm Start & Export
- **Warm Start (`warm_start={"hf_repo": "owner/repo", "revision": "..."}`) (VERIFIED):** Supported on 6 models (`gemma-4-31B-it`, `gpt-oss-20b`, `Mixtral-8x7B-Instruct-v0.1`, `Qwen3.6-35B-A3B`, `Qwen3.5-4B`, `Qwen3.5-9B`). Accepts full `.safetensors` or LoRA (`adapter_config.json` + `adapter_model.safetensors`). Evaluation compares against your checkpoint, not the stock base model.
- **Download / Export (`autoscientist.with_streaming_response.download(run.id)`) (VERIFIED):** Streams a `.tgz` archive of the **best** iteration's checkpoint (`adapter_config.json`, `adapter_model.safetensors`, `tokenizer.json`, `trainer_state.json`, etc.). For two-stage alignment runs, downloads the DPO stage (or SFT stage if `alignment_dpo_fraction=0`). Publishing to Hugging Face and Kaggle is performed manually by extracting `.tgz` and uploading to the respective model repositories.

---

## 4. Credits & Unverified Items

### 4.1 Verified Credit & Pre-Flight Mechanics (VERIFIED)
- **Verified Project Account (Dec 11, 2026):** Plan: **Free** | Available credits: **1,250** (1 credit = \$1) | Current billing period spend: **\$0** | Credits do **not** expire | No payment method added.
- Credits do **not** expire; unused credits remain on the organization balance and new monthly credits stack on top.
- Pre-flight cost estimation (`estimate=True`) is supported **only** on Adaptive Data endpoints (`datasets.adapt`, `datasets.invent`, `datasets.augment`), alongside `datasets.get_preprocessing_credits(dataset_id)` for Forge document extraction.
- **`autoscientist.create` has NO `estimate=True` parameter (VERIFIED).** `autoscientist.recommend_hyperparams` returns derived hyperparameters without launching a run, but does **not** return a credit/cost estimate.

### 4.2 Unverified Items (UNVERIFIED)
- **Multimodal Models with Text-Only SFT Datasets:** `Qwen/Qwen3.5-4B` and `Qwen/Qwen3.5-9B` are listed **only** under `SFT / Alignment (multimodal)`. Adaption docs do **not** state whether a text-only dataset (without an `image` column) is accepted by AutoScientist on those models, and `train-from-your-checkpoint/` notes that `Qwen3.5` warm-start requires full VLM weights rather than a text-only export/load.
- **Exact Credit Rate Card:** Static credit rates for Adaptive Data (`datasets.adapt`, `datasets.augment`), Forge pages, and AutoScientist training hours are **not published** in public documentation. **Live UI Update (Dec 11, 2026):** In-app **Invent a Dataset** (`/app/invent/.../summary`, Text `instruction_dataset`) displays exact pre-launch quotes (`50 rows = 5 credits`, `1,000 rows = 100 credits`, `2,000 rows = 200 credits`, `2,350 rows = 235 credits`, `5,000 rows = 500 credits`). Adapt, Expand, and AutoScientist UI pages do not display a cost preview without an imported/adapted dataset and remain **UNVERIFIED** until `estimate=True` / pre-launch checks are run.
- **HackCulture FAQ Accordion Details:** The FAQ accordion bodies on `hackculture.io/hackathons/adaptive-intelligence-challenge` could not be expanded due to a script-execution timeout; core rules, schedule, prizes, and judging criteria were verified directly from the main page text.
