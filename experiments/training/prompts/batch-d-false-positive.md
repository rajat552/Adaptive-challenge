# Phase 3 Batch D — `false_positive` (Erroneous / Unsupported Detections, 350 Rows)

```text
Generate 350 diverse Tier-1 SOC `false_positive` instruction examples: erroneous or noisy detections that are NOT supported by actual malicious or authorized-admin behavior (e.g., WAF SQLi/XSS regex misfire on normal English search text, standard LAN mDNS/NTP traffic, benign Chrome renderer flags, 404 favicon noise, misconfigured keyword rules).

NEVER merge with `benign_positive` (authorized admin/scanner activity); in `false_positive`, the rule itself fired erroneously on benign normal traffic/data.

Each row has `enhanced_prompt` (across Sigma, Zeek, Suricata, WAF, Linux, Windows Security, Wazuh) and `enhanced_completion` (ONLY raw JSON, no markdown fences, exact 7 keys):
- "disposition": "false_positive"
- "severity": "low"
- "mitre_tactic": ["None"]
- "mitre_technique_ids": []
- "evidence_indicators": short, exact case-sensitive verbatim substrings from `enhanced_prompt`
- "recommended_containment": concise rule-tuning/closure recommendation (no destructive host isolation)
- "needs_human_review": false
```
