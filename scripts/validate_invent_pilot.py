#!/usr/bin/env python3
"""Local validation pipeline for Adaption Invent 50-row pilot datasets.

Validates a downloaded Adaption instruction_dataset (enhanced_prompt,
enhanced_completion) without modifying or repairing generated records.
Invalid records are quarantined separately for inspection.
"""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

import jsonschema

try:
    from evaluate import DISPOSITIONS, SEVERITIES, parse_strict_json
    from validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1
except ImportError:
    from scripts.evaluate import DISPOSITIONS, SEVERITIES, parse_strict_json
    from scripts.validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1

DEFAULT_SCHEMA_PATH = Path("research/output-json-schema.json")
DEFAULT_EVAL_250 = Path("data/processed/eval_250.jsonl")
DEFAULT_EVAL_249 = Path("data/processed/eval_249_blind.jsonl")

NUM_RE = re.compile(r"\b\d+(?:\.\d+){0,3}\b")
HEX_RE = re.compile(r"\b[0-9a-fA-F]{8,}\b")
TOKEN_RE = re.compile(r"[a-z0-9_.-]+")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonicalize_text(text: str) -> str:
    s = text.lower().strip()
    s = NUM_RE.sub("<NUM>", s)
    s = HEX_RE.sub("<HEX>", s)
    return re.sub(r"\s+", " ", s)


def token_set(text: str) -> set[str]:
    return set(TOKEN_RE.findall(text.lower()))


