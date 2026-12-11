---
license: apache-2.0
language:
- en
tags:
- cybersecurity
- soc
- mitre-attack
- alert-triage
size_categories:
- 1K<n<10K
---

# SOC Alert Attack Dataset

Labeled SOC alerts for multi-label MITRE ATT&CK technique classification.

## Schema

| Field | Description |
|-------|-------------|
| event_id | Unique alert identifier |
| log_source | zeek, suricata, wazuh, windows, linux, sigma, waf |
| attack_technique_id | Ground-truth MITRE technique IDs |
| text | Feature text for classifier training |

## Sources

| Source | ~Count | Notes |
|--------|--------|-------|
| Synthetic generator | 800 | Parameterized attack patterns |
| Sigma-style | 600 | Rule tags mapped to techniques |
| Zeek/Suricata patterns | 700 | Synthetic EVE/conn logs |
| Auth/WAF patterns | 680 | Wazuh, Windows, Linux, WAF |
| Manual fixtures | 120 | 7 canonical sample alerts |

**Total:** 2,500 rows · **Train/test:** 85/15 random split

## Limitations

- ~96% synthetic — not a substitute for production SIEM ground truth
- Random split (not client-stratified)
- Technique labels derived from rule keywords and Sigma tags
- For research/demo and portfolio benchmarking only

## Benchmark

See `eval_results.json` and `benchmark_report.json` for reproducible metrics.

Built by [Aria AI](https://aria-ai.ir).
