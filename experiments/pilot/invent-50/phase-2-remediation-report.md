# Phase 2 Remediation Report — `invent-50` Pilot

**Pilot Dataset:** `soc_alert_triage_mitre` (`4a431d9c-a716-4445-810e-a2f11676e49d`)  
**Decision:** **`CONDITIONAL PASS`** (`31` accepted / `19` quarantined)

---

## 1. Quarantine Reconciliation (`19` Unique Rows vs. `20` Issue Flags)
- `5` rows failed strict JSON schema (`rows 1, 5, 12, 26, 27`) — all emitted pre-v20.1 `'Defense Evasion'` instead of `'Stealth'` or `'Defense Impairment'`.
- `12` rows failed tactic-to-technique consistency (`rows 0, 2, 10, 11, 15, 16, 25, 29, 30, 32, 43, 48`).
- `3` schema-valid rows failed verbatim evidence grounding (`rows 16, 20, 35`: `"C:\\Users\\Public\\update.exe"`, `"port 22"`, `"EventID: 4624"`, `"LogonType: 10"`).
- **Overlap Explanation:** `5 + 12 + 3 = 20` issue flags across **`19` unique quarantined rows** because **Row 16** failed both `tactic_technique_mismatch` and `ungrounded_evidence_indicators`.

## 2. Out-of-Allowlist MITRE ATT&CK v20.1 Techniques (`13` Mentions, `6` Active IDs)
All `13` out-of-allowlist mentions in the pilot are **valid, active Enterprise v20.1 techniques** (`0` deprecated/revoked):
- `T1021.004` (*SSH*, `['Lateral Movement']`) — rows `8, 11, 20, 31`
- `T1136.001` (*Local Account*, `['Persistence']`) — rows `10, 29`
- `T1078` (*Valid Accounts*, `['Stealth', 'Persistence', 'Privilege Escalation', 'Initial Access']`) — rows `10, 25, 29, 30`
- `T1105` (*Ingress Tool Transfer*, `['Command and Control']`) — row `26`
- `T1098` (*Account Manipulation*, `['Persistence', 'Privilege Escalation']`) — row `48`
- `T1098.004` (*SSH Authorized Keys*, `['Persistence', 'Privilege Escalation']`) — row `48`

**Policy Decision:** Add these 6 verified active SOC techniques to a **versioned v2 allowlist (`38` techniques across `15/15` tactics)** rather than discarding valid SSH/account-manipulation alerts, while explicitly listing `T1078`'s full 4-tactic set so generators do not omit `Stealth` or `Privilege Escalation`.

## 3. Log-Source Count Reconciliation (`49` Keyword Hits vs. `50` Rows)
The earlier `49` total (`linux: 11, windows: 11, wazuh: 9, suricata: 6, zeek: 5, waf: 4, sigma: 3`) was a **non-mutually-exclusive keyword scan**, not a 49-of-50 partition:
- `5` raw Linux syslog rows (`10, 25, 26, 40, 47`) used `sshd`/`useradd`/`sudo` without the literal word `"linux"`.
- `1` row (`9`) used `log_source: System`.
- `1` row (`46`) was `out_of_scope` (no SOC log source).
- Several rows mentioned multiple log-source keywords.

## 4. Source Templates Check (`11` Non-Overlapping Rows)
`data/processed/train_non_overlapping_templates.jsonl` uses keys `{"event_id", "data_origin", "prompt", "completion"}` (not `enhanced_prompt`/`enhanced_completion`) and contains `11` `true_positive` rows. They are **not** counted automatically toward the `1,000`-row SFT minimum unless converted to the Invent schema and revalidated via `scripts/validate_invent_pilot.py`.
