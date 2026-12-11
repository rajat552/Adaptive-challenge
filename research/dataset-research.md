# Dataset Research & Pipeline Specification — `SOC-Triage-LM`

**Selected Project:** `SOC-Triage-LM` (Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK Mapper)  
**Updated:** December 11, 2026 (Post-Validation Correction)  
**Machine-Readable Schema:** [output-json-schema.json](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/research/output-json-schema.json)  
**Validation Report:** [dataset-validation-report.md](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/research/dataset-validation-report.md)

---

## 1. Verified Public Datasets, Licensing & Limitations

| Dataset | Source URL | License | Verified Actuals | Role & Limitations |
|---|---|---|---|---|
| `alirezaaminzadeh/soc-alert-attack-dataset` | https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset | **Apache-2.0** | 2,500 rows (2,125 train / 375 test); **65 unique templates**; **17 unique MITRE IDs** | Seed source corpus. **~95.6% synthetic** (not production SIEM ground truth). 100% of `test.jsonl` templates overlap `train.jsonl`. |
| `ismailtasdelen/mitre-attack-techniques-qa` | https://huggingface.co/datasets/ismailtasdelen/mitre-attack-techniques-qa | **MIT** | 475 technique/sub-technique IDs | Optional taxonomy Q&A reference. |
| MITRE ATT&CK Enterprise **v20.1** | https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack-20.1.json | **Apache-2.0 / MITRE TOU** | 867 attack-patterns (**706 active**, 15 tactics) | Pinned ground-truth validator (`scripts/validate_mitre_ids.py`). |

---

## 2. Rebuilt Input/Output Data Contract (Mapped from Actual Source Fields)

### 2.1 Input Prompt Mapping
Map actual source fields (`log_source`, `timestamp`, `src_ip`, `dst_ip`, `src_port`, `dst_port`, `protocol`, `hostname`, `user`, `process`, `command_line`, `client_ip`, `request_uri`, `text`, `raw_event`) into a deterministic, human- and model-readable alert block. Only include non-null fields.

### 2.2 Target Field Mapping & Annotation Requirements
Every target JSON object must validate against [output-json-schema.json](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/research/output-json-schema.json):

| Target Field | Source Field / Derivation | Additional Annotation Needed? |
|---|---|---|
| `disposition` | Source corpus contains only malicious-technique alerts (`attack_technique_id` non-empty on 100% of rows) -> **`true_positive`** for source rows. | **Yes:** `benign_positive`, `false_positive`, `insufficient_evidence`, and `out_of_scope` must be created via **Invent a Dataset** / manual edge-case authoring (tagged `data_origin: "invented"`). |
| `severity` | Direct map from verified source `severity` (`low`, `medium`, `high`, `critical`). Use `"unknown"` for `insufficient_evidence` / `out_of_scope`. | None for source rows. |
| `mitre_technique_ids` | Direct map from `attack_technique_id`, validated against **MITRE v20.1** (`scripts/validate_mitre_ids.py`). | **Yes:** Expand beyond the 17 IDs in the source corpus via **Invent a Dataset**. |
| `mitre_tactic` | **Resolved deterministically** from `mitre_technique_ids` via v20.1 STIX `kill_chain_phases` (do NOT rely on source `attack_tactic`, which is missing on 72.4% of rows). Use `["None"]` when `mitre_technique_ids` is `[]`. | None (deterministic lookup). |
| `evidence_indicators` | Extract exact verbatim substrings present in the input prompt (e.g., non-null IPs, `process`, `command_line`, `request_uri`, `ioc_list` items that appear in input). | **Yes:** Source `ioc_list` is empty on 70.0% of rows; extract verbatim substrings programmatically. |
| `recommended_containment` | Map from `recommended_action` for source rows; author/invent for edge cases. | Only for invented/edge-case rows. |
| `needs_human_review` | Deterministic rule (below). | Deterministic rule. |

### 2.3 Deterministic Classification & Escalation Rules
- **`true_positive`:** Alert contains concrete malicious indicators matching >=1 active MITRE ATT&CK v20.1 technique.
- **`benign_positive`:** Alert triggered by legitimate/authorized administrative or scanner activity explicitly evidenced in the log; `mitre_technique_ids = []`, `mitre_tactic = ["None"]`, `needs_human_review = false`.
- **`false_positive`:** Benign/noisy alert with no malicious or authorized-admin security event; `mitre_technique_ids = []`, `mitre_tactic = ["None"]`, `needs_human_review = false`.
- **`insufficient_evidence`:** Key telemetry (command line, process, payload, or destination) is missing, truncated, or contradictory; `severity = "unknown"`, `mitre_technique_ids = []`, `mitre_tactic = ["None"]`, `needs_human_review = true`.
- **`out_of_scope`:** Non-security or off-topic prompt; `severity = "unknown"`, `mitre_technique_ids = []`, `mitre_tactic = ["None"]`, `needs_human_review = false`.
- **`needs_human_review`:** `true` if `disposition == "insufficient_evidence"` OR (`disposition == "true_positive"` and `severity in {"high", "critical"}`); otherwise `false`.

### 2.4 Provenance Separation
Maintain a metadata column `data_origin` (`"source_labelled"` vs `"invented"`) in local staging files (excluded from model prompt/completion) so source-grounded examples and invented examples are never conflated.

---

## 3. Leakage-Safe Split & Dataset Size Plan

