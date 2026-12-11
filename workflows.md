# Adaptive Intelligence Challenge — End-to-End Project Workflow

**Event:** Adaptive Intelligence Challenge  
**Organizer:** Adaption  
**Innovation partner:** HackCulture  
**Participation:** Individual  
**Submission window:** 10 December 2026 (06:00 PM) – 17 December 2026 (11:59 PM) *(VERIFIED on HackCulture)*  
**Final deadline:** 17 December 2026, 11:59 PM (no modifications accepted after submission)  
**Judging & results:** Evaluations 18–19 Dec; Top 10 on 19 Dec; Winners on 21 Dec 2026  
**Document status:** Research validation & technical correction complete (`research/` populated and validated); awaiting user approval on `SOC-Triage-LM` (`google/gemma-3-4b-it`) before dataset generation or training.

---

## 0. Executive objective

Build one narrowly scoped, useful custom AI model; create or refine a task-specific dataset; use Adaption's Adaptive Data workflow; customize the model with AutoScientist; inspect the dataset with Visualize; demonstrate measurable improvement over the original base model; and publish the trained model with open weights on both Hugging Face and Kaggle.

This is a **model-building and model-release challenge**, not primarily a UI/application challenge. A web app, dashboard or chatbot can be included as a supporting demo, but it cannot replace the trained model, the evidence of improvement or the public model release.

### Required outcome at the end

- [ ] A clearly defined problem and target model behaviour.
- [ ] A training dataset created or refined for that behaviour.
- [ ] An Adaptive Data run and quality review, where applicable.
- [ ] Visualize findings that informed dataset decisions.
- [ ] Baseline results recorded **before training**.
- [ ] An AutoScientist run with its configuration and results saved.
- [ ] A measurable base-versus-adapted model comparison.
- [ ] The best trained checkpoint downloaded and verified.
- [ ] Public model releases on Hugging Face and Kaggle.
- [ ] Model card, dataset documentation, reproducibility instructions and a project repository.
- [ ] Final HackCulture submission containing the idea description and both model links.

The HackCulture announcement explicitly says judges want measurable improvement over the base model and says to test the base model before training. The event brief additionally calls for model documentation, a model card and reproducible results.

**Verified 5 Judging Criteria (HackCulture):**
1. Measurable performance improvement over baseline.
2. Quality and originality of the adapted training dataset.
3. Real-world applicability and impact.
4. Technical implementation and use of **Adaptive Data**, **AutoScientist**, and **Visualize**.
5. Open release quality (model card, documentation, reproducibility) and submission on both **Kaggle** and **Hugging Face**.

---

## 1. Project rules and technical constraints

### 1.1 Official challenge workflow

1. **Build your dataset** with Adaptive Data / Forge, or invent a dataset from a description of the intended behaviour.
2. **Train and customize** with AutoScientist.
3. **Analyze and visualize** the data using Visualize.
4. **Export and release** open model weights on Hugging Face and Kaggle.

### 1.2 Training-data minimums (check the selected model too)

| Training path | Published minimum effective rows | Planning note |
|---|---:|---|
| Instruction dataset / SFT | 1,000 | Recommended primary path for this short deadline. |
| Preference pairs / alignment / DPO | 12,000 preference pairs | Do not choose this unless there is enough time, credit and high-quality preference data. |
| Larger model exceptions | 10,000 for any method on listed Gemma models at or above 26B, Qwen models at or above 35B, and NVIDIA models | Confirm the exact model's current row requirement in Supported Models. |
| General quality target | 20,000 | Adaption describes this as a recommended target, not a hard launch requirement. |

These are **effective rows** (base rows plus eligible augmentation). Text datasets can use augmentation to reach a minimum. Multimodal datasets cannot currently be augmented to meet the minimum. Dataset size alone does not guarantee quality.

**Practical decision:** Start with an instruction/SFT dataset. Aim for at least 1,000 usable training rows after filtering and adaptation. Preserve a separate held-out test set that is never uploaded as training data. Increase toward 3,000–5,000 or more only when the data quality, credits and deadline permit. Treat 20,000 as an aspirational quality target, not a reason to exhaust credits blindly.

### 1.3 Invent a Dataset generation limits

The current documentation lists per-request row limits of:

- Free: up to 5,000 rows.
- Builder: up to 50,000 rows.
- Enterprise: up to 500,000 rows.

Your actual Adaption organization plan and dashboard are authoritative. Translated/localized rows can be additionally billed and should be included in the credit estimate. A request's final row count can be lower than requested; check the returned `row_count`.

### 1.4 Important distinction: successful run versus successful result

An AutoScientist run marked `succeeded` means the run completed. It does **not** by itself prove that the target win rate was achieved. Record `best_win_rate`, the target, iteration count and whether the checkpoint is downloadable.

---

## 2. Phase 0 — Account, access, credits and project workspace

**Target date:** 11 December 2026

### 2.1 Open the official workspace

