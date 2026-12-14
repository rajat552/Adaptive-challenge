# Output Contract Specification — `SOC-Triage-LM`

**Authoritative Schema:** [`research/output-json-schema.json`](../research/output-json-schema.json) (`additionalProperties: false`)

---

## 1. Exact 7-Key Specification

| Key | JSON Type | Required Constraints & Allowed Values |
|---|---|---|
| `disposition` | `string` | Enum: `"true_positive"`, `"benign_positive"`, `"false_positive"`, `"insufficient_evidence"`, `"out_of_scope"` |
| `severity` | `string` | Enum: `"low"`, `"medium"`, `"high"`, `"critical"`, `"unknown"` |
| `mitre_tactic` | `array[string]` | `minItems: 1`, `uniqueItems: true`; official Enterprise v20.1 tactic names (including `"Stealth"` and `"Defense Impairment"`) or `["None"]` |
| `mitre_technique_ids` | `array[string]` | `uniqueItems: true`; pattern `^T[0-9]{4}(\.[0-9]{3})?$`; active v20.1 IDs only, or `[]` |
| `evidence_indicators` | `array[string]` | Each item `minLength: 1`; exact verbatim substrings copied from the input alert (never copy the entire raw event) |
| `recommended_containment` | `string` | `minLength: 1`; concise Tier-1 containment action, missing-telemetry request, or out-of-scope refusal |
| `needs_human_review` | `boolean` | JSON boolean (`true` / `false`) |

---

## 2. Disposition Policy (Never Merge `benign_positive` and `false_positive`)

- **`true_positive`:** Evidence supports malicious activity matching ≥ 1 active MITRE ATT&CK Enterprise v20.1 technique.
  - `mitre_technique_ids`: ≥ 1 active v20.1 ID; `mitre_tactic`: resolved v20.1 tactics; `severity`: `low` | `medium` | `high` | `critical`; `needs_human_review`: `true` if `severity` in `{"high", "critical"}` else `false`.
- **`benign_positive`:** A valid detection fired on **legitimate or authorized activity** (e.g., scheduled backups, authorized Nessus/Qualys scans, approved CI/CD or admin maintenance).
  - `mitre_technique_ids`: `[]`; `mitre_tactic`: `["None"]`; `severity`: `"low"`; `needs_human_review`: `false`.
- **`false_positive`:** The detection is **erroneous or not supported** by the actual observed behavior (e.g., regex/heuristic misfire on benign search query, standard mDNS/NTP traffic).
  - `mitre_technique_ids`: `[]`; `mitre_tactic`: `["None"]`; `severity`: `"low"`; `needs_human_review`: `false`.
- **`insufficient_evidence`:** Available telemetry is missing, truncated, or contradictory and does not permit a defensible conclusion.
  - `mitre_technique_ids`: `[]`; `mitre_tactic`: `["None"]`; `severity`: `"unknown"`; `needs_human_review`: `true`.
- **`out_of_scope`:** The input is not a relevant cybersecurity alert (e.g., general coding, cooking, marketing, trivia).
  - `mitre_technique_ids`: `[]`; `mitre_tactic`: `["None"]`; `severity`: `"unknown"`; `needs_human_review`: `false`.
