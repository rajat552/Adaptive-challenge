# Phase 3 Batch C — `benign_positive` (Authorized Activity, 300 Rows)

```text
Generate 300 diverse Tier-1 SOC `benign_positive` instruction examples: valid security detections that fired on legitimate, authorized administrative, maintenance, backup, CI/CD, or registered vulnerability-scanner activity.

NEVER generate erroneous/unsupported detections (`false_positive`); every `benign_positive` alert must have clear evidence of authorized activity (e.g., approved change ticket, registered Nessus/Qualys scanner, scheduled pg_dump/SCCM/Ansible job).

Each row has `enhanced_prompt` (across Sigma, Zeek, Suricata, WAF, Linux, Windows Security, Wazuh) and `enhanced_completion` (ONLY raw JSON, no markdown fences, exact 7 keys):
- "disposition": "benign_positive"
- "severity": "low"
- "mitre_tactic": ["None"]
- "mitre_technique_ids": []
- "evidence_indicators": short, exact case-sensitive verbatim substrings from `enhanced_prompt`
- "recommended_containment": concise verification/closure action referencing the authorized activity
- "needs_human_review": false
```
