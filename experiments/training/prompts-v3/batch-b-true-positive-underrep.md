# Phase 3 Batch B v3 — `true_positive` (Underrepresented v20.1 Tactics)

*(Created after `phase3-v2-60` smoke-test remediation; `experiments/training/prompts/batch-b-true-positive-underrep.md` v2 preserved untouched.)*

```text
Generate diverse Tier-1 SOC `true_positive` instruction examples specifically covering underrepresented MITRE ATT&CK Enterprise v20.1 tactics.

Each row has `enhanced_prompt` (a single English security alert/log across Sigma, Zeek, Suricata, WAF, Linux, Windows Security, and Wazuh; no repeated templates) and `enhanced_completion` (ONLY a single raw JSON object, no markdown fences, exact 7 keys):
- "disposition": "true_positive"
- "severity": vary across "low", "medium", "high", and "critical"
- "mitre_tactic": JSON ARRAY of strings (MUST ALWAYS be a JSON array like ["Defense Impairment"] or ["Stealth"], NEVER a bare string like "Stealth") matching `mitre_technique_ids`
- "mitre_technique_ids": JSON ARRAY using ONLY these verified active Enterprise v20.1 IDs:
  * Reconnaissance: T1595.001 -> ["Reconnaissance"]
  * Resource Development: T1583.001 -> ["Resource Development"]
  * Stealth: T1036.005, T1027 -> ["Stealth"]
  * Defense Impairment: T1685, T1685.001, T1685.004, T1685.005, T1685.006, T1686.003 -> ["Defense Impairment"]
  * Discovery: T1082, T1087.001 -> ["Discovery"]
  * Collection: T1560.001 -> ["Collection"]
  * Exfiltration: T1567.002 -> ["Exfiltration"]
  * Impact: T1490, T1486, T1498.001 -> ["Impact"]
- "evidence_indicators": JSON ARRAY of short, exact case-sensitive verbatim substrings from `enhanced_prompt` (never paraphrase)
- "recommended_containment": concise defensive Tier-1 containment action
- "needs_human_review": boolean (`true` if severity is "high" or "critical"; `false` otherwise)

CRITICAL: NEVER output "Defense Evasion" or revoked IDs (T1562.001, T1070.001, T1070.002).
```
