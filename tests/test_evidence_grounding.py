import json
from pathlib import Path
from scripts.evaluate import compute_metrics
from scripts.validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1

SCHEMA = json.loads(Path("research/output-json-schema.json").read_text(encoding="utf-8"))
TAX = MitreTaxonomyV20_1(DEFAULT_STIX_PATH)


def test_evidence_grounding_detects_ungrounded_indicators():
    eval_rows = [{
        "eval_id": "TEST-1",
        "prompt": "### Security Alert\nsrc_ip: 10.1.2.3\nprocess: powershell.exe",
        "target": {
            "disposition": "true_positive",
            "severity": "high",
            "mitre_tactic": ["Execution"],
            "mitre_technique_ids": ["T1059.001"],
            "evidence_indicators": ["10.1.2.3", "powershell.exe"],
            "recommended_containment": "Isolate host.",
            "needs_human_review": True,
        },
    }]
    pred_map = {
        "TEST-1": json.dumps({
            "disposition": "true_positive",
            "severity": "high",
            "mitre_tactic": ["Execution"],
            "mitre_technique_ids": ["T1059.001"],
            "evidence_indicators": ["10.1.2.3", "fabricated_indicator_99"],
            "recommended_containment": "Isolate host.",
            "needs_human_review": True,
        })
    }
    res = compute_metrics(eval_rows, pred_map, SCHEMA, TAX)
    assert res["evidence_grounding_rate"] == 0.5
    assert res["rows_all_evidence_grounded_rate"] == 0.0
