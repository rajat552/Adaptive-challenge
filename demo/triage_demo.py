"""Reproducible local demonstration of SOC-Triage-LM 7-field JSON & MITRE v20.1 validation."""
import json
from pathlib import Path
import jsonschema

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "research" / "output-json-schema.json"
STIX_PATH = ROOT / "data" / "taxonomy" / "enterprise-attack-20.1.json"

SAMPLE_TRIAGE_OUTPUTS = [
    {
        "id": "DEMO-01-SSH-BRUTE-FORCE",
        "alert": "Linux sshd | Host: bastion-01 | Source IP: 185.220.101.44 | 47 failed password attempts followed by 1 Accepted password",
        "output": {
            "disposition": "insufficient_evidence",
            "severity": "medium",
            "mitre_tactic": ["Credential Access"],
            "mitre_technique_ids": ["T1110"],
            "evidence_indicators": ["185.220.101.44", "47 failed password attempts", "Accepted password"],
            "recommended_containment": "Verify MFA and device ownership for user deploy; temporarily restrict 185.220.101.44 pending confirmation.",
            "needs_human_review": True,
        },
    },
    {
        "id": "DEMO-02-BENIGN-ADMIN",
        "alert": "Wazuh Syscheck | Host: app-prod-03 | User: ansible-svc | Authorized scheduled unattended-upgrades during CHG-2026-1142",
        "output": {
            "disposition": "benign_positive",
            "severity": "low",
            "mitre_tactic": ["None"],
            "mitre_technique_ids": [],
            "evidence_indicators": ["ansible-svc", "unattended-upgrades", "CHG-2026-1142"],
            "recommended_containment": "No containment required; log change ticket CHG-2026-1142.",
            "needs_human_review": False,
        },
    },
]

def main() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    stix = json.loads(STIX_PATH.read_text(encoding="utf-8"))
    active_ids = {
        ref["external_id"]
        for obj in stix.get("objects", [])
        if obj.get("type") == "attack-pattern" and not obj.get("revoked") and not obj.get("x_mitre_deprecated")
        for ref in obj.get("external_references", [])
        if ref.get("source_name") == "mitre-attack" and "external_id" in ref
    }

    for item in SAMPLE_TRIAGE_OUTPUTS:
        jsonschema.validate(instance=item["output"], schema=schema)
        bad_ids = [t for t in item["output"]["mitre_technique_ids"] if t not in active_ids]
        assert not bad_ids, f"Invalid MITRE IDs: {bad_ids}"
        print(f"[PASS] {item['id']} | disposition={item['output']['disposition']} | severity={item['output']['severity']} | mitre={item['output']['mitre_technique_ids']}")

if __name__ == "__main__":
    main()
