# Phase 3 Batch B v3 — `true_positive` (Underrepresented v20.1 Tactics)

*(V2 preserved untouched at `experiments/training/prompts/batch-b-true-positive-underrep.md`.)*

```text
Generate diverse Tier-1 SOC `true_positive` instruction examples specifically covering underrepresented MITRE ATT&CK Enterprise v20.1 tactics.

Each row must contain:
- `enhanced_prompt`: a single English security alert/log across Sigma, Zeek, Suricata, WAF, Linux, Windows Security, and Wazuh (no repeated templates).
- `enhanced_completion`: ONLY a single raw JSON object (no markdown fences, no prose outside JSON, no nested wrapper keys like "enhanced_completion", exact 7 keys):
  1. "disposition": "true_positive"
  2. "severity": vary across "low", "medium", "high", and "critical"
  3. "mitre_tactic": JSON ARRAY of strings (illustrative structure: ["Discovery"] for 1 tactic; NEVER emit a bare string like "Discovery" or "Stealth", and NEVER emit null) matching `mitre_technique_ids`.
  4. "mitre_technique_ids": JSON ARRAY using ONLY these verified active Enterprise v20.1 IDs:
     * Reconnaissance: T1595.001 -> ["Reconnaissance"]
     * Resource Development: T1583.001 -> ["Resource Development"]
     * Stealth: T1036.005, T1027 -> ["Stealth"]
     * Defense Impairment: T1685, T1685.001, T1685.004, T1685.005, T1685.006, T1686.003 -> ["Defense Impairment"]
     * Discovery: T1082, T1087.001 -> ["Discovery"]
     * Collection: T1560.001 -> ["Collection"]
     * Exfiltration: T1567.002 -> ["Exfiltration"]
     * Impact: T1490, T1486, T1498.001 -> ["Impact"]
  5. "evidence_indicators": JSON ARRAY of short, exact case-sensitive verbatim substrings copied directly from `enhanced_prompt` (never invent IPs, users, hosts, ports, or paraphrase).
  6. "recommended_containment": concise, proportionate defensive Tier-1 containment action.
  7. "needs_human_review": JSON boolean (`true` if severity is "high" or "critical"; `false` otherwise).

CRITICAL: NEVER output the obsolete tactic "Defense Evasion" or revoked IDs (T1562.001, T1070.001, T1070.002). Defensive triage only.
```
