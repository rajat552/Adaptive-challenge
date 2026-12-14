# Validation Report — `invent-50` Pilot (`soc_alert_triage_mitre`)

**Dataset ID:** `4a431d9c-a716-4445-810e-a2f11676e49d`  
**Raw File:** `pilot-dataset.jsonl` (`50,112` bytes, SHA-256 `fbf89fdb5fef6743d6661f561f88cfa2f4575954e8c563f10dd9e7d6a3c59c92`)  
**Decision:** **`CONDITIONAL PASS`** (`31` accepted / `19` quarantined)

---

## 1. Structural & Format Integrity (VERIFIED)
- **Actual Row Count:** `50` (`enhanced_prompt` and `enhanced_completion` present on all `50` rows)
- **Malformed JSONL / Nulls / Empties / Duplicates:** `0` (`50` unique prompts, `50` unique canonical prompts)

## 2. Strict JSON Schema Validation (45/50 Passed — 5 Failed)
- **Passed:** `45 / 50` (`90.0%`)
- **Failed (`5` rows — rows `1, 5, 12, 26, 27`):** All 5 failed because `mitre_tactic` contained the legacy pre-v20.1 string `'Defense Evasion'` instead of `'Stealth'` or `'Defense Impairment'`.

## 3. Disposition & Severity Distribution
| Disposition | All 50 Rows | Accepted (31 Rows) | Target |
|---|---:|---:|---:|
| `true_positive` | `42` (84%) | `24` | ~10 |
| `benign_positive` | `5` (10%) | `5` | ~10 |
| `false_positive` | **`0` (0%)** | **`0`** | ~10 |
| `insufficient_evidence` | `2` (4%) | `1` | ~10 |
| `out_of_scope` | `1` (2%) | `1` | ~10 |

- **Severities (45 schema-valid / 31 accepted):** `critical`: 16/9, `high`: 17/11, `medium`: 4/4, `low`: 5/5, `unknown`: 3/2 (`0` contradictory disposition/severity pairs).

## 4. MITRE ATT&CK Enterprise v20.1 Validation
- **Invalid, Deprecated, or Revoked IDs:** **`0`** (all predicted technique IDs are active Enterprise v20.1 IDs).
- **Out-of-Allowlist Active IDs:** `13` mentions (`T1021.004`, `T1136.001`, `T1078`, `T1105`, `T1098`, `T1098.004`) — all valid active v20.1 IDs, outside the 32-technique prompt allowlist.
- **Tactic-to-Technique Mismatches:** **`12` rows** (`0, 2, 10, 11, 15, 16, 25, 29, 30, 32, 43, 48`) — either extra tactics not in `kill_chain_phases` or omitted tactics on multi-tactic IDs (e.g., `T1078`).
- **Tactics Missing in Clean Rows (`4` of `15`):** `Defense Impairment`, `Impact`, `Resource Development`, `Stealth`.

## 5. Evidence Grounding & Containment Quality
- **Evidence Indicators:** `138` total, `133` grounded (`96.38%`), `5` ungrounded (`3` schema-valid rows `16, 20, 35`: `"C:\\Users\\Public\\update.exe"`, `"port 22"`, `"EventID: 4624"`, `"LogonType: 10"`). `0` entire-event-copy indicators.
- **Containment Recommendations:** Proportionate, defensive Tier-1 actions observed across inspected rows; `insufficient_evidence` rows appropriately requested correlation/telemetry (`netstat`/`ss`, `EventID 4625`) rather than destructive isolation.

## 6. Log-Source Diversity & Evaluation Leakage
- **Log Sources Mentioned:** `linux` (`11`), `windows` (`11`), `wazuh` (`9`), `suricata` (`6`), `zeek` (`5`), `waf` (`4`), `sigma` (`3`).
- **Evaluation Leakage (`eval_250.jsonl` & `eval_249_blind.jsonl`):** **`0`** exact matches, **`0`** canonical matches, **`0`** near-duplicates (`Jaccard ≥ 0.80`).
