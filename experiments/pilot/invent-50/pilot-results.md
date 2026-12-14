# Pilot Results & Phase 3 Readiness — `invent-50`

**Decision:** **`CONDITIONAL PASS`**  
**Verified Credit Spend:** `5 Credits` (`1,250 -> 1,245` credits remaining; `895` above the `350`-credit reserve)  
**Retained Clean Rows:** `31 / 50` (`62%`) · **Quarantined:** `19 / 50` (`38%`)

---

## 1. Decision Rationale (`CONDITIONAL PASS`)
- **Strengths:** `0%` eval leakage (`eval_250` & `eval_249_blind`), `0` revoked/deprecated MITRE IDs, `0` duplicates/empties, `96.38%` verbatim evidence grounding, and coverage across all 7 SOC log sources.
- **Defects Requiring Quarantine (`19` rows):**
  1. `5` rows used legacy `'Defense Evasion'` instead of v20.1 `'Stealth'` / `'Defense Impairment'`.
  2. `12` rows had tactic-to-technique mismatches against STIX v20.1 `kill_chain_phases`.
  3. `3` schema-valid rows (`16, 20, 35`) had paraphrased/ungrounded evidence strings.
- **Critical Coverage Gap:** `false_positive` had **`0 / 50` rows** (`true_positive` dominated at `42 / 50`), and `4` v20.1 tactics (`Defense Impairment`, `Impact`, `Resource Development`, `Stealth`) had `0` clean rows.

---

## 2. Phase 3 Readiness Plan (`2,000–2,350` Main Dataset — Not Yet Started)

1. **Multi-Batch Prompting by Disposition (Do Not Use One Monolithic Prompt):**
   - Because a single mixed prompt skewed `84%` `true_positive` and `0%` `false_positive`, split Phase 3 `datasets.invent` into targeted batches (e.g., dedicated `false_positive` + `benign_positive` batch, dedicated `insufficient_evidence` + `out_of_scope` batch, and dedicated `true_positive` batch emphasizing `Defense Impairment`, `Impact`, `Resource Development`, and `Stealth`).
2. **Hard Prompt Fixes:**
   - Explicitly prohibit `'Defense Evasion'` ("NEVER output 'Defense Evasion' — use 'Stealth' or 'Defense Impairment'").
   - Require `mitre_tactic` to list ALL official v20.1 tactics for each technique ID (or resolve `mitre_tactic` deterministically post-download via `enterprise-attack-20.1.json` in a documented derived file).
3. **Training-Size Check:**
   - `31` clean pilot rows + `11` non-overlapping source templates = `42` rows (well below `google/gemma-3-4b-it`'s **`1,000`-row minimum effective SFT size**).
   - At a conservative `~62%`–`80%` clean acceptance rate, generating **`2,000–2,350`** raw rows (`200–235` credits) will yield **`~1,240–1,880` clean training rows**, comfortably clearing the `1,000`-row SFT minimum while preserving `≥ 350` reserve.
4. **Leakage Protection:** Run `scripts/validate_invent_pilot.py` locally on every Phase 3 batch against `eval_250.jsonl` and `eval_249_blind.jsonl` before AutoScientist training.
