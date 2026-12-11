import json
from pathlib import Path
from scripts.evaluate import parse_strict_json

SCHEMA = json.loads(Path("research/output-json-schema.json").read_text(encoding="utf-8"))


def test_valid_strict_json():
    payload = json.dumps({
        "disposition": "true_positive",
        "severity": "high",
        "mitre_tactic": ["Credential Access"],
        "mitre_technique_ids": ["T1003.001"],
        "evidence_indicators": ["mimikatz.exe"],
        "recommended_containment": "Isolate host and reset credentials.",
        "needs_human_review": True,
    })
    obj, ok, err = parse_strict_json(payload, SCHEMA)
    assert ok is True and err is None and obj["disposition"] == "true_positive"


def test_rejects_markdown_fences_and_extra_keys():
    fenced = '```json\n{"disposition": "out_of_scope"}\n```'
    _, ok, err = parse_strict_json(fenced, SCHEMA)
    assert ok is False and err == "empty_or_markdown_fenced"

    extra = json.dumps({
        "disposition": "out_of_scope",
        "severity": "unknown",
        "mitre_tactic": ["None"],
        "mitre_technique_ids": [],
        "evidence_indicators": ["hello"],
        "recommended_containment": "Out of scope.",
        "needs_human_review": False,
        "extra_field": 123,
    })
    _, ok_extra, _ = parse_strict_json(extra, SCHEMA)
    assert ok_extra is False
