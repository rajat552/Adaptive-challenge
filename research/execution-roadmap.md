# Execution Roadmap — Dec 11 to Dec 17, 2026

**Hard Deadline:** **December 17, 2026, 11:59 PM** (HackCulture — no edits allowed after submission).  
**Updated:** December 11, 2026 (Verified Account Balance Recorded)

### Verified Adaption Account & Budget Guardrail
- **Plan:** Free (no payment method added)
**Available Credits (Dec 14):** **1,237** (Free plan; `5` credits `invent-50` + `6` credits `phase3-v2-60` + `2` credits `phase3-v3-tp-20`; `887` above the `350`-credit reserve)
- **Mandatory Reserve:** **≥ 350 credits** (maximum planned spend without explicit user approval: **900 credits**)

---

## Day-by-Day Schedule (Working Backward from Dec 17)

| Date | Phase | Concrete Tasks & Milestones | Gate / Deliverable | Credit Action |
|---|---|---|---|---|
| **Dec 11 (Today)** | **Phase 0, 1 & 2** | 1. Sign in to Adaption (via HackCulture referral) & record exact credit balance + plan.<br>2. Confirm HF & Kaggle accounts.<br>3. Approve `SOC-Triage-LM` + **`google/gemma-3-4b-it`**.<br>4. Build the **leakage-safe independent benchmark** locally (15 non-overlapping source templates + ~50 separately reviewed edge-case rows; **never uploaded to Adaption**).<br>5. Run unmodified **`google/gemma-3-4b-it` baseline** on the offline benchmark and save scores. | Problem definition locked; leakage-safe offline benchmark; **Baseline results saved** (`experiments/baseline-results.md`). | **0 credits spent** |
| **Dec 12–14** | **Phase 2 (Pilot Complete: `CONDITIONAL PASS`) & Phase 3 Prep** | 1. Acquired `soc_alert_triage_mitre` (`4a431d9c...`, `50` rows, `5` credits spent, `1,245` remaining).<br>2. Audited locally: `31/50` (`62%`) clean, `19/50` quarantined, `0%` eval leakage.<br>3. Prepared `generation-prompt-v2.md` (38-technique v20.1 allowlist) + 6-batch Phase 3 plan (`2,200` requested rows; **generation not started**). | `pilot-results.md`, `phase-2-remediation-report.md`, `main-dataset-batch-plan.yaml` | `5` credits spent (`1,245` left; `≥ 350` reserve intact) |
| **Dec 13** | **Phase 5 & 6 (Visualize & Remediate)** | 1. Open Dataset v1 in **Visualize**; inspect disposition, severity, and 15-tactic distribution.<br>2. Export Visualize charts to `assets/visualize/` and document findings.<br>3. Apply targeted **Expand** (`domain_rows`, `estimate=True` first) only if Visualize reveals a real gap. | Final Training Dataset v2 + Visualize findings documented. | Modest Expand only if justified |
| **Dec 14** | **Phase 7 (AutoScientist Training)** | 1. Verify final dataset ≥1,000 effective rows, 0% overlap with offline benchmark, 100% valid v20.1 IDs.<br>2. Check actual credit balance & run `autoscientist.recommend_hyperparams` (`google/gemma-3-4b-it`, SFT + LoRA, `batch_size="max"`).<br>3. Obtain explicit approval and launch AutoScientist (`max_iterations=3`, `target_win_rate=0.75`). | Completed AutoScientist run + saved config & training log (`experiments/training-log.md`). | Main training run (explicit approval; keep ~25% reserve) |
| **Dec 15** | **Phase 8 & 9 (Eval & Checkpoint)** | 1. Download best-iteration `.tgz` checkpoint via `autoscientist.with_streaming_response.download(run.id)`.<br>2. Verify extracted files (`adapter_config.json`, `adapter_model.safetensors`, `tokenizer.json`).<br>3. Run independent evaluation on the **offline leakage-safe benchmark** (identical settings to baseline).<br>4. Compute deltas + qualitative error analysis. | Verified local checkpoint + `experiments/evaluation-results.md`. | **0 credits spent** |
| **Dec 16** | **Phase 10 & 11 (Publish & Docs)** | 1. Publish open-weight LoRA model (`google/gemma-3-4b-it` base) + `MODEL_CARD.md` + `inference.py` on **Hugging Face**.<br>2. Publish open-weight model + documentation on **Kaggle Models**.<br>3. Finalize GitHub repository (`README.md`, `datasets/README.md`, validation & eval scripts).<br>4. Test both public URLs in an incognito browser & run clean load test. | Live public **HF** & **Kaggle** model pages + complete GitHub repo. | **0 credits spent** |
| **Dec 17 (Submit Early)** | **Phase 12 (Final Submission)** | 1. Reconcile all numbers across HF, Kaggle, GitHub, and evaluation report.<br>2. Verify every public link in incognito.<br>3. Submit final HackCulture form **well before 11:59 PM**.<br>4. Save confirmation screenshot. | **Final HackCulture Submission Complete.** | **0 credits spent** |
