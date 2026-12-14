# Pilot Experiment — Adaption Invent 50 (`invent-50`)

**Status:** **COMPLETED — `CONDITIONAL PASS`** (`5` credits spent; `1,245` credits remaining; `31/50` clean rows accepted, `19/50` quarantined)

---

## 1. Purpose & Execution Summary
- **Dataset:** `soc_alert_triage_mitre` (`4a431d9c-a716-4445-810e-a2f11676e49d`, `50` rows, `Text`, `instruction_dataset`)
- **Quality Audit:** [`validation-report.md`](validation-report.md) · [`pilot-results.md`](pilot-results.md)
- **Derived Splits:** [`accepted-pilot-dataset.jsonl`](accepted-pilot-dataset.jsonl) (`31` rows) · [`quarantined-rows.jsonl`](quarantined-rows.jsonl) (`19` rows)
- **Files in This Directory:**
  - [`generation-prompt.md`](generation-prompt.md): Exact Invent prompt (`SHA-256: 712a9b00...`).
  - [`pilot-specification.yaml`](pilot-specification.yaml): Request & budget specification.
  - [`generation-metadata.json`](generation-metadata.json) · [`record-manifest.json`](record-manifest.json) · [`class-distribution.json`](class-distribution.json)
  - [`validation-report.json`](validation-report.json) · [`mitre-validation-report.json`](mitre-validation-report.json) · [`overlap-report.json`](overlap-report.json)

---

## 2. Adaption `datasets.invent` Request & Domain Retrieval Procedure

Per official Adaption Invent documentation ([Guide](https://docs.adaptionlabs.ai/adaptive-data/invent-a-dataset/), [`datasets.invent`](https://docs.adaptionlabs.ai/api/python/resources/datasets/methods/invent), [`datasets.invent_domains`](https://docs.adaptionlabs.ai/api/python/resources/datasets/methods/invent_domains)):
- **Output Schema (`training_type="instruction_dataset"`):** Returns `enhanced_prompt` and `enhanced_completion`.
- **No Translation / Localization:** Do not set `translate` or `localize` for the pilot.
- **Verified Domain/Subdomain Retrieval (Do NOT Guess Codes):**
  The docs do not publish a static domain table; retrieve currently supported `code` / `domain.subdomain` values dynamically via `client.datasets.invent_domains()` or:
  ```bash
  curl https://api.prod.adaptionlabs.ai/api/v1/datasets/invent/domains \
    -H "Authorization: Bearer $ADAPTION_API_KEY"
  ```
  Note: When `domains` and `subdomains` are omitted, `dataset_prompt` drives taxonomy inference (returns HTTP `400` if unmappable). When `domains` is supplied, it disables taxonomy inference from `dataset_prompt`.

---

## 3. Estimate-Only Procedure (`estimate=True`) & Credit Guardrail

1. **Pre-Flight Estimate Only:** Call `client.datasets.invent(..., estimate=True)` (returns `estimated_credits` and `available_credits` with `id=null`, `status=null`, and `0` credits charged) or inspect the live `/app/invent/.../summary` Credit Summary without clicking Launch.
2. **Expected Quote Verification:**
   - **Current available credits:** `1,250` (Free plan, `$0` spent)
   - **Previously observed in-app quote:** `5 credits` for `50` Text `instruction_dataset` rows (`0.1 credits/row`)
   - **Expected post-generation balance:** `1,245` credits
   - **Protected mandatory reserve:** `≥ 350` credits (`895` credits above reserve)
   - **Stop Rule:** If `estimate=True` returns any value other than `5` credits, **stop and report the difference** before executing.

---

## 4. Training Readiness Analysis (Why 50 Rows Is Not Training-Ready)

- `google/gemma-3-4b-it` on Adaption AutoScientist requires a **minimum of 1,000 effective SFT rows** (`configs/model/gemma-3-4b-it.yaml`).
- This **50-row pilot** is strictly a quality-validation gate (`5%` of the minimum).
- **Planned Main Dataset Phase (Not Yet Started):** After `scripts/validate_invent_pilot.py` passes on the 50-row pilot, scale `datasets.invent` to **2,000–2,350 requested rows** (`200–235` estimated credits), inspect in **Visualize**, and run `estimate=True` on any targeted Adapt/Expand step while maintaining the `≥ 350` credit reserve.
