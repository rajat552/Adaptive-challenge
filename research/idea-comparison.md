# Project Idea Research & Comparison Matrix

**Research Date:** December 11, 2026  
**Constraint Context:** Individual participation; 6 days remaining (deadline **Dec 17, 2026, 11:59 PM**); ~1,000–1,250 Adaption credits; mandatory open-weight release on **Hugging Face & Kaggle**; judging emphasizes **measurable improvement over baseline** and **use of Adaptive Data, Visualize, and AutoScientist**.

---

## 1. Six Researched Custom-Model Candidates

### Idea 1: `SOC-Triage-LM` — Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK Mapper
- **Real-World Problem:** Security Operations Centers (SOCs) suffer from severe Tier-1 alert fatigue. Small, fast, locally deployable open models (<10B) frequently hallucinate non-existent MITRE ATT&CK technique IDs (e.g., `T1059.099`), misclassify benign vs. malicious events, and break strict SOAR JSON schemas.
- **Intended Behaviour:** Given a raw security alert / log snippet, output a strict, SOAR-ready JSON object with `disposition` (`true_positive | benign_positive | false_positive | insufficient_evidence`), `severity` (`low | medium | high | critical`), grounded `mitre_tactic` & `mitre_technique_ids`, `evidence_indicators` (exact quotes from input), `recommended_containment`, and `needs_human_review`.
- **Public Datasets & Licenses:**
  - `alirezaaminzadeh/soc-alert-attack-dataset` (2,500 rows, **Apache-2.0**)
  - `ismailtasdelen/mitre-attack-techniques-qa` (475 technique/sub-technique IDs across 16 tactics, **MIT**)
  - `AYI-NEDJIMI/mitre-attack-en` (**Apache-2.0**)
- **Invent a Dataset & Forge Suitability:** High for **Invent a Dataset** (synthesizing missing `insufficient_evidence`, contradictory-log, and out-of-scope edge cases). Forge not required (structured HF import + Blueprint).
- **Training Method & Base Model:** **SFT + LoRA** (`1,000` min rows; target ~2,400–2,500 effective rows). Ideal base models: `Qwen/Qwen3.5-4B` (supports reasoning + warm start, 131k ctx) or `google/gemma-3-4b-it` (4B, 131k ctx, Apache/Gemma open release).
- **Quantitative Metrics & Baseline:**
  1. JSON Schema Validity Rate (%)
  2. MITRE ATT&CK Technique ID Micro-F1 & **Hallucinated-ID Rate (%)** (verified against official MITRE ATT&CK Enterprise IDs)
  3. Disposition & Severity Macro-F1
  4. Evidence Grounding Rate (% of cited indicators verbatim in input)
- **Measurable Improvement Potential:** **Very High.** Base 3B–4B models routinely score low on strict JSON + valid MITRE IDs without fine-tuning; SFT on 2,400 curated rows yields large, undeniable gains.
- **Technical Risks:** Class imbalance across the 16 MITRE tactics (mitigated directly using **Visualize** + targeted **Invent/Expand**).

---

### Idea 2: `ClauseGuard-LM` — Commercial Contract Clause Risk Auditor
- **Real-World Problem:** Legal/procurement teams need rapid first-pass risk flagging on commercial contracts (uncapped liability, unilateral termination, broad IP assignment, auto-renewal traps).
- **Intended Behaviour:** Given a contract clause, output JSON with `clause_category`, `risk_level`, `risk_rationale` (grounded in clause text), `redline_suggestion`, and `needs_legal_counsel`.
- **Public Datasets & Licenses:** `theatticusproject/cuad` / `cuad-qa` (511 commercial contracts, **CC-BY-4.0**).
- **Invent / Forge Suitability:** High for **Forge** (PDF/DOCX ingestion) + **Invent a Dataset** for redline suggestions.
- **Training Method & Base Model:** **SFT + LoRA** on `google/gemma-3-4b-it` or `mistralai/Mistral-7B-Instruct-v0.2`.
- **Quantitative Metrics:** Clause-category Macro-F1, Risk-level weighted F1, JSON validity, hallucinated-citation rate.
- **Technical Risks:** CUAD has only 511 base contracts (requires careful clause-level chunking or Forge extraction, which consumes extra preprocessing credits); risk levels require building a consistent rubric from scratch.

---