1. **Deduplicate Source Corpus:** Collapse the 2,500 source rows into **65 unique underlying alert templates/events**.
2. **Independent Held-Out Benchmark (NEVER uploaded to Adaption):**
   - **15 non-overlapping unique source templates** (expanded/verified with zero template overlap against the 50 training templates; replaces raw `test.jsonl` which had 100% overlap).
   - **~50 separately reviewed edge-case rows** (`benign_positive`, `false_positive`, `insufficient_evidence`, `out_of_scope`, and underrepresented v20.1 tactics).
   - *(Optionally supplemented with ~85–100 offline non-overlapping MITRE-grounded test alerts for a ~150–165 row benchmark.)*
   - **Limitation Disclosure:** Source-derived rows are ~96% synthetic; benchmark results measure structured triage & MITRE v20.1 grounding rather than production SIEM accuracy.
3. **Training Dataset (~2,000–2,400 effective SFT rows):**
   - **50 unique source templates** (deduplicated/cleaned) + **~2,000–2,350 diverse rows** generated via **Invent a Dataset** + **Adaptive Data** (`Blueprint` + `Deduplication`), covering all **15 MITRE v20.1 tactics** (`Stealth`, `Defense Impairment`, etc.) and all 5 dispositions.
   - Exceeds the **1,000-row SFT minimum** for `google/gemma-3-4b-it`.

---

## 4. Ready-to-Use Adaption Prompts (Updated for MITRE v20.1 & `google/gemma-3-4b-it`)

### A. Invent a Dataset Prompt (`datasets.invent`, `estimate=True` first)
```text
Create a high-quality instruction dataset for a specialized cybersecurity AI model whose only primary task is Tier-1 Security Operations Center (SOC) alert triage and MITRE ATT&CK Enterprise v20.1 mapping.

Target users: Tier-1 SOC analysts and automated SOAR triage pipelines.

Each row must contain:
1. A realistic, non-duplicative raw SOC alert or security log snippet (varying across Sysmon, Zeek, Suricata, Wazuh, Windows, Linux, CloudTrail, and WAF formats) with realistic fields (timestamp, log_source, host, user, src_ip, dst_ip, process, command_line, or request_uri).
2. A correct, strictly valid JSON completion matching this exact schema (no markdown fences):
   - disposition: one of "true_positive", "benign_positive", "false_positive", "insufficient_evidence", "out_of_scope"
   - severity: one of "low", "medium", "high", "critical", "unknown"
   - mitre_tactic: array of official MITRE ATT&CK Enterprise v20.1 tactic names (including "Stealth" and "Defense Impairment" where applicable), or ["None"]
   - mitre_technique_ids: array of active MITRE ATT&CK Enterprise v20.1 IDs (T1xxx or T1xxx.xxx), or []
   - evidence_indicators: array of exact verbatim substrings copied from the input alert
   - recommended_containment: concise Tier-1 defensive action, missing-telemetry request, or out-of-scope refusal
   - needs_human_review: boolean (true for critical/high true_positive or insufficient_evidence; false otherwise)

Coverage requirements:
- Cover all 15 MITRE ATT&CK Enterprise v20.1 tactics, especially underrepresented tactics: Reconnaissance, Resource Development, Defense Impairment, Collection, Exfiltration, Impact, Stealth, and Lateral Movement.
- Include realistic benign_positive (authorized IT admin/scanner activity), false_positive, insufficient_evidence (missing/truncated telemetry -> severity "unknown", mitre_technique_ids [], needs_human_review true), and out_of_scope requests.
- Do not repeat templates with only IP/timestamp swaps; vary attack scenarios, log formats, and wording.
```

### B. Blueprint Behaviour Configuration (`brand_controls.blueprint`)
```text
ROLE
You are SOC-Triage-LM, a specialized Tier-1 SOC alert triage and MITRE ATT&CK Enterprise v20.1 mapping model.

PRIMARY OBJECTIVE
Analyze a single security alert or log payload and return ONLY a valid, SOAR-ready JSON object.

OUTPUT CONTRACT
Return ONLY a valid JSON object with exact keys: disposition, severity, mitre_tactic, mitre_technique_ids, evidence_indicators, recommended_containment, needs_human_review.
Allowed disposition values: "true_positive", "benign_positive", "false_positive", "insufficient_evidence", "out_of_scope".
Allowed severity values: "low", "medium", "high", "critical", "unknown".

EVIDENCE AND ACCURACY
- Ground every finding strictly in the provided alert text. Never fabricate IPs, hashes, usernames, or command lines.
- Every item in evidence_indicators must appear verbatim in the input alert.
- Use only active MITRE ATT&CK Enterprise v20.1 technique IDs and tactics (including Stealth and Defense Impairment). Never invent or use deprecated/revoked IDs.
- If telemetry is missing or ambiguous, output disposition "insufficient_evidence", severity "unknown", mitre_technique_ids [], mitre_tactic ["None"], and needs_human_review true.
- For out-of-scope requests, output disposition "out_of_scope", severity "unknown", mitre_technique_ids [], mitre_tactic ["None"], and needs_human_review false.
```

### C. Visualize Inspection Queries
1. *"What is the distribution of `disposition` and `severity` across the dataset?"*
2. *"Which of the 15 MITRE ATT&CK v20.1 tactics are underrepresented?"*
3. *"Are there repeated or near-duplicate alert templates?"*
4. *"Show rows where `disposition` is `insufficient_evidence`, `benign_positive`, or `out_of_scope`."*
5. *"Which completions fail valid JSON parsing or have empty `evidence_indicators`?"*
