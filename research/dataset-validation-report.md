# Dataset Validation Report — `alirezaaminzadeh/soc-alert-attack-dataset`

**Validation Date:** December 11, 2026  
**Dataset Source:** `https://huggingface.co/datasets/alirezaaminzadeh/soc-alert-attack-dataset` (Apache-2.0)  
**Validation Scripts:** [validate_dataset.py](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/scripts/validate_dataset.py), [validate_mitre_ids.py](file:///c:/Users/LENOVO/OneDrive/Desktop/Adaptive%20challenge/scripts/validate_mitre_ids.py)  
**Pinned Taxonomy:** MITRE ATT&CK® Enterprise **v20.1** (`enterprise-attack-20.1.json`)

---

## 1. Record Counts & Parse Integrity

| File | Actual Records | JSONL Parse Errors | Manifest Claim | README Claim |
|---|---:|---:|---:|---:|
| `train.jsonl` | **2,125** | **0** | 2,125 | 85% of 2,500 |
| `test.jsonl` | **375** | **0** | 375 | 15% of 2,500 |
| **Total** | **2,500** | **0** | **2,500** | **2,500** |

### Manifest vs. README Reconciliation
- **`manifest.json`:** `{"total": 2500, "train": 2125, "test": 375, "sources": {"manual": 99, "synthetic": 2390, "samples": 99}}`
  - **Discrepancy 1:** `99 + 2390 + 99 = 2,588` (exceeds `total: 2500` by 88 because `samples: 99` double-counts or overlaps `manual: 99`).
- **`README.md` Sources Table:** Lists approximate counts `800 + 600 + 700 + 680 + 120 = 2,900`, which does not sum to `2,500`.
- **Actual `source` field in `train.jsonl` + `test.jsonl` (2,500 rows):**
  - Synthetic variants (`synthetic`: 690, `sigmahq_synthetic`: 510, `zeek_synthetic`: 348, `suricata_synthetic`: 265, `waf_synthetic`: 236, `linux_synthetic`: 170, `wazuh_synthetic`: 89, `windows_synthetic`: 82) = **2,390 rows (95.6%)**.
  - Non-synthetic / manual (`manual_variant`: 99, `waf`: 2, `suricata`: 2, `linux`: 2, `wazuh`: 2, `windows`: 2, `zeek`: 1) = **110 rows (4.4%)**.
  - **Important Disclosure:** Per the dataset card, this corpus is **~96% synthetic** and is **not** production SIEM ground truth.

---

## 2. Schema & Missing-Field Audit (20 Columns)

Every record in `train.jsonl` (2,125) and `test.jsonl` (375) shares the following 20-column schema (plus optional WAF-specific `client_ip` / `request_uri` instead of `normalized_event`):

| Column | Type(s) | Missing / Empty (Train / 2,125) | Missing / Empty (Test / 375) | Notes |
|---|---|---:|---:|---|
| `event_id` | `str` | 0 | 0 | **5 duplicate `event_id`s in train**; 0 in test; 0 overlap. |
| `timestamp` | `str` | 0 | 0 | Present on all rows. |
| `log_source` | `str` | 0 | 0 | `sigma` (626), `zeek` (454), `suricata` (364), `waf` (362), `linux` (290), `wazuh` (211), `windows` (193). |
| `raw_event` | `dict` | 0 | 0 | Only **65** unique dicts in train, **62** in test. |
| `normalized_event` | `dict` | 205 | 31 | Missing on WAF rows (`client_ip`/`request_uri` used instead). |
| `text` | `str` | 0 | 0 | Only **65** unique strings in train, **62** in test. |
| `attack_technique_id` | `list` | 0 | 0 | Always populated; **17 unique valid IDs** total. |
| `attack_tactic` | `list` | **1,546** | **264** | Missing/empty on **72.4%** of rows (must be resolved from v20.1 STIX). |
| `severity` | `str` | 0 | 0 | `high` (1,244), `medium` (545), `critical` (499), `low` (212). |
| `confidence` | `float` | 0 | 0 | Present on all rows. |
| `analyst_rationale` | `str` | 0 | 0 | Present on all rows. |
| `recommended_action` | `str` | 0 | 0 | Present on all rows. |
| `ioc_list` | `list` | **1,494** | **256** | Empty on **70.0%** of rows (must extract verbatim from input). |
| `src_ip`, `dst_ip`, `src_port`, `dst_port`, `protocol`, `hostname`, `user`, `process`, `command_line` | `str`/`int`/`NoneType` | Varies (504–1,560) | Varies (88–276) | Sparse depending on `log_source`. |
| `client_ip`, `request_uri` | `str` | 1,920 | 344 | Populated only on WAF rows (205 train, 31 test). |

---

## 3. Critical Duplicate & Train/Test Leakage Finding

| Metric | Train (2,125) | Test (375) | Train ↔ Test Overlap |
|---|---:|---:|---:|
| Duplicate `event_id` | **5** | **0** | **0** |
| Exact `text` duplicates within split | **2,060** | **313** | — |
| Unique `text` strings | **65** | **62** | **62 (100% of test)** |
| Unique `raw_event` dicts | **65** | **62** | **62 (100% of test)** |
| Normalized template overlap in test | — | — | **375 / 375 (100%)** |

**Key Implication:**
- The entire 2,500-row dataset is built by repeating **65 unique underlying alert templates/events** with synthetic variations in `event_id`/`timestamp`.
- **100% of `test.jsonl` (all 62 unique `raw_event`s / `text`s) appears verbatim in `train.jsonl`.**
- Evaluating on the raw `test.jsonl` after training on `train.jsonl` would measure **memorization, not generalization**.

---

## 4. MITRE ATT&CK Enterprise v20.1 Validation Results

- **STIX Bundle Summary (`enterprise-attack-20.1.json`):** `867` total `attack-pattern` objects (`706` active: `227` techniques, `479` sub-techniques; `12` deprecated; `149` revoked).
- **Dataset Technique IDs:**
  - Rows missing `attack_technique_id`: **0**
  - Total technique mentions: **3,193**
  - Unique valid IDs in v20.1: **17**
  - Invalid / deprecated / revoked IDs: **0**
- **Resolved v20.1 Tactics Coverage (9 of 15 Enterprise v20.1 tactics represented):**
  - `Initial Access` (948), `Credential Access` (843), `Privilege Escalation` (603), `Command and Control` (572), `Stealth` (397), `Persistence` (397), `Lateral Movement` (294), `Discovery` (212), `Execution` (118).
  - **6 tactics have 0 rows:** `Reconnaissance`, `Resource Development`, `Defense Impairment`, `Collection`, `Exfiltration`, `Impact`.

---

## 5. Remediation Plan for `SOC-Triage-LM`

1. **Deduplicate Source Corpus:** Collapse `train.jsonl` + `test.jsonl` to the **65 unique alert templates/events**, and partition them strictly (e.g., **50 unique source templates for training**, **15 held out** with 0% overlap).
2. **Generate Diverse Non-Synthetic-Template Training Data via Adaption:** Use **Invent a Dataset** + **Adaptive Data** (`Blueprint` + `Deduplication`) to create **~2,000–2,400 genuinely distinct alerts** covering all **15 MITRE v20.1 tactics**, `benign_positive`, `false_positive`, `insufficient_evidence`, and `out_of_scope`.
3. **Build a Leakage-Safe Independent Benchmark:** Combine the **15 non-overlapping source templates** + **~50 separately reviewed edge-case rows** + **~100–135 non-overlapping MITRE-grounded alerts** (total ~165–200 rows) kept **completely offline** from Adaption.
