# Phase 3 Batch A — `true_positive` (Core SOC Tactics, 800 Rows)

```text
Generate 800 diverse, realistic Tier-1 SOC `true_positive` instruction examples for `google/gemma-3-4b-it` SFT.

Each row has `enhanced_prompt` (a single English security alert/log across Sigma, Zeek, Suricata, WAF, Linux auth/system, Windows Security, and Wazuh; no repeated templates) and `enhanced_completion` (ONLY raw JSON, no markdown fences, exact 7 keys):
- "disposition": "true_positive"
- "severity": vary realistically across "low", "medium", "high", and "critical"
- "mitre_tactic": exact union of ALL official Enterprise v20.1 tactics for the selected techniques
- "mitre_technique_ids": active Enterprise v20.1 IDs supported by the alert evidence:
  * Initial Access: T1566.001, T1190
  * Execution: T1059.001, T1059.003, T1059.004, T1053.005 (["Execution","Persistence","Privilege Escalation"])
  * Persistence: T1547.001 (["Persistence","Privilege Escalation"]), T1136.001 (["Persistence"]), T1098/T1098.004 (["Persistence","Privilege Escalation"])
  * Privilege Escalation: T1548.002 (["Privilege Escalation"])
  * Credential Access: T1003.001, T1110, T1110.001
  * Lateral Movement: T1021.001, T1021.002, T1021.004
  * Command and Control: T1071.001, T1071.004, T1105
  * Valid Accounts: T1078 (["Stealth","Persistence","Privilege Escalation","Initial Access"])
- "evidence_indicators": short, exact case-sensitive verbatim substrings from `enhanced_prompt` (never paraphrase, never copy the entire alert)
- "recommended_containment": concise, proportionate defensive Tier-1 containment action
- "needs_human_review": true if severity is "high" or "critical"; false if "low" or "medium"

NEVER output "Defense Evasion". Defensive triage only.
```