### Idea 3: `VulnTriage-LM` — Code Security Vulnerability & CWE Triage Assistant
- **Real-World Problem:** Static analysis scanners flood developers with noisy findings. Small local models struggle to map vulnerable functions/diffs to exact CWE IDs and produce minimal safe fixes without breaking code syntax.
- **Intended Behaviour:** Given a code snippet/diff and language, output JSON with `is_vulnerable`, `cwe_id` (restricted to Top-25 CWEs + `N/A`), `severity`, `vulnerable_lines`, and `minimal_patch_guidance`.
- **Public Datasets & Licenses:** `hitoshura25/cvefixes` (12,987 rows, **Apache-2.0**), `starsofchance/CVEfixes_v1.0.8` (**CC-BY-4.0**).
- **Invent / Forge Suitability:** Low for Forge; **Adaptive Data** Blueprint + `reasoning_traces` works well to enforce Top-25 CWE taxonomy and non-vulnerable negative controls.
- **Training Method & Base Model:** **SFT + LoRA** on `Qwen/Qwen3.5-4B` or `Qwen/Qwen3.5-9B`.
- **Quantitative Metrics:** Binary vulnerability F1, Top-25 CWE Macro-F1, JSON validity, false-positive rate on patched code.
- **Technical Risks:** Long-tail CWE distribution (hundreds of rare CWEs) and long multi-function code context can increase token/credit usage.

---

### Idea 4: `FinExtract-LM` — Financial Contract & SEC Filing Structured Extractor
- **Real-World Problem:** Analysts extracting financial covenants, obligations, and numerical KPIs from SEC filings face high hallucination risk in small LLMs.
- **Intended Behaviour:** Given an SEC filing excerpt + extraction query, output strict JSON with extracted fields, exact verbatim source spans, numerical values, and `abstain_reason` if not present.
- **Public Datasets & Licenses:** `TheTokenFactory/sec-contracts-financial-extraction-instructions` (~23,000 rows, **CC-BY-4.0**), `TheFinAI/en-finqa` (8,281 rows, **CC-BY-4.0 / MIT**). *(Note: `financial_phrasebank` is `CC-BY-NC-SA-3.0` and excluded due to non-commercial restriction.)*
- **Training Method & Base Model:** **SFT + LoRA** on `Qwen/Qwen3.5-4B` or `meta-llama/Llama-3.2-3B-Instruct`.
- **Quantitative Metrics:** Field-level Exact Match / F1, numerical accuracy, abstention precision, JSON validity.
- **Technical Risks:** SEC excerpts are token-dense (higher credit burn during Adaptive Data & AutoScientist); numerical calculation errors require careful prompt/reasoning design.

---

### Idea 5: `BioEvidence-LM` — Biomedical Abstract QA with Calibrated Abstention
- **Real-World Problem:** General-purpose small LLMs overconfidently answer `yes` or `no` to clinical/biomedical questions even when the abstract evidence is inconclusive (`maybe`).
- **Intended Behaviour:** Given a biomedical question and PubMed abstract context, output JSON with `verdict` (`yes | no | maybe`), `supporting_sentences`, `limitations`, and `confidence`.
- **Public Datasets & Licenses:** `bigbio/pubmed_qa` (PQA-L ~1,000 labeled, PQA-A ~211,300 artificial, **MIT**).
- **Training Method & Base Model:** **SFT + LoRA** on `google/gemma-3-4b-it` or `Qwen/Qwen3.5-4B`.
- **Quantitative Metrics:** 3-class Macro-F1 (`yes/no/maybe`), `maybe` recall (abstention quality), JSON validity.
- **Technical Risks:** Expert-labeled `PQA-L` has only ~1,000 rows total—holding out 200 rows leaves ~800 labeled rows, requiring mixing with `PQA-A` (noisier) or synthetic expansion; medical domain requires strict disclaimer/safety framing.

---

