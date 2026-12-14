# Phase 3 Batch A v3 — `true_positive` (Core SOC Tactics)

*(V2 preserved untouched at `experiments/training/prompts/batch-a-true-positive-core.md`.)*

```text
Generate diverse, realistic Tier-1 SOC `true_positive` instruction examples for `google/gemma-3-4b-it` SFT.

Each row must contain:
- `enhanced_prompt`: a single English security alert/log across Sigma, Zeek, Suricata, WAF, Linux auth/system, Windows Security, and Wazuh (no repeated templates).
- `enhanced_completion`: ONLY a single raw JSON object (no markdown fences, no prose outside JSON, no nested wrapper keys like "enhanced_completion", exact 7 keys):
  1. "disposition": "true_positive"
  2. "severity": vary realistically across "low", "medium", "high", and "critical"
  3. "mitre_tactic": JSON ARRAY of strings (e.g. ["Credential Access"] for 1 tactic, or ["Execution", "Persistence", "Privilege Escalation"] for multiple tactics). NEVER emit a bare string like "Credential Access" or null. Must equal the exact union of ALL official Enterprise v20.1 tactics for the selected techniques.
  4. "mitre_technique_ids": JSON ARRAY of active Enterprise v20.1 IDs supported by the alert evidence:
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
  5. "evidence_indicators": JSON ARRAY of short, exact case-sensitive verbatim substrings copied directly from `enhanced_prompt` (never invent IPs, users, hosts, ports, or paraphrase; never copy the entire alert).
  6. "recommended_containment": concise, proportionate defensive Tier-1 containment action.
  7. "needs_human_review": JSON boolean (`true` if severity is "high" or "critical"; `false` if "low" or "medium").

CRITICAL: NEVER output the obsolete tactic "Defense Evasion" or revoked IDs (T1562.001, T1070.001, T1070.002). Defensive triage only.
```
