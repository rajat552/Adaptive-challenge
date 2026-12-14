# 50-Row Adaption Invent Prompt (`invent-50`)

```text
Create a high-quality instruction dataset of 50 diverse examples for a strictly defensive Tier-1 Security Operations Center (SOC) alert triage and MITRE ATT&CK Enterprise v20.1 mapping model.

Each row must contain:
1. `enhanced_prompt`: A single realistic, non-duplicative security alert or log snippet (or non-security prompt for `out_of_scope`) formatted with realistic fields (log_source, timestamp, hostname, user, src_ip, dst_ip, process, command_line, request_uri, text). Cover diverse SOC sources: Sigma, Zeek, Suricata, WAF, Linux auth/system logs, Windows Security logs, and Wazuh alerts.
2. `enhanced_completion`: ONLY a raw, strictly valid JSON object (no markdown fences, no extra keys, lowercase enums, JSON booleans) with these exact 7 keys:
   - "disposition": one of "true_positive", "benign_positive", "false_positive", "insufficient_evidence", "out_of_scope"
   - "severity": one of "low", "medium", "high", "critical", "unknown"
   - "mitre_tactic": non-empty array of official MITRE ATT&CK Enterprise v20.1 tactic names, or ["None"]
   - "mitre_technique_ids": array of active Enterprise v20.1 IDs (T1xxx or T1xxx.xxx), or []
   - "evidence_indicators": array of short, exact verbatim substrings copied from the input alert (never copy the entire event; never fabricate IPs, users, hostnames, or processes)
   - "recommended_containment": concise defensive Tier-1 action, missing-telemetry request, or out-of-scope refusal
   - "needs_human_review": boolean (true for insufficient_evidence or high/critical true_positive; false otherwise)

Target balanced distribution (~10 examples per disposition):
- ~10 `true_positive`: Evidence supports malicious activity across multiple severities (low, medium, high, critical), multi-step/ambiguous events, brute-force/credential access, suspicious authentication, and underrepresented tactics (Reconnaissance, Resource Development, Defense Impairment, Collection, Exfiltration, Impact, Stealth). Use ONLY these verified active MITRE ATT&CK Enterprise v20.1 technique IDs and their exact tactics:
  * Reconnaissance: T1595.001
  * Resource Development: T1583.001
  * Initial Access: T1566.001, T1190
  * Execution: T1059.001, T1059.003, T1059.004, T1053.005
  * Persistence: T1053.005, T1547.001
  * Privilege Escalation: T1053.005, T1547.001, T1548.002
  * Stealth: T1036.005, T1027
  * Defense Impairment: T1685, T1685.001, T1685.004, T1685.005, T1685.006, T1686.003
  * Credential Access: T1003.001, T1110, T1110.001
  * Discovery: T1082, T1087.001
  * Lateral Movement: T1021.001, T1021.002
  * Collection: T1560.001
  * Command and Control: T1071.001, T1071.004
  * Exfiltration: T1567.002
  * Impact: T1490, T1486, T1498.001
- ~10 `benign_positive`: Valid detection fired on legitimate/authorized admin, backup, patch, or scanner activity. Set severity="low", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=false.
- ~10 `false_positive`: Erroneous detection not supported by actual observed behavior (e.g., WAF regex misfire on benign text, standard mDNS/NTP). Never merge with benign_positive. Set severity="low", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=false.
- ~10 `insufficient_evidence`: Missing, truncated, or contradictory telemetry preventing a defensible conclusion. Set severity="unknown", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=true.
- ~10 `out_of_scope`: Non-security prompts (coding, cooking, HR, travel). Set severity="unknown", mitre_technique_ids=[], mitre_tactic=["None"], needs_human_review=false.

Do not repeat templates with simple IP/timestamp swaps; vary scenarios, hosts, and wording. Defensive triage only; no offensive exploitation instructions.
```
