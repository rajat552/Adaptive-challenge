# Phase 3 Main Launch Readiness Report

**Decision:** **`MAIN DATASET COST VERIFIED — AUTOSCIENTIST COST STILL UNVERIFIED`**  
**Generation Status:** **NOT STARTED** (`0` main credits spent)  
**Last Verified Balance:** **`1,237 Credits`** (`Free` plan; mandatory reserve `≥ 350 Credits`)

---

## 1. Audit of the 5 Quarantined V3 Records (`phase3-v3-tp-20`)
1. **`tp_core` Row 0:** `T1059.001` (`Execution`), but generator added `'Defense Evasion'` (model non-compliance on `-EncodedCommand`).
2. **`tp_core` Row 1:** `evidence_indicators` unescaped `\"privileged\":true` -> `"privileged":true` (failed literal substring check against escaped JSON in `enhanced_prompt`).
3. **`tp_core` Row 3:** `T1110` + `T1078`, generator emitted `['Credential Access', 'Initial Access']` (omitted `Stealth`, `Persistence`, `Privilege Escalation` for `T1078`).
4. **`tp_core` Row 8:** `T1059.001` + `T1218.005`, generator guessed `['Execution', 'Command and Control']` instead of STIX `['Execution', 'Stealth']`.
5. **`tp_underrep` Row 2 (`GlobalRow 12`):** `T1036.005` + `T1027` (`['Stealth']`), generator added `'Execution'` from `csc.exe` context.

**Remediation Applied:** Created **V3.1** TP prompts (`experiments/training/prompts/v3.1/`) explicitly forbidding tactic guessing from alert context, requiring all 4 tactics on `T1078`, and requiring literal unescaped evidence substrings (preserving V2 and V3 untouched).

## 2. Weighted Clean-Yield Projection (`2,200` Requested Rows)
- `TP Core`: `800 × 60% = 480.0`
- `TP Underrepresented`: `400 × 90% = 360.0`
- `Benign Positive`: `300 × 100% = 300.0`
- `False Positive`: `350 × 80% = 280.0`
- `Insufficient Evidence`: `200 × 80% = 160.0`
- `Out of Scope`: `150 × 90% = 135.0`
- **Total Projected Clean Rows:** **`1,715.0`** (`77.95%`) — exceeds `google/gemma-3-4b-it`'s `1,000`-row SFT minimum (`+715` buffer). *(Low-sample 10-row pilot projection; not guaranteed.)*

## 3. Credit Budget & AutoScientist Cost Status
- **Main Dataset (`2,200` rows):** **`220 Credits`** (`80 + 40 + 30 + 35 + 20 + 15`, verified earlier today on `/app/invent/.../summary`).
- **Expected Balance After Main Dataset:** `1,237 − 220 =` **`1,017 Credits`** (`667 Credits` headroom above the `350`-credit reserve).
- **AutoScientist Cost:** **UNVERIFIED** (`autoscientist.create` has no `estimate=True`; UI displays itemized order price only after clicking `Continue` on `/finetune/confirm`; `SAME DOMAINS` / `OTHER DOMAINS` augmentation must be set to **`0`**).
- **Browser Session Note:** Chrome session expired (`401 -> /app/auth`) during the final re-check; re-authenticate before launching sequential batches.
