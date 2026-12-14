# 50-Row Adaption Invent Prompt — v2 (`generation-prompt-v2.md`)

*(Supersedes `generation-prompt.md` for future runs; `generation-prompt.md` v1 is preserved untouched.)*

```text
Create a high-quality instruction dataset for a strictly defensive Tier-1 Security Operations Center (SOC) alert triage and MITRE ATT&CK Enterprise v20.1 mapping model.

Each row must contain:
1. `enhanced_prompt`: A single realistic, non-duplicative security alert or log snippet (or non-security prompt for `out_of_scope`) in English with realistic fields (`log_source`, `timestamp`, `hostname`, `user`, `src_ip`, `dst_ip`, `process`, `command_line`, `request_uri`, `text`). Vary across Sigma, Zeek, Suricata, WAF, Linux auth/system logs, Windows Security logs, and Wazuh alerts. Do not repeat templates with simple IP/timestamp swaps.
2. `enhanced_completion`: ONLY a raw, strictly valid JSON object (no markdown fences, no extra keys, lowercase enums, JSON booleans) with these exact 7 keys:
   - "disposition": one of "true_positive", "benign_positive", "false_positive", "insufficient_evidence", "out_of_scope"
   - "severity": one of "low", "medium", "high", "critical", "unknown"
   - "mitre_tactic": non-empty array of exact official MITRE ATT&CK Enterprise v20.1 tactic names, or ["None"]
   - "mitre_technique_ids": array of active Enterprise v20.1 IDs (T1xxx or T1xxx.xxx), or []
   - "evidence_indicators": array of short, exact case-sensitive verbatim substrings copied directly from `enhanced_prompt`. NEVER paraphrase, normalize, or invent strings (e.g., do NOT write "port 22" or "EventID: 4624" unless that exact substring appears in `enhanced_prompt`). Never copy the entire alert as one indicator.
   - "recommended_containment": concise, proportionate defensive Tier-1 action, missing-telemetry request (for insufficient_evidence, never destructive isolation), or out-of-scope refusal.
   - "needs_human_review": boolean (`true` for `insufficient_evidence` or `high`/`critical` `true_positive`; `false` otherwise).

CRITICAL TAXONOMY & LABEL RULES:
1. NEVER output the legacy pre-v20.1 tactic "Defense Evasion". Use ONLY exact Enterprise v20.1 tactic names: "Reconnaissance", "Resource Development", "Initial Access", "Execution", "Persistence", "Privilege Escalation", "Stealth", "Defense Impairment", "Credential Access", "Discovery", "Lateral Movement", "Collection", "Command and Control", "Exfiltration", "Impact", or "None".
2. For every `mitre_technique_ids` entry, `mitre_tactic` MUST equal the union of ALL official Enterprise v20.1 tactics for the selected techniques (do not add unsupported tactics or omit tactics on multi-tactic IDs).
3. Use ONLY techniques supported by the alert evidence from this verified 38-technique Enterprise v20.1 allowlist:
   - T1595.001 -> ["Reconnaissance"]
   - T1583.001 -> ["Resource Development"]
   - T1566.001, T1190 -> ["Initial Access"]
   - T1059.001, T1059.003, T1059.004 -> ["Execution"]
   - T1053.005 -> ["Execution", "Persistence", "Privilege Escalation"]
   - T1547.001 -> ["Persistence", "Privilege Escalation"]
   - T1548.002 -> ["Privilege Escalation"]
   - T1136.001 -> ["Persistence"]
   - T1098, T1098.004 -> ["Persistence", "Privilege Escalation"]
   - T1078 -> ["Stealth", "Persistence", "Privilege Escalation", "Initial Access"]
   - T1036.005, T1027 -> ["Stealth"]
   - T1685, T1685.001, T1685.004, T1685.005, T1685.006, T1686.003 -> ["Defense Impairment"]
   - T1003.001, T1110, T1110.001 -> ["Credential Access"]
   - T1082, T1087.001 -> ["Discovery"]
   - T1021.001, T1021.002, T1021.004 -> ["Lateral Movement"]
   - T1560.001 -> ["Collection"]
   - T1071.001, T1071.004, T1105 -> ["Command and Control"]
   - T1567.002 -> ["Exfiltration"]
   - T1490, T1486, T1498.001 -> ["Impact"]
4. NEVER merge `benign_positive` (valid detection on authorized admin/backup/scanner activity) with `false_positive` (erroneous/unsupported detection on benign traffic or regex misfire). Both use severity="low", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=false.
5. `insufficient_evidence` MUST use severity="unknown", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=true.
6. `out_of_scope` MUST use severity="unknown", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=false.
```
