# Phase 3 Batch A v3 — `true_positive` (Core SOC Tactics)

*(Created after `phase3-v2-60` smoke-test remediation; `experiments/training/prompts/batch-a-true-positive-core.md` v2 preserved untouched.)*

```text
Generate diverse, realistic Tier-1 SOC `true_positive` instruction examples for `google/gemma-3-4b-it` SFT.

Each row has `enhanced_prompt` (a single English security alert/log across Sigma, Zeek, Suricata, WAF, Linux auth/system, Windows Security, and Wazuh; no repeated templates) and `enhanced_completion` (ONLY a single raw JSON object, no markdown fences, exact 7 keys):
- "disposition": "true_positive"
- "severity": vary realistically across "low", "medium", "high", and "critical"
- "mitre_tactic": JSON ARRAY of strings (MUST ALWAYS be a JSON array like ["Credential Access"], NEVER a bare string like "Credential Access") equal to the exact union of ALL official Enterprise v20.1 tactics for the selected techniques
- "mitre_technique_ids": JSON ARRAY of active Enterprise v20.1 IDs supported by the alert evidence:
  * Initial Access: T1566.001, T1190 -> ["Initial Access"]
  * Execution: T1059.001, T1059.003, T1059.004 -> ["Execution"]
  * Scheduled Task: T1053.005 -> ["Execution", "Persistence", "Privilege Escalation"]
  * Registry Run Keys: T1547.001 -> ["Persistence", "Privilege Escalation"]
  * Local Account: T1136.001 -> ["Persistence"]
  * Account Manipulation: T1098, T1098.004 -> ["Persistence", "Privilege Escalation"]
  * Bypass UAC: T1548.002 -> ["Privilege Escalation"]
  * Credential Access: T1003.001, T1110, T1110.001 -> ["Credential Access"]
  * Lateral Movement: T1021.001, T1021.002, T1021.004 -> ["Lateral Movement"]
  * Command and Control: T1071.001, T1071.004, T1105 -> ["Command and Control"]
  * Valid Accounts: T1078 -> ["Stealth", "Persistence", "Privilege Escalation", "Initial Access"]
- "evidence_indicators": JSON ARRAY of short, exact case-sensitive verbatim substrings from `enhanced_prompt` (never paraphrase, never copy the entire alert)
- "recommended_containment": concise, proportionate defensive Tier-1 containment action
- "needs_human_review": boolean (`true` if severity is "high" or "critical"; `false` if "low" or "medium")

CRITICAL: NEVER output "Defense Evasion" or revoked IDs (T1562.001, T1070.001, T1070.002). Defensive triage only.
```