def jaccard_similarity(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def load_invent_rows(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".jsonl":
        return [json.loads(line) for line in path.open("r", encoding="utf-8") if line.strip()]
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return data
        raise ValueError(f"Expected JSON array in {path}")
    if suffix == ".csv":
        with path.open("r", encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))
    raise ValueError(f"Unsupported dataset format: {suffix}")


def load_eval_prompts(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                obj = json.loads(line)
                rows.append({"eval_id": str(obj.get("eval_id", "")), "prompt": str(obj.get("prompt", ""))})
    return rows


def validate_pilot_dataset(
    input_path: Path,
    schema_path: Path = DEFAULT_SCHEMA_PATH,
    stix_path: Path = DEFAULT_STIX_PATH,
    eval_250_path: Path = DEFAULT_EVAL_250,
    eval_249_path: Path = DEFAULT_EVAL_249,
    source_dataset_id: str = "unknown",
    created_at: str = "unknown",
    download_timestamp: str = "",
    near_dup_threshold: float = 0.80,
) -> dict[str, Any]:
    rows = load_invent_rows(input_path)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    taxonomy = MitreTaxonomyV20_1(stix_path)

    eval_250 = load_eval_prompts(eval_250_path)
    eval_249 = load_eval_prompts(eval_249_path)

    eval_250_exact = {r["prompt"].strip(): r["eval_id"] for r in eval_250}
    eval_249_exact = {r["prompt"].strip(): r["eval_id"] for r in eval_249}
    eval_250_canon = {canonicalize_text(r["prompt"]): r["eval_id"] for r in eval_250}
    eval_249_canon = {canonicalize_text(r["prompt"]): r["eval_id"] for r in eval_249}
    eval_all_tokens = [(r["eval_id"], token_set(r["prompt"])) for r in (eval_250 or eval_249)]

    seen_prompts: dict[str, int] = {}
    seen_canon: dict[str, int] = {}
    record_hashes: list[dict[str, Any]] = []
    quarantined: list[dict[str, Any]] = []

    disp_counts: Counter[str] = Counter()
    sev_counts: Counter[str] = Counter()
    tactic_counts: Counter[str] = Counter()
    tech_counts: Counter[str] = Counter()

    invalid_mitre_details: list[dict[str, Any]] = []
    tactic_mismatch_details: list[dict[str, Any]] = []
    grounding_failures: list[dict[str, Any]] = []
    exact_eval_overlaps: list[dict[str, Any]] = []
    canon_eval_overlaps: list[dict[str, Any]] = []
    near_dup_flags: list[dict[str, Any]] = []

    empty_prompt_count = 0
    empty_completion_count = 0
    schema_valid_count = 0
    duplicate_prompt_count = 0
    duplicate_canon_count = 0

    for idx, row in enumerate(rows):
        prompt = str(row.get("enhanced_prompt") or "")
        completion_raw = row.get("enhanced_completion")
        completion_str = completion_raw if isinstance(completion_raw, str) else json.dumps(completion_raw or "")

        rec_sha = sha256_text(json.dumps({"prompt": prompt, "completion": completion_str}, sort_keys=True))
        record_hashes.append({"row_index": idx, "sha256": rec_sha})

        reasons: list[str] = []
        p_stripped = prompt.strip()
        c_stripped = completion_str.strip()

        if not p_stripped:
            empty_prompt_count += 1
            reasons.append("empty_enhanced_prompt")
        if not c_stripped:
            empty_completion_count += 1
            reasons.append("empty_enhanced_completion")

        if p_stripped:
            if p_stripped in seen_prompts:
                duplicate_prompt_count += 1
                reasons.append(f"duplicate_prompt_of_row_{seen_prompts[p_stripped]}")
            else:
                seen_prompts[p_stripped] = idx

            p_canon = canonicalize_text(p_stripped)
            if p_canon in seen_canon:
                duplicate_canon_count += 1
                reasons.append(f"canonical_duplicate_of_row_{seen_canon[p_canon]}")
            else:
                seen_canon[p_canon] = idx

            if p_stripped in eval_250_exact or p_stripped in eval_249_exact:
                hit = eval_250_exact.get(p_stripped) or eval_249_exact.get(p_stripped)
                exact_eval_overlaps.append({"row_index": idx, "eval_id": hit})
                reasons.append(f"exact_eval_leakage:{hit}")
            elif p_canon in eval_250_canon or p_canon in eval_249_canon:
                hit = eval_250_canon.get(p_canon) or eval_249_canon.get(p_canon)
                canon_eval_overlaps.append({"row_index": idx, "eval_id": hit})
                reasons.append(f"canonical_eval_leakage:{hit}")

            p_tok = token_set(p_stripped)
            for eid, etok in eval_all_tokens:
                sim = jaccard_similarity(p_tok, etok)
                if sim >= near_dup_threshold:
                    near_dup_flags.append({"row_index": idx, "eval_id": eid, "jaccard": round(sim, 4)})
                    break

        # Strict JSON + Schema check
        obj, is_valid, parse_err = parse_strict_json(completion_str, schema)
        if not is_valid or obj is None:
            reasons.append(f"schema_invalid:{parse_err}")
        else:
            schema_valid_count += 1
            disp = obj["disposition"]
            sev = obj["severity"]
            tids = obj["mitre_technique_ids"]
            tacs = obj["mitre_tactic"]
            evs = obj["evidence_indicators"]

            disp_counts[disp] += 1
            sev_counts[sev] += 1
            for t in tacs:
                tactic_counts[t] += 1
            for tid in tids:
                tech_counts[tid] += 1

            # Conditional disposition checks
            if disp == "true_positive" and not tids:
                reasons.append("true_positive_missing_mitre_technique_ids")
            if disp in {"benign_positive", "false_positive", "insufficient_evidence", "out_of_scope"}:
                if tids != [] or tacs != ["None"]:
                    reasons.append(f"{disp}_must_have_empty_ids_and_None_tactic")
            if disp in {"insufficient_evidence", "out_of_scope"} and sev != "unknown":
                reasons.append(f"{disp}_must_have_unknown_severity")

            # MITRE v20.1 validation & tactic-technique consistency
            if tids:
                mval = taxonomy.validate_many(tids)
                if not mval["all_valid"]:
                    invalid_mitre_details.append({"row_index": idx, "invalid": mval["invalid"]})
                    reasons.append("invalid_or_deprecated_mitre_id")
                elif set(tacs) != set(mval["resolved_tactics"]):
                    tactic_mismatch_details.append({
                        "row_index": idx,
                        "predicted_tactics": tacs,
                        "expected_v20_1_tactics": mval["resolved_tactics"],
                    })
                    reasons.append("tactic_technique_mismatch")

            # Evidence grounding check
            ungrounded = [ev for ev in evs if ev not in prompt]
            if ungrounded:
                grounding_failures.append({"row_index": idx, "ungrounded": ungrounded})
                reasons.append("ungrounded_evidence_indicators")

        if reasons:
            quarantined.append({"row_index": idx, "reasons": reasons, "record": row})

    missing_dispositions = [d for d in DISPOSITIONS if disp_counts[d] == 0]
    missing_severities = [s for s in SEVERITIES if sev_counts[s] == 0]
    all_v20_1_tactics = sorted(taxonomy.tactics.values())
    missing_tactics = [t for t in all_v20_1_tactics if tactic_counts[t] == 0]

    dl_ts = download_timestamp or datetime.now(timezone.utc).isoformat()
    input_sha = sha256_bytes(input_path.read_bytes())

    return {
        "provenance": {
            "source_dataset_id": source_dataset_id,
            "created_at": created_at,
            "download_timestamp": dl_ts,
            "input_path": str(input_path),
            "input_sha256": input_sha,
            "taxonomy_version": "MITRE ATT&CK Enterprise v20.1",
            "schema_path": str(schema_path),
        },
        "dataset_integrity": {
            "total_rows": len(rows),
            "unique_prompts": len(seen_prompts),
            "unique_canonical_prompts": len(seen_canon),
            "duplicate_prompts": duplicate_prompt_count,
            "duplicate_canonical_prompts": duplicate_canon_count,
            "empty_prompts": empty_prompt_count,
            "empty_completions": empty_completion_count,
            "record_hashes": record_hashes,
        },
        "schema_validation": {
            "strict_valid_rows": schema_valid_count,
            "invalid_rows": len(rows) - schema_valid_count,
        },
        "mitre_validation": {
            "invalid_mitre_rows": len(invalid_mitre_details),
            "tactic_mismatch_rows": len(tactic_mismatch_details),
            "invalid_mitre_details": invalid_mitre_details,
            "tactic_mismatch_details": tactic_mismatch_details,
            "unique_active_techniques_used": len(tech_counts),
            "tactics_covered_count": len(all_v20_1_tactics) - len(missing_tactics),
            "missing_v20_1_tactics": missing_tactics,
        },
        "evidence_grounding": {
            "rows_with_ungrounded_indicators": len(grounding_failures),
            "grounding_failures": grounding_failures,
        },
        "class_distribution": {
            "dispositions": dict(disp_counts),
            "missing_dispositions": missing_dispositions,
            "severities": dict(sev_counts),
            "missing_severities": missing_severities,
            "tactics": dict(tactic_counts),
            "techniques": dict(tech_counts),
        },
        "leakage_and_overlap": {
            "eval_250_checked": len(eval_250),
            "eval_249_checked": len(eval_249),
            "exact_eval_overlaps": exact_eval_overlaps,
            "canonical_eval_overlaps": canon_eval_overlaps,
            "near_duplicate_flags": near_dup_flags,
        },
        "quarantine": {
            "quarantined_count": len(quarantined),
            "clean_count": len(rows) - len(quarantined),
            "quarantined_records": quarantined,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a downloaded Adaption Invent 50-row pilot dataset.")
    parser.add_argument("--input", type=Path, required=True, help="Downloaded Invent dataset (.jsonl, .json, or .csv)")
    parser.add_argument("--out-dir", type=Path, default=Path("experiments/pilot/invent-50"))
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA_PATH)
    parser.add_argument("--stix", type=Path, default=DEFAULT_STIX_PATH)
    parser.add_argument("--eval-250", type=Path, default=DEFAULT_EVAL_250)
    parser.add_argument("--eval-249", type=Path, default=DEFAULT_EVAL_249)
    parser.add_argument("--dataset-id", type=str, default="unknown")
    parser.add_argument("--created-at", type=str, default="unknown")
    parser.add_argument("--download-timestamp", type=str, default="")
    args = parser.parse_args()

    report = validate_pilot_dataset(
        input_path=args.input,
        schema_path=args.schema,
        stix_path=args.stix,
        eval_250_path=args.eval_250,
        eval_249_path=args.eval_249,
        source_dataset_id=args.dataset_id,
        created_at=args.created_at,
        download_timestamp=args.download_timestamp,
    )

    args.out_dir.mkdir(parents=True, exist_ok=True)
    quarantined = report["quarantine"].pop("quarantined_records")

    val_path = args.out_dir / "validation-report.json"
    mitre_path = args.out_dir / "mitre-validation-report.json"
    overlap_path = args.out_dir / "overlap-report.json"
    quarantine_path = args.out_dir / "quarantined-invalid-rows.jsonl"

    val_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    mitre_path.write_text(json.dumps(report["mitre_validation"], indent=2, ensure_ascii=False), encoding="utf-8")
    overlap_path.write_text(json.dumps(report["leakage_and_overlap"], indent=2, ensure_ascii=False), encoding="utf-8")
    with quarantine_path.open("w", encoding="utf-8") as qfh:
        for item in quarantined:
            qfh.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(json.dumps({
        "total_rows": report["dataset_integrity"]["total_rows"],
        "strict_valid_rows": report["schema_validation"]["strict_valid_rows"],
        "quarantined_count": report["quarantine"]["quarantined_count"],
        "exact_eval_overlaps": len(report["leakage_and_overlap"]["exact_eval_overlaps"]),
    }, indent=2))


if __name__ == "__main__":
    main()
