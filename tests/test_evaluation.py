import json
from pathlib import Path
from scripts.evaluate import compute_metrics, load_jsonl
from scripts.validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1

SCHEMA = json.loads(Path("research/output-json-schema.json").read_text(encoding="utf-8"))
TAX = MitreTaxonomyV20_1(DEFAULT_STIX_PATH)


def test_gold_targets_score_perfect_on_250_eval():
    rows = load_jsonl(Path("data/processed/eval_250.jsonl"))
    pred_map = {r["eval_id"]: json.dumps(r["target"]) for r in rows}
    res = compute_metrics(rows, pred_map, SCHEMA, TAX)
    assert res["n_rows"] == 250
    assert res["strict_json_validity_rate"] == 1.0
    assert res["disposition_macro_f1"] == 1.0
    assert res["severity_weighted_f1"] == 1.0
    assert res["mitre_technique_micro_f1"] == 1.0
    assert res["hallucinated_technique_id_rate"] == 0.0
    assert res["evidence_grounding_rate"] == 1.0


def test_missing_prediction_penalizes_metrics():
    rows = load_jsonl(Path("data/processed/eval_250.jsonl"))[:2]
    pred_map = {rows[0]["eval_id"]: json.dumps(rows[0]["target"])}
    res = compute_metrics(rows, pred_map, SCHEMA, TAX)
    assert res["strict_json_validity_rate"] == 0.5