- [ ] Open the [Adaption app](https://adaptionlabs.ai/app) and sign in with the same account connected to the hackathon (mandatory HackCulture referral sign-up: `https://adaptionlabs.ai/app/auth/referral?ref=4e76f83e0a2f39bc8a15d5c2`).
- [ ] Confirm initial credit allocation (1,000 credits on sign-up / 1,000 + 250 per guidelines; credits do not expire and stack). Use `estimate=True` on supported Adaptive Data operations (`datasets.adapt`, `datasets.invent`, `datasets.augment`) and `get_preprocessing_credits` for Forge; note that `autoscientist.create` has **no** `estimate=True` parameter (use `autoscientist.recommend_hyperparams` + actual account balance review before launching).
- [ ] Open the Adaptive Data, AutoScientist and Visualize areas and confirm they are available to the account.
- [ ] Open the hackathon page and confirm the submission status and deadline.
- [ ] Record the available Adaption credit balance before starting any paid operation.
- [ ] Record the account/organization plan because dataset-invention row limits depend on plan.
- [ ] Confirm that Hugging Face and Kaggle accounts are accessible and public-profile publishing is possible.

### 2.2 API key (only if using the SDK)

The app walkthroughs do not require an API key. If using Python/Colab automation:

1. In Adaption, open **Settings → API keys**.
2. Create an API key and copy it once.
3. Store it as `ADAPTION_API_KEY` in an environment variable or notebook secret.
4. Never paste the key into GitHub, a public notebook, screenshots, a README or a model card.
5. Add `.env` and credential files to `.gitignore`.

Official setup guide: [Adaption Getting Started](https://docs.adaptionlabs.ai/introduction/getting-started/).

### 2.3 Create a clean project workspace

Create a local project folder and GitHub repository. Suggested structure:

```text
adaptive-intelligence-project/
├── README.md
├── workflows.md
├── docs/
│   ├── problem-definition.md
│   ├── dataset-card.md
│   ├── model-card.md
│   ├── evaluation-report.md
│   ├── experiment-log.md
│   └── reproducibility.md
├── data/
│   ├── README.md
│   ├── sample_rows.jsonl
│   └── evaluation/              # keep private if it contains restricted data
├── notebooks/
│   └── evaluate_base_vs_adapted.ipynb
├── scripts/
│   └── evaluate.py
├── assets/
│   ├── visualize/
│   ├── training/
│   └── demo/
└── .gitignore
```

Do not commit raw private documents, personal information, API keys, gated datasets or files whose licenses do not permit redistribution. Store only permitted samples and documentation in the public repository.

### 2.4 Credit-control rule

Before every Invent, Adaptive Data, expansion, translation/localization or training action:

- Check the current credit balance.
- Use the product's estimate/preview feature where available.
- Write down estimated credits, expected rows and expected output.
- Do not run a full-scale generation just to test a prompt; test the dataset description and a small sample first.
- Keep a reserve for one correction/retry and final publication tasks.
- Do not optimize weekly-challenge credit usage at the expense of the final model quality.

**Record:**

| Item | Value to fill in |
|---|---|
| Current Adaption credits | `1,250` (1 credit = \$1; \$0 billing-period spend; credits do not expire) |
| Organization plan | `Free` (no payment method added; verified Dec 11, 2026) |
| HF account / repository owner | `________` |
| Kaggle account / model owner | `________` |
| API key configured? | `Yes / No / App-only` |

---

## 3. Phase 1 — Select and define the model idea

**Target date:** 11 December 2026

Do not generate the dataset until the model's job and evaluation method are clear.

### 3.1 Idea-selection criteria

Score each candidate from 1 (weak) to 5 (strong):

| Criterion | Question |
|---|---|
| Narrow capability | Can the model perform one clearly defined task rather than “answer anything”? |
| Dataset feasibility | Can at least 1,000 valid instruction examples be assembled and checked quickly? |
| Measurable evaluation | Can correctness be measured with accuracy, F1, exact match, structured-output validity or a rubric? |
| Improvement opportunity | Is there a specific weakness in a general-purpose model that task-specific training can improve? |
| Real-world value | Is the use case concrete and understandable to judges? |
| Safety and licensing | Can the data be used legally and the model released with compatible terms? |
| Release feasibility | Can the resulting checkpoint be downloaded, documented and published by 17 December? |

Choose the idea with the best combined feasibility and impact. Avoid a broad “general AI assistant” scope.

### 3.2 Official HackCulture example directions

The organizer's article suggests these as inspiration, not mandatory tracks:

1. **Enterprise Knowledge Copilot:** learn organization-specific SOPs, policies, terminology and process Q&A.
2. **Contract & Compliance Reviewer:** identify clauses against a specific risk playbook, assign risk levels and suggest changes.
3. **Support Ticket Triage + First-Draft Resolution:** classify tickets, identify likely resolution paths and draft consistent replies.

Reference: [HackCulture — Build Your Own AI Model](https://hackculture.io/blog/build-your-own-ai-model-adaptive-intelligence-challenge).

### 3.3 Write the one-page problem definition

Complete these fields before creating data:

```text
Project name:
One-sentence problem:
Target user:
Current limitation of a general-purpose model:
Exact capability the custom model will learn:
Input format:
Required output format:
Out-of-scope requests:
Primary metric:
Secondary metrics:
Minimum acceptable result:
Base model candidate(s):
Dataset source / creation method:
Why this model must be customized rather than only prompted:
```

### 3.4 Define the model's input/output contract

Keep the task consistent across data, training, evaluation and demo.

For a structured task, use a stable output schema such as:

```json
{
  "task_label": "<allowed_label>",
  "priority": "<low|medium|high|critical>",
  "evidence": ["<short evidence from input>"],
  "recommended_action": "<action>",
  "confidence": "<low|medium|high>",
  "needs_human_review": true
}
```

This is an illustrative schema only. Replace the fields and allowed values to match the selected problem. Do not include a field unless the task genuinely needs it. Specify what to do when information is missing, uncertain, contradictory or out of scope.

**Gate 1 — Do not proceed until:** the project has one capability, a stable input/output contract and at least one objective evaluation metric.

---

## 4. Phase 2 — Build the baseline before training

**Target date:** 11–12 December 2026

This step is explicitly emphasized in HackCulture's official announcement.

### 4.1 Prepare a held-out evaluation set

- [ ] Create a set of unseen inputs representative of real usage.
- [ ] Keep it separate from the training dataset.
- [ ] Include normal cases, edge cases, ambiguous/missing information and out-of-scope cases.
- [ ] Ensure the reference answers/labels are correct; manually verify a sample or all labels when feasible.
- [ ] Avoid near-duplicate train/test examples and leakage from source answers.
- [ ] Store the test set in a separate file or private evaluation folder.

A practical short-deadline target is 100–200 carefully checked test cases, depending on the task. This is a project recommendation, not an Adaption minimum.

### 4.2 Run the original base model

Before fine-tuning:

1. Choose a supported base model candidate from the live [Supported Models documentation](https://docs.adaptionlabs.ai/autoscientist/supported-models/).
2. Use the same test prompts and output format that will be used for the adapted model.
3. Keep system instructions, temperature, max output tokens and other inference settings identical across both model versions wherever the interface permits.
4. Save the base model outputs.
5. Score them with the chosen metric(s).
6. Record examples of common errors.

If a full external inference harness is not available, at minimum save the base-model outputs and the evaluation method used. Never invent or estimate a baseline score.

### 4.3 Pick metrics that match the task

| Task type | Primary metric options | Additional checks |
|---|---|---|
| Classification / triage | Macro-F1, accuracy | Per-class precision/recall, confusion matrix |
| Extraction / structured JSON | Exact match, field-level F1 | JSON parse rate, missing/extra fields |
| Routing / intent detection | Macro-F1, top-1 accuracy | Confusion matrix, rare-class performance |
| Question answering | Human rubric, exact match where possible | Factuality, evidence support, refusal/abstention quality |
| Draft generation | Blind human pairwise preference or rubric | Tone, completeness, policy adherence, factual errors |

Use the metric that measures the target behaviour. Do not select a metric simply because it produces a larger percentage.

### 4.4 Baseline record

| Measure | Base model result |
|---|---:|
| Primary metric | `________` |
| Secondary metric | `________` |
| Test examples | `________` |
| Test-set version / date | `________` |
| Most frequent error | `________` |

**Gate 2 — Do not start full training until:** the baseline outputs and scores have been saved. This is essential to substantiate improvement.

---

## 5. Phase 3 — Dataset strategy: choose the correct Adaption path

**Target dates:** 12–13 December 2026

There are two main starting routes. Choose one primary route; a hybrid is possible if there is a clear reason.

### Route A — Invent a Dataset (best when no reliable task dataset exists)

Official product: [Invent a Dataset](https://adaptionlabs.ai/invent-a-dataset)  
Documentation: [Invent a dataset — full guide](https://docs.adaptionlabs.ai/adaptive-data/invent-a-dataset/)

Use this route when you can describe the desired input/output behaviour clearly but do not have an appropriate source dataset.

#### A1. Prepare the dataset specification

Write a precise description. It should state:

- The domain and exact task.
- The expected input type and realistic variation.
- The expected output format and allowed labels/fields.
- The required reasoning/evidence standard without requesting unsupported claims.
- Normal cases and difficult/edge cases.
- Missing, ambiguous, contradictory and out-of-scope cases.
- Language, tone and response-length requirements.
- Safety boundaries and when to escalate to a human.
- The fact that examples must be diverse, non-duplicative and internally consistent.

#### A2. Use the Invent page/app

1. Open the Adaption app and choose **Invent a Dataset** / the dataset-invention workflow.
2. Enter a descriptive dataset name.
3. Enter the dataset prompt (maximum 10,000 characters in the API documentation).
4. Choose domain/subdomain codes if relevant. Use the current domain picker/list; do not guess codes.
5. Choose `instruction_dataset` for an SFT workflow. Choose `preference_pairs` only when deliberately preparing DPO data.
6. Select the row count only after checking the plan's per-request limit and credit estimate.
7. Use the estimate/price option before generation.
8. Generate the dataset and wait until status is `succeeded`.
9. Record dataset ID, exact row count, training type and credits consumed.
10. Inspect the generated rows before using them for training.

For instruction datasets, the documented export fields are `enhanced_prompt` and `enhanced_completion`. For preference datasets, they are `enhanced_prompt`, `chosen` and `rejected`.

#### A3. Prompt template for Invent a Dataset

Copy and customize this only after the problem definition is finalized:

```text
Create a high-quality instruction dataset for a specialized AI model whose only
primary task is: [DESCRIBE THE EXACT TASK].

Target users: [TARGET USERS].

Each row must contain:
1. A realistic user prompt/input containing the information needed for the task.
2. A correct, task-specific expected completion in this exact format:
   [DEFINE THE OUTPUT SCHEMA OR RESPONSE FORMAT].

Coverage requirements:
- Cover all important task categories: [LIST CATEGORIES].
- Include common cases, uncommon cases and realistic variations in wording.
- Include difficult edge cases, missing information, ambiguous inputs and
  contradictory information.
- Include a meaningful number of out-of-scope requests and show the correct
  safe handling or escalation behaviour.
- Balance categories; do not let one frequent category dominate the dataset.
- Do not create near-duplicate examples or merely change names/numbers in a
  repeated template.

Quality requirements:
- Every expected completion must be factually and logically consistent with
  its input.
- Never invent evidence, citations, source facts or values absent from the input.
- Follow the output schema exactly. Use only the allowed labels and fields.
- Explain uncertainty or request clarification when the input is insufficient.
- Keep examples realistic, varied and suitable for supervised fine-tuning.
- Do not include real personal data, secrets or copyrighted/private material.

Language and style: [LANGUAGE, TONE, LENGTH].
Safety and escalation rules: [DEFINE BOUNDARIES].
Generate diverse examples across the coverage requirements rather than repeating
one generic pattern.
```

**Important:** The generated dataset still needs quality review. Synthetic generation does not guarantee correctness or diversity.

### Route B — Forge / import existing data (best when reliable source documents exist)

Official walkthrough: [Processing Unstructured Documents](https://docs.adaptionlabs.ai/runbooks/processing-unstructured-documents/)  
Adaptive Data app walkthrough: [Adaptive Data App Walkthrough](https://docs.adaptionlabs.ai/runbooks/adaptive-data-app-walkthrough/)

Use this route when you have documents, SOPs, policy manuals, support transcripts, contracts, research material or an existing dataset that is legally usable.

#### B1. Check source-data rights and quality

- [ ] Confirm the source is permitted for training and public release.
- [ ] Check the dataset/document license and attribution requirements.
- [ ] Remove secrets, personal data, confidential content and irrelevant pages.
- [ ] Record source URL, version/date, license and preprocessing method.
- [ ] Check for stale, contradictory or inaccurate source material.

#### B2. Import into Adaptive Data

1. Open [Adaption app](https://adaptionlabs.ai/app).
2. Create a new dataset.
3. Upload local files or import from Hugging Face/Kaggle.
4. Supported documented input formats include CSV, JSON, JSONL, Parquet, PDF, DOCX, PPTX, XLSX, HTML, ZIP and TXT.
5. If the app detects document-style unstructured input, choose **Yes** to enable extraction and splitting.
6. Select the row unit:
   - **Per document:** keep each complete file as one row. Prefer for long-context whole-document tasks.
   - **Per page:** create one row per page. Prefer for page-level tasks and more granular examples.
7. Review the row-count preview before proceeding.

For unstructured documents, extraction and splitting are a separate preprocessing step and may consume credits. Use the displayed estimate/quote and wait until the quote is final before launching where the app exposes that workflow.

#### B3. Map source columns correctly

| Adaption role | What it means | Example source column |
|---|---|---|
| Prompt | Question/instruction/task | `question`, `instruction`, `ticket_text` |
| Context | Background evidence needed to answer | `document_body`, `policy_text`, `context` |
| Completion | Expected correct response | `answer`, `resolution`, `label` |
| Chat | Multi-turn dialogue history | `conversation`, `messages` |

Every run needs at least a prompt or completion; Adaption can generate the missing role. Map every relevant evidence column as context so the generated response is grounded in the correct material.

Common document patterns:

- **Per page:** map extracted page content as Completion and let Adaption generate an appropriate prompt.
- **Per document:** map the full extracted document as Context, choose “I don't have prompt” and use a universal prompt that specifies exactly what to extract or analyze.

Do not map the whole document into the prompt if the model is supposed to answer a separate question using that document as evidence.

#### B4. Start with a small test

- Test the mapping and controls on a small subset first.
- Review the before/after rows.
- Fix incorrect column mapping or universal prompts before scaling.
- If a prompt must remain exactly unchanged, disable prompt rephrasing and metadata injection as applicable.

### Route C — Import a structured public dataset

Use this when a reputable Hugging Face or Kaggle dataset already contains the desired task examples.

1. Verify license, provenance, data fields and task fit.
2. Download or import the dataset URL in Adaptive Data.
3. Map its prompt/completion/context fields.
4. Remove or quarantine low-quality, duplicate, irrelevant and leakage-prone examples.
5. Keep a separate held-out test dataset.
6. Document the upstream dataset, transformations and attribution.

Official app walkthrough supports local files, Hugging Face URLs and Kaggle dataset-page URLs. Gated Hugging Face datasets require access to be approved first.

---

## 6. Phase 4 — Adaptive Data: transform the dataset into training data

**Target dates:** 12–13 December 2026

Official pages:

- [Adaptive Data](https://adaptionlabs.ai/adaptive-data)
- [Adaptive Data overview](https://docs.adaptionlabs.ai/adaptive-data/overview/)
- [Configure Adaptive Data](https://docs.adaptionlabs.ai/adaptive-data/configure-adaptive-data/)
- [Evaluate dataset quality](https://docs.adaptionlabs.ai/adaptive-data/evaluate-dataset-quality/)

### 6.1 Choose the training format

**Instruction dataset / SFT:** one prompt paired with one expected completion. Use this as the default for a focused first model.

**Preference pairs / DPO:** one prompt paired with a `chosen` and `rejected` completion. Use only when there is a clear preference criterion and enough valid pairs (12,000 effective pairs minimum per current documentation).

Do not generate preference pairs just because the feature exists. The chosen response must genuinely be better according to a consistent rubric.

### 6.2 Apply only useful recipes

| Recipe/control | Use it when | Check before accepting |
|---|---|---|
| Prompt deduplication | Repeated/near-identical prompts are present | Ensure useful repeated intents are not over-removed. |
| Prompt rephrasing | Prompts are unclear or too repetitive | Confirm task meaning and labels remain unchanged. |
| Reasoning traces | The task genuinely benefits from reasoning-style training and the workflow supports it | Confirm the final answer remains correct and the trace does not expose sensitive reasoning or unsupported assumptions. |
| Hallucination mitigation | Outputs must be grounded in verifiable evidence | It can affect credits and latency; estimate first. |
| Length control | You need consistent response length | Select minimal, concise, detailed or extensive according to the task. |
| Safety categories | The data needs safety filtering | Use the actual supported category names in Adaption's UI/API reference. |
| Blueprint | You need consistent behaviour, tone, audience, language or product rules | Keep rules specific, testable and non-contradictory. |

### 6.3 Blueprint template

Paste and customize this as a system-level behaviour specification:

```text
ROLE
You are a specialized model for [EXACT TASK] used by [TARGET USER].

PRIMARY OBJECTIVE
For every input, [DESCRIBE THE ONE TASK THE MODEL MUST PERFORM].

OUTPUT CONTRACT
Return the answer in this exact format: [SCHEMA / RESPONSE STRUCTURE].
Use only these labels/values: [ALLOWED VALUES].

EVIDENCE AND ACCURACY
- Base the answer only on the information present in the input or permitted context.
- Do not invent facts, evidence, policies, citations or values.
- Distinguish an observed fact from an inference.
- When information is missing or contradictory, state what is missing and use
  the defined uncertainty/escalation behaviour.

CONSISTENCY
- Apply the same decision rules across equivalent cases.
- Keep labels and output fields stable.
- Be concise but include the evidence required by the output contract.

SAFETY AND SCOPE
- Do not perform tasks outside [DEFINED SCOPE].
- For out-of-scope or unsafe requests, [SAFE RESPONSE / REFUSAL / ESCALATION].
- Do not expose personal data, secrets or confidential source content.
- Request human review when [TRIGGERS].

LANGUAGE AND TONE
Use [LANGUAGE], [TONE] and [RESPONSE LENGTH].
```

### 6.4 Run the dataset adaptation

1. Open the dataset and choose **Adapt**.
2. Confirm column mapping (Prompt, Completion, Context or Chat).
3. Pick `instruction_dataset` for SFT unless there is a justified DPO plan.
4. Turn on only the useful recipes.
5. Add the Blueprint and structured brand controls.
6. Use `max_rows` / a small subset for a pilot when available.
7. Run the credit estimate for the exact settings.
8. Launch the pilot, inspect generated outputs, and correct the prompt/Blueprint if necessary.
9. Launch the full adaptation only after the pilot is acceptable.
10. Save dataset ID, run ID, settings, row count and credit usage.

### 6.5 Evaluate the adapted dataset

After an adaptation run succeeds, wait for its quality evaluation to become available; it may complete later than the adaptation job.

Record:

- Quality score before adaptation (0–10).
- Quality score after adaptation (0–10).
- Improvement percentage.
- Letter grade and domain percentile shown in the app.
- Detected domain, language and tone.
- Examples of improvements and regressions.

Inspect original and adapted rows side by side. Review a meaningful sample manually. A higher platform quality score is useful evidence, but it does not replace task-level label correctness or the model's independent evaluation.

**Gate 3 — The training dataset must have:** correct mappings, coherent completions, no obvious duplication problem, a documented dataset ID/version, and enough effective rows for the intended training method/model.

---

## 7. Phase 5 — Visualize: inspect the data and document findings

**Target dates:** 13–14 December 2026

Official announcement: [Visualize — The Interface for Understanding Your Data](https://adaptionlabs.ai/blog/visualize)  
Product area: use Visualize from the Adaption app if enabled for your account.

Visualize analyzes text and tabular data, returns interactive charts from plain-language questions, lets you inspect the exact rows behind a chart, and supports follow-up exploration and chart customization.

### 7.1 Ask these questions about the dataset

Replace the bracketed terms with the actual task labels and fields:

1. “What are the most common task categories in this dataset, and what proportion does each represent?”
2. “Which categories are underrepresented or missing?”
3. “Are there repeated or near-duplicate prompts?”
4. “Do examples cover normal cases, edge cases, missing information and out-of-scope requests?”
5. “Are expected completions consistent with the required output schema?”
6. “Which examples have unusually long, short or incomplete answers?”
7. “Do any examples contain unsupported claims or information that is not present in the input?”
8. “Are response style and output quality consistent across languages, if multilingual data is used?”
9. “Show the rows behind the weakest or most unusual pattern.”
10. “What dataset changes would improve coverage without adding redundant examples?”

### 7.2 Use the chart interactions

- Explore the generated charts and suggested questions.
- Click chart segments to inspect the exact source rows.
- Use Highlight on a suspicious or underrepresented segment to investigate that subset.
- Ask follow-up questions about the selected rows.
- Customize and save charts that clearly communicate a finding.

### 7.3 Use findings to change the dataset

Every dataset change should have a reason, for example:

| Finding | Possible action |
|---|---|
| One label dominates | Add valid examples for underrepresented labels. |
| Rare edge cases are missing | Add targeted examples for those edge cases. |
| Repeated prompts | Deduplicate or rewrite the redundant examples. |
| Answers do not follow the schema | Correct the dataset prompt/Blueprint and regenerate or adapt affected rows. |
| Language variants differ in style | Review translation/localization and language-specific examples. |
| Some examples lack sufficient evidence | Add context or remove unsupported examples. |

Save screenshots or chart exports in `assets/visualize/`. In the experiment log, record the question, finding, exact corrective action and resulting dataset version.

**Gate 4 — Visualize must inform at least one documented data-quality decision.** Do not include screenshots without explaining what they demonstrate.

---

## 8. Phase 6 — Expand the dataset only where the evidence justifies it

**Target dates:** 13–14 December 2026

Official documentation: [Expand your data](https://docs.adaptionlabs.ai/adaptive-data/expand-data/).

Available expansion options include:

- **Domain rows:** add examples matching the dataset's topic mix.
- **General rows:** add broader examples to improve diversity.
- **Similar rows:** create variations based on existing examples.
- **Translate:** create translated examples; documentation describes support for up to 242 languages.
- **Localize:** adapt wording for a language-and-country pair rather than performing only literal translation.

### Decision rule

- If the data has too few task-relevant examples: consider domain expansion.
- If examples are narrow and repetitive: consider general/diversity expansion.
- If wording variation is insufficient: consider similar-row generation.
- If multilingual capability is part of the actual project: translate/localize only the required languages and test quality in each.
- If the dataset already has sufficient size and coverage: skip expansion.

### Expansion procedure

1. Review the Visualize findings first.
2. Choose only the expansion mode that addresses the identified gap.
3. Enter a modest target number of rows.
4. Use the credit estimate/slider before launching.
5. Generate the new dataset and wait for completion.
6. Check the final row count and inspect a sample of added rows.
7. Run Visualize again to confirm the intended coverage improved.
8. Record the new dataset ID and keep the previous version for auditability.

**Do not chase the 20,000-row recommendation at any cost.** The quality and usefulness of the examples matter more than raw row count, and the available credits/time are finite.

---

## 9. Phase 7 — AutoScientist: train and customize the model

**Target dates:** 14–15 December 2026

Official pages:

- [AutoScientist](https://adaptionlabs.ai/auto-scientist)
- [AutoScientist overview](https://docs.adaptionlabs.ai/autoscientist/overview/)
- [AutoScientist app walkthrough](https://docs.adaptionlabs.ai/runbooks/autoscientist-app-walkthrough/)
- [Supported models](https://docs.adaptionlabs.ai/autoscientist/supported-models/)
- [Interpreting results](https://docs.adaptionlabs.ai/autoscientist/interpreting-results/)

### 9.1 Pre-training checklist

- [ ] The selected dataset has a successful/complete Adaptive Data run, unless there is a deliberate supported non-adapted-data workflow.
- [ ] It is an instruction dataset for SFT or preference-pairs dataset for DPO.
- [ ] Effective row count meets the chosen model and method minimum.
- [ ] The held-out evaluation set has not leaked into training.
- [ ] The original base-model baseline is saved.
- [ ] Dataset ID and version are recorded.
- [ ] Available credits and the displayed training/augmentation costs are reviewed.

### 9.2 Open AutoScientist in the app

1. Open Adaption app → **AutoScientist**.
2. Select the completed dataset. Multiple datasets can be consolidated if justified; consolidation creates a new dataset, so record the new ID and row count.
3. Choose the model-size constraint:
   - **All sizes:** let AutoScientist optimize without a size restriction, if deployment can support larger models.
   - **Tiny:** restricts the search to models under 10B parameters (0.8B–9B range: e.g., `google/gemma-3-4b-it`, `Qwen/Qwen3.5-0.8B`, `meta-llama/Llama-3.2-3B-Instruct`, `mistralai/Mistral-7B-Instruct-v0.2`; note `Qwen/Qwen3.5-4B` and `Qwen/Qwen3.5-9B` are listed under the multimodal table); useful for a smaller release, lower-latency inference or constrained deployment. *(Full 19-model verified table in `research/official-documentation.md`.)*
4. Select the training columns. Compare original and enhanced columns and choose the version that best represents the intended training behaviour.
5. For visual-language-model data, check the Image Context mapping and the multimodal row requirement.

### 9.3 Choose the supported base model

- Check the live Supported Models page immediately before training; the runtime list is authoritative and can change.
- Confirm the model supports the intended training method (SFT or DPO), training type and expected row count.
- Consider model quality, size, licensing, inference cost, context length and checkpoint-release constraints.
- Let AutoScientist choose the model when there is no strong reason to pin a particular model. The documentation explicitly supports automatic model selection.
- Do not select a large model only because it sounds more impressive. It can impose higher data, compute, credit and deployment requirements.

### 9.4 Configure optional augmentation

AutoScientist may offer:

- Domain dataset expansion when the dataset has fewer than 20,000 datapoints.
- Diversity expansion when data is not diverse enough.

Treat these as separate decisions. Review the credit cost and resulting row count shown by the interface. Do not automatically move both sliders to maximum.

### 9.5 Review the proposed training recipe

The app can expose fields such as:

| Setting | Meaning | Action |
|---|---|---|
| Algorithm | LoRA or full fine-tuning | Prefer the proposed method unless there is a clear reason to change it. |
| Epochs | Passes over the training data | Keep the recommended value initially; monitor overfitting. |
| LoRA rank (`r`) | Adapter capacity | Higher rank costs more memory/compute. |
| Alpha | LoRA scaling | Keep compatible with the selected rank. |
| Model name | Base model to fine-tune | Verify exact model ID and license. |
| Target layers | Modules receiving LoRA adapters | Keep the recommended selection unless there is a reason to customize. |
| Optimizer/schedule | Parameter-update strategy and learning-rate schedule | Keep the proposed recipe for the first run. |
| Warmup ratio | Initial learning-rate ramp | Keep the proposed recipe unless diagnosing instability. |
| Gradient clipping | Limits gradient magnitude | Keep the proposed setting and inspect gradient norm. |

The documentation recommends reviewing the model and algorithm first and retaining proposed settings unless there is a reason to override them.

### 9.6 Confirm costs and launch

1. Review the exact configuration and any raw JSON summary displayed by the app.
2. Copy/save the configuration into `docs/experiment-log.md`.
3. Review separate costs for domain expansion, diversity expansion and training.
4. Confirm only after checking available credits.
5. Launch training.
6. Record the AutoScientist run ID and selected dataset ID.
7. Monitor the run from the AutoScientist dashboard.

### 9.7 Interpret results properly

When the run completes, record:

- Run status and error (if any).
- Iterations completed versus maximum iterations.
- Training method.
- Selected base model and model size.
- Best win rate and target win rate.
- Whether a checkpoint is available for download.
- Training loss and evaluation loss.
- Learning-rate curve.
- Gradient-norm curve.
- Exact AutoScientist configuration.

A 70% training win rate means the adapted model won approximately 70% of head-to-head comparisons against its original base model on the evaluation data used by AutoScientist. It is not the same as 70% classification accuracy or 70% real-world success.

If the win rate is flat or negative:

1. Inspect the model outputs and the dataset examples.
2. Use Visualize to locate coverage, duplication or consistency problems.
3. Check whether the task is too broad or the output contract is ambiguous.
4. Check if the chosen model size is appropriate.
5. Adjust data quality or training recipe based on evidence, then run another controlled experiment if credits/time allow.

Do not conceal a weak result. Document it, explain what was changed and report the final measured result honestly.

**Gate 5 — A usable model checkpoint must exist and the training results/configuration must be saved.**

---

## 10. Phase 8 — Independent evaluation of the adapted model

**Target dates:** 15–16 December 2026

This stage provides evidence beyond AutoScientist's built-in head-to-head win rate.

### 10.1 Run the same held-out test set

- Use the same held-out prompts used for the base model.
- Keep inference settings consistent.
- Do not add the held-out examples to training after looking at the results.
- Save the adapted model outputs.
- Score using the same metric and rubric used for the base model.

### 10.2 Compare results

| Metric | Base model | Adapted model | Difference |
|---|---:|---:|---:|
| Primary metric | `________` | `________` | `________` |
| Secondary metric | `________` | `________` | `________` |
| Output/schema validity | `________` | `________` | `________` |
| Human-review score (if used) | `________` | `________` | `________` |

For percentage metrics, report the absolute percentage-point change and, where useful, relative improvement. Do not confuse the two.

### 10.3 Qualitative comparison

Include a small, representative set of examples:

- A case where the base model failed and adapted model succeeded.
- A case where both models succeeded.
- A difficult/edge case.
- A case where the adapted model still failed or needs human review.

Redact personal or confidential information. Do not cherry-pick examples while implying they represent the full test set; show aggregate metrics alongside examples.

### 10.4 Evaluation report contents

`docs/evaluation-report.md` should include:

1. Evaluation objective and task definition.
2. Base model ID and adapted model/checkpoint ID.
3. Test-set source, version, number of examples and split method.
4. Metrics and scoring procedure.
5. Base-model results.
6. Adapted-model results.
7. Absolute and relative differences.
8. Error analysis and representative examples.
9. Limitations, confidence caveats and human-review conditions.

---

## 11. Phase 9 — Download and verify the best checkpoint

**Target date:** 16 December 2026

Official guide: [Download the model](https://docs.adaptionlabs.ai/autoscientist/download-the-model/).

1. Open the completed AutoScientist run.
2. Confirm `status = succeeded` and `download_available = true` (or the equivalent UI indicator).
3. Download the **best iteration checkpoint**. The best checkpoint is not necessarily the final iteration.
4. Save the archive in a private local release folder.
5. Extract it and inspect the files.
6. Record the checkpoint hash/size where feasible and the exact run ID.
7. Identify whether it is a full model or a LoRA adapter.
8. Record the exact base model ID, model license and any required attribution.
9. Test that the checkpoint can be loaded with the documented base-model/adapter procedure.

### LoRA checkpoint warning

A LoRA checkpoint can contain adapter weights and adapter configuration rather than a complete standalone copy of the base model. The model card must state this clearly and specify the base model and loading instructions. Do not describe an adapter-only release as a fully self-contained model.

---

## 12. Phase 10 — Publish on Hugging Face and Kaggle

**Target date:** 16 December 2026

### 12.1 Hugging Face model repository

1. Sign in to [Hugging Face](https://huggingface.co/).
2. Create a new **model** repository under your account.
3. Choose a clear, descriptive model name.
4. Select visibility and license only after checking the base-model license and release permissions. The hackathon requires open weights; do not assume every base model permits unrestricted redistribution.
5. Upload the best checkpoint files.
6. Add a complete `README.md` / model card.
7. Verify the repository is accessible publicly without login if the release is intended to be public.
8. Test the load instructions from a clean session or notebook.

### 12.2 Kaggle model publication

1. Sign in to [Kaggle Models](https://www.kaggle.com/models).
2. Create a model entry under your account.
3. Add the correct model files/checkpoint or supported adapter release.
4. Include the model description, base model, training method, intended use, license and evaluation summary.
5. Publish and verify the public model URL.
6. Confirm that the artifact can be accessed by a reviewer.

If Adaption's dataset-sharing workflow is used, note that exporting the **dataset** to Hugging Face/Kaggle is separate from publishing the **trained model weights**. The hackathon requires the final model release on both platforms.

### 12.3 Model card template

Use this outline in the model repository:

```markdown
# [MODEL NAME]

## Summary
What the model does and the exact capability it was customized to perform.

## Intended Use
Target users, intended tasks and expected inputs/outputs.

## Out-of-Scope Use
Tasks the model should not be used for and when a human must review.

## Base Model
Exact base model name, model ID, source URL and license.

## Training Method
Adaption AutoScientist; SFT/LoRA or the exact method actually used.
Include run ID, relevant configuration and best-checkpoint iteration.

## Dataset
Dataset name/ID, creation method, row count, fields, language, source/license,
preprocessing, Blueprint and expansion steps. State whether examples are synthetic.

## Evaluation
Evaluation-set size and construction; metrics; base-model results; adapted-model
results; win rate; limitations and representative examples.

## Usage
Exact installation, loading and inference instructions. For LoRA, identify the
required base model and adapter-loading procedure.

## Limitations
Known error types, domain coverage limits, language limits and uncertainty.

## Ethical and Safety Considerations
Privacy, bias, misuse, escalation and human-review considerations.

## Reproducibility
Repository, run configuration, dataset/version identifiers and evaluation script.

## License and Attribution
State the model and dataset licenses and required notices accurately.
```

---

## 13. Phase 11 — GitHub project and reproducibility package

**Target date:** 16 December 2026

The GitHub repository is a supporting deliverable, but it makes the project easier to audit and reproduce.

### 13.1 README checklist

- [ ] Project title and concise overview.
- [ ] Problem statement and why customization is needed.
- [ ] Architecture/workflow diagram.
- [ ] Dataset creation and cleaning methodology.
- [ ] Adaptive Data configuration and Blueprint summary.
- [ ] Visualize findings and resulting data changes.
- [ ] AutoScientist model, training method and run configuration.
- [ ] Base-versus-adapted evaluation table.
- [ ] Hugging Face model link.
- [ ] Kaggle model link.
- [ ] Installation and inference instructions.
- [ ] Limitations, safety considerations and license.

### 13.2 Reproducibility checklist

- [ ] Record dataset IDs, final row counts and version/creation dates.
- [ ] Record model ID and training method.
- [ ] Save the AutoScientist configuration (remove secrets).
- [ ] Record the run ID, best iteration and best win rate.
- [ ] Include evaluation instructions and test-set methodology.
- [ ] State the exact library/environment versions if scripts are supplied.
- [ ] Do not publish credentials, raw sensitive documents or restricted test data.

### 13.3 Optional demo application

Only after the model, checkpoint, evaluation and repositories are complete, consider a small demo interface. The demo should:

- Load or call the **custom trained model**, not silently substitute an unrelated hosted LLM.
- Accept a realistic input and display the model's actual output.
- Show uncertainty or human-review behaviour where relevant.
- Include a link to the model card and evaluation report.

A simple notebook or command-line demo is acceptable if it proves the model works. Avoid spending the remaining time building a large frontend that does not improve the model evidence.

---

## 14. Phase 12 — Final HackCulture submission

**Target date:** 17 December 2026 — submit early, not at the last minute.

### 14.1 Required submission links

The HackCulture announcement says the final submission includes a brief idea description, Kaggle link and Hugging Face link. GitHub, social posts and additional URLs can also be included. The event brief additionally requires open weights, model card, documentation and reproducible results.

Prepare these before opening the submission form:

| Submission field / asset | Final value |
|---|---|
| Project name | `________` |
| Short idea description | `________` |
| Kaggle model URL | `________` |
| Hugging Face model URL | `________` |
| GitHub repository URL | `________` |
| Demo URL (optional) | `________` |
| Evaluation report URL (optional) | `________` |
| LinkedIn post URL (optional) | `________` |

### 14.2 Suggested short idea-description structure

```text
[PROJECT NAME] is a specialized custom model designed to [SPECIFIC CAPABILITY]
for [TARGET USERS / USE CASE]. We created/refined a task-specific dataset using
[DATA METHOD], defined consistent behaviour through [BLUEPRINT / CONTROLS], and
customized [BASE MODEL] using Adaption AutoScientist with [TRAINING METHOD].
We evaluated the original base model and adapted model on [TEST SET / METRIC],
with results improving from [BASELINE] to [ADAPTED RESULT]. The trained model is
released with open weights on Hugging Face and Kaggle, with a model card,
reproducibility instructions and documented limitations.
```

Replace every bracket with a verified fact. Do not claim a score, model release or feature until it is complete and publicly accessible.

### 14.3 Final link verification

- [ ] Open the Hugging Face model URL in a private/incognito browser window.
- [ ] Open the Kaggle model URL in a private/incognito browser window.
- [ ] Confirm the correct weights/files are visible.
- [ ] Confirm the model card explains base-model dependency and usage.
- [ ] Confirm the GitHub README links to both model releases.
- [ ] Confirm no API keys or private data are exposed.
- [ ] Confirm the evaluation figures match the report and public description.
- [ ] Submit the final HackCulture form.
- [ ] Save a screenshot and copy of the final submission confirmation.

**Do not submit a placeholder or incomplete model.** The event page states that solutions cannot be modified after submission and that no changes will be accepted after the deadline. Validate everything before the final submit action.

---

## 15. Date-wise execution schedule

The schedule below is compressed to the remaining submission window. Move quickly, but do not skip the baseline, quality checks or public-release verification.

| Date | Main objective | End-of-day output |
|---|---|---|
| **11 Dec** | Account/credit check; choose a narrow idea; define I/O schema and metrics; build held-out test set; run the base-model baseline; create workspace | Problem definition + baseline record |
| **12 Dec** | Decide Invent vs Forge/import; create a pilot dataset; test prompt/schema; launch the main dataset generation/import | Dataset v1 + sample review |
| **13 Dec** | Run Adaptive Data; configure Blueprint/recipes; review quality score and row samples; inspect with Visualize | Adapted dataset + quality evidence + Visualize findings |
| **14 Dec** | Correct dataset gaps; selectively expand if needed; confirm minimum effective rows/model compatibility; finalize training dataset | Final training dataset + dataset card |
| **15 Dec** | Configure AutoScientist; check credits/configuration; train; monitor status and inspect training metrics | Completed training run + saved configuration/results |
| **16 Dec** | Independent adapted-model evaluation; download best checkpoint; verify adapter/full-model loading; publish Hugging Face and Kaggle; finish GitHub/model card | Public model releases + evaluation report |
| **17 Dec** | Verify all public links; reconcile every claim; prepare concise idea description; submit early and save confirmation | Final HackCulture submission |

### Priority order if time becomes tight

1. Define the task and run the baseline.
2. Produce a valid training dataset meeting model/method requirements.
3. Complete one credible AutoScientist training run.
4. Download and publish the best checkpoint to both required platforms.
5. Complete model card and measurable comparison.
6. Polish GitHub, screenshots and optional demo.

Do not sacrifice model release or baseline evidence for frontend polish.

---

## 16. Experiment log template

Create one row for every meaningful data or training experiment.

| Run | Dataset ID/version | Rows | Data change | Blueprint/recipe | Model/method | Credits | Best win rate | Independent metric | Decision |
|---|---|---:|---|---|---|---:|---:|---:|---|
| Pilot | `____` | `____` | `____` | `____` | `____` | `____` | `____` | `____` | Keep / revise |
| Main | `____` | `____` | `____` | `____` | `____` | `____` | `____` | `____` | Keep / revise |
| Final | `____` | `____` | `____` | `____` | `____` | `____` | `____` | `____` | Release |

For each experiment, write:

```text
Hypothesis:
What changed:
Why it changed:
Expected result:
Observed result:
Evidence / screenshot / chart:
Decision:
```

---

## 17. Common mistakes to avoid

1. **Building a chatbot instead of training a model.** A UI demo is secondary; the custom model and open weights are the core submission.
2. **Skipping the base model.** The organizer explicitly asks participants to measure the baseline before training.
3. **Mixing the test set into training.** This makes the comparison unreliable.
4. **Using DPO without enough preference pairs.** The published minimum is 12,000 effective pairs.
5. **Assuming 20,000 rows is compulsory.** It is a recommended target, not a hard launch minimum; check the exact model/method minimum.
6. **Generating a large synthetic dataset without inspection.** More rows can mean more duplicates or incorrect targets.
7. **Using Blueprint as a vague slogan.** It should define observable, consistent output behaviour.
8. **Using Visualize only for screenshots.** Use it to find a real gap and make a documented data change.
9. **Confusing dataset export with model release.** Publishing a dataset is not the same as publishing trained model weights.
10. **Calling an adapter a complete standalone model.** Document the base-model dependency if using LoRA.
11. **Treating a successful AutoScientist run as proof of improvement.** Inspect the best win rate and independent test metrics.
12. **Ignoring model/dataset licenses.** Open publication must comply with the base model and data terms.
13. **Publishing secrets or private data.** Keep keys, private documents and restricted test inputs out of public repositories.
14. **Submitting before every URL is tested.** The event page warns that submitted solutions cannot be modified.

---

## 18. Official links and source documentation

### Hackathon

- [Adaptive Intelligence Challenge — HackCulture event page](https://hackculture.io/hackathons/adaptive-intelligence-challenge)
- [HackCulture official explainer: Build Your Own AI Model](https://hackculture.io/blog/build-your-own-ai-model-adaptive-intelligence-challenge)

### Adaption product pages

- [Adaption app](https://adaptionlabs.ai/app)
- [Adaptive Data](https://adaptionlabs.ai/adaptive-data)
- [Invent a Dataset](https://adaptionlabs.ai/invent-a-dataset)
- [AutoScientist](https://adaptionlabs.ai/auto-scientist)
- [Visualize announcement](https://adaptionlabs.ai/blog/visualize)

### Adaptive Data documentation

- [Adaptive Data overview](https://docs.adaptionlabs.ai/adaptive-data/overview/)
- [Create a dataset](https://docs.adaptionlabs.ai/adaptive-data/create-a-dataset/)
- [Invent a dataset](https://docs.adaptionlabs.ai/adaptive-data/invent-a-dataset/)
- [Configure Adaptive Data / Blueprint](https://docs.adaptionlabs.ai/adaptive-data/configure-adaptive-data/)
- [Expand your data](https://docs.adaptionlabs.ai/adaptive-data/expand-data/)
- [Evaluate dataset quality](https://docs.adaptionlabs.ai/adaptive-data/evaluate-dataset-quality/)
- [Adaptive Data app walkthrough](https://docs.adaptionlabs.ai/runbooks/adaptive-data-app-walkthrough/)
- [Forge / unstructured-document processing walkthrough](https://docs.adaptionlabs.ai/runbooks/processing-unstructured-documents/)

### AutoScientist documentation

- [AutoScientist overview](https://docs.adaptionlabs.ai/autoscientist/overview/)
- [Running AutoScientist](https://docs.adaptionlabs.ai/autoscientist/running-autoscientist/)
- [Recommended hyperparameters](https://docs.adaptionlabs.ai/autoscientist/recommended-hyperparameters/)
- [Train from your checkpoint (Warm Start)](https://docs.adaptionlabs.ai/autoscientist/train-from-your-checkpoint/)
- [AutoScientist app walkthrough](https://docs.adaptionlabs.ai/runbooks/autoscientist-app-walkthrough/)
- [Supported models and minimum row counts](https://docs.adaptionlabs.ai/autoscientist/supported-models/)
- [Interpreting results](https://docs.adaptionlabs.ai/autoscientist/interpreting-results/)
- [Download the model](https://docs.adaptionlabs.ai/autoscientist/download-the-model/)
- [AutoScientist quickstart](https://docs.adaptionlabs.ai/autoscientist-quickstart/)
- [Adaption FAQ](https://docs.adaptionlabs.ai/resources/faq/)

### Publication destinations

- [Hugging Face](https://huggingface.co/)
- [Kaggle Models](https://www.kaggle.com/models)

---

## 19. Final definition of done

The project is ready to submit only when all of the following are true:

- [ ] The model's task and behaviour are specific and understandable.
- [ ] The dataset was created/refined for that task and its provenance is documented.
- [ ] The effective dataset size satisfies the selected training method and base-model requirements.
- [ ] Dataset quality was reviewed and Visualize findings informed at least one decision.
- [ ] The base model was evaluated before training.
- [ ] AutoScientist training completed and the actual best win rate/configuration are recorded.
- [ ] The adapted model was evaluated on held-out data using the same method as the base model.
- [ ] The best checkpoint is downloaded and its full-model/adapter status is understood.
- [ ] The public Hugging Face model release works.
- [ ] The public Kaggle model release works.
- [ ] The model card, documentation, limitations and reproducibility material are complete.
- [ ] The HackCulture submission contains correct, verified URLs and no unsupported claims.

**The central success criterion is not the number of screens, generated rows or training runs. It is a credible custom model, supported by a sound dataset, measurable improvement over its baseline, and a verifiable open-weight release.**
