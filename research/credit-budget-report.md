# Credit Budget Report — `SOC-Triage-LM`

**Date:** December 14, 2026 (Updated Post-Pilot)  
**Hackathon Deadline:** December 17, 2026, 11:59 PM  
**Target Model:** `google/gemma-3-4b-it` (Text-only SFT + LoRA, `batch_size="max"`)  
**Status:** **Phase 2 Pilot Complete (`5` credits spent)** — **1,245 credits remaining** (`895` above the `350`-credit reserve).

---

## 1. Verified Adaption Account & Balance

Verified directly in the Adaption web app (`/app/plans`, `/app/settings`):

| Account Field | Verified Value |
|---|---|
| **Account** | Rajat Aggarwal (`rajatnith28@gmail.com`) |
| **Plan** | **Free** (`$0`, "No card. Pay as you go.") |
| **Initial Verified Credits (Dec 11)** | **1,250** |
| **Phase 2 Pilot Spend (`4a431d9c...`)** | **5** (`soc_alert_triage_mitre`, 50 rows) |
| **Current Available Credits (Dec 14)** | **1,245** (verified on `/app/plans`) |
| **Credit Value** | **1 credit = \$1** |
| **Credit Expiration** | **Do not expire** |
| **Payment Method** | **None added** |
| **Mandatory Reserve** | **≥ 350 credits** (hard floor unless explicitly approved) |
| **Remaining Spendable Envelope** | **≤ 895 credits** (`1,245 − 350`) |

---

## 2. Estimation Mode Findings (Live App + Official Docs)

Per project rules, no fixed credit rates were assumed. Live read-only inspection of `https://adaptionlabs.ai/app` and `https://docs.adaptionlabs.ai` yielded:

1. **Invent a Dataset (`/app/invent/.../summary`, Text `instruction_dataset`) — VERIFIED:**
   - The in-app **Credit Summary** displays exact `Dataset Cost` before launching (`Launch` was **not** clicked).
   - Observed quotes across `1`–`5,000` rows (Free-plan limit: 5,000 rows/request):
     - **50 rows:** `5 Credits`
     - **1,000 rows:** `100 Credits`
     - **2,000 rows:** `200 Credits`
     - **2,350 rows:** `235 Credits`
     - **5,000 rows:** `500 Credits`
   - Effective observed quote in UI: **0.1 credits/row** for Text `instruction_dataset` invention.

2. **Adaptive Data Import & Adapt + Blueprint (`/app/new-dataset/adapt`, `datasets.adapt`) — UNVERIFIED:**
   - The UI requires importing/uploading a dataset before displaying any credit estimate; `datasets.adapt(..., estimate=True)` requires an existing `dataset_id`.
   - Because production dataset upload and job execution are paused pending approval, exact Adapt + Blueprint credit cost is **UNVERIFIED**.

3. **Optional Expand (`/app/expand-portal`, `datasets.augment`) — UNVERIFIED:**
   - The UI requires selecting or importing an existing dataset before displaying a credit estimate; `datasets.augment(..., estimate=True)` requires an existing `dataset_id`.
   - Exact Expand credit cost is **UNVERIFIED**.

4. **AutoScientist SFT + LoRA Training (`/app/autoscientist`, `autoscientist.create`) — UNVERIFIED:**
   - **Verified limitation:** `autoscientist.create` has **NO `estimate=True` parameter**, and `autoscientist.recommend_hyperparams` returns hyperparameters without a credit quote.
   - The UI shows `"You haven't adapted any data yet"` and does not publish a static per-hour or per-iteration rate card.
   - Exact training cost for `google/gemma-3-4b-it` (`max_iterations=3`, `batch_size="max"`) is **UNVERIFIED**.

---

## 3. Credit Allocation Table

| Operation | Scope / Target Rows | Est. Credits | Verification Status | Expected Balance After | Notes / Pre-Flight Gate |
|---|---|---:|---|---:|---|
| **Starting Balance** | Verified Free Plan | — | **VERIFIED** | **1,250** | \$0 spent; no card added |
| **1. Invent Pilot** (`datasets.invent`) | 50 edge-case rows | **5** | **VERIFIED** (in-app quote) | **1,245** | Test JSON schema + MITRE v20.1 IDs before scaling |
| **2. Invent Main** (`datasets.invent`) | 2,000–2,350 diverse rows (15 v20.1 tactics + 5 dispositions) | **200–235** | **VERIFIED** (in-app quote) | **1,010–1,045** | Exceeds 1,000-row SFT minimum for `google/gemma-3-4b-it` |
| **3. Import & Adapt Existing SOC Dataset** (`datasets.adapt`) | 50 deduplicated non-overlapping source templates | **UNVERIFIED** | **UNVERIFIED** | ≤ 1,010 | Must run `estimate=True` / in-app quote on the 50-row subset before executing |
| **4. Blueprint Processing** (`brand_controls.blueprint`) | Applied during `datasets.adapt` pipeline | **UNVERIFIED** | **UNVERIFIED** | ≤ 1,010 | Included in `datasets.adapt(..., estimate=True)` quote |
| **5. Optional Expand** (`datasets.augment`, `domain_rows`) | Only if **Visualize** shows a tactic/disposition gap | **UNVERIFIED** | **UNVERIFIED** | ≤ 1,010 | Optional; skip if Invent + Adapt already cover all 15 tactics; `estimate=True` required |
| **6. AutoScientist SFT + LoRA** (`google/gemma-3-4b-it`) | ~2,050–2,400 rows, `max_iterations=3`, `batch_size="max"` | **UNVERIFIED** | **UNVERIFIED** | **≥ 350** | No `estimate=True`; run `recommend_hyperparams` & verify remaining balance ≥ 350 reserve |
| **Mandatory Reserve** | Contingency + safety buffer | **≥ 350** | **HARD FLOOR** | **≥ 350** | Do not breach without explicit user approval |

### Budget Envelope Summary
- **Verified Invent Allocation (Pilot + 2,350-row Main):** **240 credits** (leaving **1,010 credits**).
- **Remaining Budget Above 350-Credit Reserve:** **660 credits** (`1,010 − 350`) available to cover:
  - Adapt + Blueprint on the 50 deduplicated source templates (**UNVERIFIED**),
  - Optional Expand if justified by Visualize (**UNVERIFIED**), and
  - AutoScientist SFT + LoRA training on `google/gemma-3-4b-it` (**UNVERIFIED**).

---

## 4. Recommended Next Gate (Pending Your Approval)

1. Build the **leakage-safe offline benchmark** locally (15 held-out source templates + ~50 edge-case rows; **0 credits**, never uploaded to Adaption) and run the unmodified `google/gemma-3-4b-it` baseline.
2. Approve executing **only** the **5-credit (50-row) Invent pilot** + **uploading the 50-row deduplicated source subset solely to check its `estimate=True` / in-app quote** for Adapt + Blueprint.
3. Review the exact Adapt + Blueprint quote and pilot quality before approving the 200–235 credit main Invent run and AutoScientist training.