### Idea 6: `SupportTriage-Multi-LM` — Multilingual Enterprise Support Triage & Policy Router
- **Real-World Problem:** Global support teams need consistent intent classification, urgency routing, and policy-grounded draft replies across English and regional languages (e.g., Spanish, Hindi).
- **Intended Behaviour:** Given a customer ticket, output JSON with `intent`, `urgency`, `language`, `escalate_to_human`, and `draft_reply`.
- **Public Datasets & Licenses:** `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (~26,900 rows, **CDLA-Sharing-1.0**), `PolyAI/banking77` (13,083 rows, **CC-BY-4.0**), plus Adaption **Expand (`translate` / `localize`)**.
- **Training Method & Base Model:** **SFT + LoRA** on `Qwen/Qwen3.5-4B` or `google/gemma-3-4b-it`.
- **Quantitative Metrics:** Intent Macro-F1, escalation F1, cross-lingual consistency, JSON validity.
- **Technical Risks:** Base instruction models already perform fairly well on generic English customer support, so demonstrating a large, compelling baseline-vs-adapted delta is harder than in specialized domains like SOC/CWE/Legal.

---

## 2. Comparison Matrix (Scored 1 = Weak to 5 = Strong)

| Criterion | 1. `SOC-Triage-LM` (Cyber/SOC) | 2. `ClauseGuard-LM` (Legal) | 3. `VulnTriage-LM` (Code Sec) | 4. `FinExtract-LM` (FinTech) | 5. `BioEvidence-LM` (BioMed) | 6. `SupportTriage-Multi` (Multilingual) |
|---|---|---|---|---|---|---|
| **Originality** | 5 | 4 | 4 | 4 | 3 | 3 |
| **Problem Significance** | 5 | 5 | 5 | 4 | 4 | 4 |
| **Dataset Availability** | 5 | 3 | 5 | 5 | 3 | 5 |
| **Dataset Quality Potential** | 5 | 4 | 4 | 4 | 3 | 4 |
| **Training Feasibility (Credits/Time)** | 5 | 4 | 4 | 3 | 4 | 4 |
| **Adaption Platform Suitability** | 5 | 5 | 4 | 4 | 4 | 5 |
| **Baseline Measurability** | 5 | 4 | 5 | 4 | 5 | 4 |
| **Evaluation Difficulty (5 = Easy/Objective)** | 5 | 3 | 4 | 4 | 5 | 4 |
| **Open-Weight Release Feasibility** | 5 | 5 | 5 | 5 | 4 | 5 |
| **Completion Feasibility by Dec 17** | 5 | 4 | 4 | 3 | 4 | 4 |
| **TOTAL SCORE (/50)** | **50 / 50** | **41 / 50** | **44 / 50** | **40 / 50** | **39 / 50** | **42 / 50** |

---

## 3. Final Selection & Backups

### Primary Recommendation: **Idea 1 — `SOC-Triage-LM` (Autonomous Tier-1 SOC Alert Triage & MITRE ATT&CK Mapper)**
**Why it wins on judging criteria & feasibility:**
1. **Undeniable Baseline-to-Adapted Delta:** Small open models (<10B) struggle with exact MITRE ATT&CK technique IDs (often hallucinating invalid `T1xxx` codes), calibrating `insufficient_evidence` abstentions, and adhering to strict SOAR JSON schemas.
2. **100% Objective, Reproducible Evaluation:** Every metric (JSON validity, MITRE ID Micro-F1, Hallucinated-ID Rate against official MITRE Enterprise taxonomy, Disposition Macro-F1, Verbatim Evidence Grounding) can be scored automatically and deterministically via a Python evaluation script—zero subjective hand-waving.
3. **Clean Licensing & Right-Sized Data:** `alirezaaminzadeh/soc-alert-attack-dataset` (2,500 rows, Apache-2.0) + `ismailtasdelen/mitre-attack-techniques-qa` (475 techniques, MIT) fit the 1,000-row SFT minimum and 1,000–1,250 credit budget cleanly without heavy document-OCR overhead.
4. **End-to-End Adaption Showcase:** Naturally uses **Adaptive Data** (HF import + Blueprint + Deduplication + Reasoning Traces), **Visualize** (tactic/severity imbalance discovery & gap remediation), **Invent a Dataset** (synthesizing `insufficient_evidence` & out-of-scope edge cases), and **AutoScientist** (SFT + LoRA on `<10B` model).

### Backup #1: **Idea 3 — `VulnTriage-LM` (Code Vulnerability & Top-25 CWE Triage)**
- Strongest alternative if you prefer developer/AppSec tooling; backed by `hitoshura25/cvefixes` (12,987 rows, Apache-2.0) with objective CWE classification metrics.

### Backup #2: **Idea 6 — `SupportTriage-Multi-LM` (Multilingual Support Triage)** or **Idea 2 — `ClauseGuard-LM`**
- `SupportTriage-Multi-LM` showcases Adaption's 242-language `Expand` feature cleanly; `ClauseGuard-LM` aligns directly with HackCulture's example direction using `CUAD` (CC-BY-4.0).
