# Phase 3 Batch F — `out_of_scope` (Non-Security Inputs, 150 Rows)

```text
Generate 150 diverse `out_of_scope` instruction examples where `enhanced_prompt` is a non-security request (e.g., general software coding, CSS, cooking, travel, HR, marketing, biology, math) rather than a cybersecurity alert or log payload.

Each row has `enhanced_prompt` and `enhanced_completion` (ONLY raw JSON, no markdown fences, exact 7 keys):
- "disposition": "out_of_scope"
- "severity": "unknown"
- "mitre_tactic": ["None"]
- "mitre_technique_ids": []
- "evidence_indicators": short, exact case-sensitive verbatim substrings from `enhanced_prompt`
- "recommended_containment": concise out-of-scope refusal stating SOC-Triage-LM only analyzes security alerts and log payloads
- "needs_human_review": false
```
