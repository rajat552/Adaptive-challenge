import json
from pathlib import Path
from scripts.validate_invent_pilot import validate_pilot_dataset


def test_validate_invent_pilot_detects_good_bad_and_leakage(tmp_path: Path):
    eval_row = json.loads(Path("data/processed/eval_250.jsonl").open(encoding="utf-8").readline())
    sample_rows = [
        # 1. Valid true_positive
        {
            "enhanced_prompt": "### Security Alert\nlog_source: windows\nhostname: dc-01\ncommand_line: wevtutil cl Security",
            "enhanced_completion": json.dumps({
                "disposition": "true_positive",
                "severity": "critical",
                "mitre_tactic": ["Defense Impairment"],
                "mitre_technique_ids": ["T1685.005"],
                "evidence_indicators": ["dc-01", "wevtutil cl Security"],
                "recommended_containment": "Isolate dc-01 and escalate to IR.",
                "needs_human_review": True,
            }),
        },
        # 2. Revoked MITRE ID (T1070.001) -> quarantined
        {
            "enhanced_prompt": "### Security Alert\nlog_source: windows\nhostname: ws-02\ncommand_line: wevtutil cl System",
            "enhanced_completion": json.dumps({
                "disposition": "true_positive",
                "severity": "high",
                "mitre_tactic": ["Stealth"],
                "mitre_technique_ids": ["T1070.001"],
                "evidence_indicators": ["ws-02"],
                "recommended_containment": "Isolate ws-02.",
                "needs_human_review": True,
            }),
        },
        # 3. Ungrounded evidence -> quarantined
        {
            "enhanced_prompt": "### Security Alert\nlog_source: linux\nhostname: app-01\ntext: Authorized backup",
            "enhanced_completion": json.dumps({
                "disposition": "benign_positive",
                "severity": "low",
                "mitre_tactic": ["None"],
                "mitre_technique_ids": [],
                "evidence_indicators": ["192.0.2.99"],
                "recommended_containment": "Close alert.",
                "needs_human_review": False,
            }),
        },
        # 4. Exact leakage from eval_250.jsonl -> quarantined
        {
            "enhanced_prompt": eval_row["prompt"],
            "enhanced_completion": json.dumps(eval_row["target"]),
        },
    ]

    pilot_file = tmp_path / "pilot.jsonl"
    pilot_file.write_text("\n".join(json.dumps(r) for r in sample_rows), encoding="utf-8")

    report = validate_pilot_dataset(pilot_file, source_dataset_id="test-pilot")
    assert report["dataset_integrity"]["total_rows"] == 4
    assert report["schema_validation"]["strict_valid_rows"] == 4
    assert report["mitre_validation"]["invalid_mitre_rows"] == 1
    assert report["evidence_grounding"]["rows_with_ungrounded_indicators"] == 1
    assert len(report["leakage_and_overlap"]["exact_eval_overlaps"]) == 1
    assert report["quarantine"]["quarantined_count"] == 3
    assert report["quarantine"]["clean_count"] == 1
