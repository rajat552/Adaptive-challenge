#!/usr/bin/env python3
"""Deterministic evaluation harness for SOC-Triage-LM.

Computes all 6 required metrics against data/processed/eval_250.jsonl:
1. Strict JSON validity rate (schema-validated against research/output-json-schema.json)
2. Disposition macro-F1
3. Severity weighted-F1
4. MITRE technique micro-F1
5. Hallucinated technique ID rate (against MITRE ATT&CK Enterprise v20.1)
6. Evidence grounding rate (verbatim substring match in input prompt)
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

import jsonschema
from sklearn.metrics import f1_score

try:
    from validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1
except ImportError:
    from scripts.validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1

DEFAULT_EVAL_PATH = Path("data/processed/eval_250.jsonl")
DEFAULT_SCHEMA_PATH = Path("research/output-json-schema.json")

DISPOSITIONS = [
    "true_positive",
    "benign_positive",
    "false_positive",
    "insufficient_evidence",
    "out_of_scope",
]
SEVERITIES = ["low", "medium", "high", "critical", "unknown"]


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s:
                rows.append(json.loads(s))
    return rows


def parse_strict_json(raw_text: str, schema: dict[str, Any]) -> tuple[dict[str, Any] | None, bool, str | None]:
    """Parse raw model output strictly (no markdown fences) and validate against JSON schema."""
    text = raw_text.strip()
    if not text or text.startswith("```"):
        return None, False, "empty_or_markdown_fenced"
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as exc:
        return None, False, f"json_decode_error: {exc}"
    if not isinstance(obj, dict):
        return None, False, "not_a_json_object"
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as exc:
        return obj, False, f"schema_error: {exc.message}"
    return obj, True, None


def compute_metrics(
    eval_rows: list[dict[str, Any]],
    pred_map: dict[str, str],
    schema: dict[str, Any],
    taxonomy: MitreTaxonomyV20_1,
) -> dict[str, Any]:
    total = len(eval_rows)
    strict_valid_count = 0
    json_parseable_count = 0

    y_true_disp: list[str] = []
    y_pred_disp: list[str] = []
    y_true_sev: list[str] = []
    y_pred_sev: list[str] = []

    tp_mitre = 0
    fp_mitre = 0
    fn_mitre = 0

    total_pred_ids = 0
    hallucinated_ids = 0
    rows_with_hallucinated_id = 0

    total_pred_evidence = 0
    grounded_evidence = 0
    rows_all_evidence_grounded = 0

    parse_errors: list[dict[str, Any]] = []

    for row in eval_rows:
        eid = row["eval_id"]
        target = row["target"]
        prompt = row["prompt"]
        raw_out = pred_map.get(eid, "")

        obj, is_strict_valid, err = parse_strict_json(raw_out, schema)
        if obj is not None:
            json_parseable_count += 1
        if is_strict_valid:
            strict_valid_count += 1
        elif err:
            parse_errors.append({"eval_id": eid, "error": err})

        y_true_disp.append(target["disposition"])
        y_true_sev.append(target["severity"])

        pred_disp = obj.get("disposition") if isinstance(obj, dict) else None
        pred_sev = obj.get("severity") if isinstance(obj, dict) else None
        y_pred_disp.append(pred_disp if pred_disp in DISPOSITIONS else "__invalid__")
        y_pred_sev.append(pred_sev if pred_sev in SEVERITIES else "__invalid__")

        # MITRE technique micro-F1 & hallucination rate
        true_tids = set(target.get("mitre_technique_ids") or [])
        raw_pred_tids = obj.get("mitre_technique_ids") if isinstance(obj, dict) and isinstance(obj.get("mitre_technique_ids"), list) else []
        pred_tids = {str(t).strip() for t in raw_pred_tids if str(t).strip()}

        tp_mitre += len(true_tids & pred_tids)
        fp_mitre += len(pred_tids - true_tids)
        fn_mitre += len(true_tids - pred_tids)

        row_hallucinated = False
        for tid in pred_tids:
            total_pred_ids += 1
            if not taxonomy.validate_id(tid)["valid"]:
                hallucinated_ids += 1
                row_hallucinated = True
        if row_hallucinated:
            rows_with_hallucinated_id += 1

        # Evidence grounding rate
        raw_ev = obj.get("evidence_indicators") if isinstance(obj, dict) and isinstance(obj.get("evidence_indicators"), list) else []
        ev_items = [str(x) for x in raw_ev if isinstance(x, str) and x]
        if ev_items:
            row_ok = True
            for item in ev_items:
                total_pred_evidence += 1
                if item in prompt:
                    grounded_evidence += 1
                else:
                    row_ok = False
            if row_ok:
                rows_all_evidence_grounded += 1
        else:
            # Empty evidence list is only grounded if target also had no evidence
            if not target.get("evidence_indicators"):
                rows_all_evidence_grounded += 1

    disp_macro_f1 = float(f1_score(y_true_disp, y_pred_disp, labels=DISPOSITIONS, average="macro", zero_division=0))
    sev_weighted_f1 = float(f1_score(y_true_sev, y_pred_sev, labels=SEVERITIES, average="weighted", zero_division=0))
    denom = 2 * tp_mitre + fp_mitre + fn_mitre
    mitre_micro_f1 = (2 * tp_mitre / denom) if denom > 0 else 0.0

    return {
        "n_rows": total,
        "strict_json_validity_rate": round(strict_valid_count / total, 4) if total else 0.0,
        "json_parseable_rate": round(json_parseable_count / total, 4) if total else 0.0,
        "disposition_macro_f1": round(disp_macro_f1, 4),
        "severity_weighted_f1": round(sev_weighted_f1, 4),
        "mitre_technique_micro_f1": round(mitre_micro_f1, 4),
        "hallucinated_technique_id_rate": round(hallucinated_ids / total_pred_ids, 4) if total_pred_ids else 0.0,
        "rows_with_hallucinated_id_rate": round(rows_with_hallucinated_id / total, 4) if total else 0.0,
        "evidence_grounding_rate": round(grounded_evidence / total_pred_evidence, 4) if total_pred_evidence else 0.0,
        "rows_all_evidence_grounded_rate": round(rows_all_evidence_grounded / total, 4) if total else 0.0,
        "counts": {
            "strict_valid": strict_valid_count,
            "mitre_tp": tp_mitre,
            "mitre_fp": fp_mitre,
            "mitre_fn": fn_mitre,
            "total_predicted_ids": total_pred_ids,
            "hallucinated_ids": hallucinated_ids,
            "total_predicted_evidence": total_pred_evidence,
            "grounded_evidence": grounded_evidence,
        },
        "sample_parse_errors": parse_errors[:10],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate SOC-Triage-LM predictions on eval_250.jsonl.")
    parser.add_argument("--eval-file", type=Path, default=DEFAULT_EVAL_PATH)
    parser.add_argument("--outputs", type=Path, required=True, help="JSONL file with {eval_id, raw_output}")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA_PATH)
    parser.add_argument("--stix", type=Path, default=DEFAULT_STIX_PATH)
    parser.add_argument("--report-out", type=Path, default=Path("experiments/evaluation-results.json"))
    parser.add_argument("--model-id", type=str, default="google/gemma-3-4b-it")
    parser.add_argument("--model-revision", type=str, default="unknown")
    parser.add_argument("--gpu-type", type=str, default="unknown")
    parser.add_argument("--precision", type=str, default="unknown")
    parser.add_argument("--evaluation-timestamp", type=str, default="")
    args = parser.parse_args()

    eval_rows = load_jsonl(args.eval_file)
    pred_rows = load_jsonl(args.outputs)
    pred_map: dict[str, str] = {}
    duplicate_pred_ids: list[str] = []
    for r in pred_rows:
        eid = str(r["eval_id"])
        if eid in pred_map:
            duplicate_pred_ids.append(eid)
        pred_map[eid] = str(r.get("raw_output", ""))

    missing_or_empty = [
        r["eval_id"] for r in eval_rows if not pred_map.get(r["eval_id"], "").strip()
    ]

    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    taxonomy = MitreTaxonomyV20_1(args.stix)

    orig_rows = [r for r in eval_rows if r.get("split_origin") == "original_test_200"]
    edge_rows = [r for r in eval_rows if str(r.get("split_origin", "")).startswith("edge_case_")]
    ts = args.evaluation_timestamp or datetime.now(timezone.utc).isoformat()

    results = {
        "status": "completed",
        "evaluation_timestamp": ts,
        "model_id": args.model_id,
        "model_revision": args.model_revision,
        "gpu_type": args.gpu_type,
        "precision": args.precision,
        "inference_settings": {"temperature": 0.0, "do_sample": False, "max_new_tokens": 512},
        "taxonomy_version": "MITRE ATT&CK Enterprise v20.1",
        "metric_definitions": {
            "strict_json_validity_rate": "Fraction of records whose raw output parses as a single JSON object (no markdown fences) and passes research/output-json-schema.json.",
            "disposition_macro_f1": "Unweighted macro-F1 across the 5 valid disposition classes; invalid/unparseable outputs are penalized as __invalid__.",
            "severity_weighted_f1": "Support-weighted F1 across the 5 valid severity classes; invalid/unparseable outputs are penalized as __invalid__.",
            "mitre_technique_micro_f1": "Multi-label micro-F1 over predicted vs gold mitre_technique_ids across all records.",
            "hallucinated_technique_id_rate": "Fraction of predicted MITRE technique IDs that are missing, deprecated, or revoked in MITRE ATT&CK Enterprise v20.1.",
            "evidence_grounding_rate": "Fraction of predicted evidence_indicators strings that appear verbatim in the input alert prompt."
        },
        "failed_or_skipped_records": {
            "missing_or_empty_count": len(missing_or_empty),
            "missing_or_empty_ids": missing_or_empty[:20],
            "duplicate_prediction_id_count": len(duplicate_pred_ids),
            "duplicate_prediction_ids": duplicate_pred_ids[:20],
        },
        "overall_250": compute_metrics(eval_rows, pred_map, schema, taxonomy),
        "original_test_200": compute_metrics(orig_rows, pred_map, schema, taxonomy),
        "edge_cases_50": compute_metrics(edge_rows, pred_map, schema, taxonomy),
    }

    args.report_out.parent.mkdir(parents=True, exist_ok=True)
    args.report_out.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
