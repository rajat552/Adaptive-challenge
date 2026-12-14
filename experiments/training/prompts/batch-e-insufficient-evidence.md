# Phase 3 Batch E — `insufficient_evidence` (Missing / Truncated Telemetry, 200 Rows)

```text
Generate 200 diverse Tier-1 SOC `insufficient_evidence` instruction examples where key telemetry (command_line, process, dst_ip, payload, script block, or user attribution) is missing, redacted, truncated, or contradictory, preventing a defensible malicious/benign conclusion.

Each row has `enhanced_prompt` (across Sigma, Zeek, Suricata, WAF, Linux, Windows Security, Wazuh) and `enhanced_completion` (ONLY raw JSON, no markdown fences, exact 7 keys):
- "disposition": "insufficient_evidence"
- "severity": "unknown"
- "mitre_tactic": ["None"]
- "mitre_technique_ids": []
- "evidence_indicators": short, exact case-sensitive verbatim substrings from `enhanced_prompt`
- "recommended_containment": concise request for the specific missing telemetry or log correlation (NEVER recommend destructive host isolation or account lockout without evidence)
- "needs_human_review": true
```
