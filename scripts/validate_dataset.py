#!/usr/bin/env python3
"""Programmatic validation of alirezaaminzadeh/soc-alert-attack-dataset against
manifest.json, README.md, and MITRE ATT&CK Enterprise v20.1.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1


DATASET_DIR = Path("data/raw/soc-alert-attack-dataset")
TEMPLATE_NUM_RE = re.compile(r"\b\d+(?:\.\d+){0,3}\b")
HEX_RE = re.compile(r"\b[0-9a-fA-F]{8,}\b")


def load_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    records: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for idx, line in enumerate(fh, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                obj = json.loads(stripped)
                if not isinstance(obj, dict):
                    errors.append({"line": idx, "error": f"Expected object, got {type(obj).__name__}"})
                else:
                    records.append(obj)
            except json.JSONDecodeError as exc:
                errors.append({"line": idx, "error": str(exc)})
    return records, errors


def normalize_template(text: str) -> str:
    s = text.lower().strip()
    s = TEMPLATE_NUM_RE.sub("<NUM>", s)
    s = HEX_RE.sub("<HEX>", s)
    s = re.sub(r"\s+", " ", s)
    return s


def extract_technique_ids(val: Any) -> list[str]:
    if val is None:
        return []
    if isinstance(val, list):
        return [str(x).strip() for x in val if str(x).strip()]
    if isinstance(val, str):
        s = val.strip()
        if not s:
            return []
        if s.startswith("["):
            try:
                parsed = json.loads(s)
                if isinstance(parsed, list):
                    return [str(x).strip() for x in parsed if str(x).strip()]
            except json.JSONDecodeError:
                pass
        return [x.strip() for x in re.split(r"[,;\s]+", s) if x.strip()]
    return [str(val).strip()]


def inspect_schema(records: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    col_types: dict[str, Counter[str]] = defaultdict(Counter)
    col_missing: Counter[str] = Counter()
    all_keys: set[str] = set()
    for rec in records:
        all_keys.update(rec.keys())
    for rec in records:
        for k in all_keys:
            if k not in rec or rec[k] is None or rec[k] == "" or rec[k] == []:
                col_missing[k] += 1
            if k in rec:
                col_types[k][type(rec[k]).__name__] += 1
    return {
        k: {
            "types": dict(col_types[k]),
            "missing_or_empty": col_missing[k],
            "present": len(records) - col_missing[k],
        }
        for k in sorted(all_keys)
    }


def main() -> None:
    train_records, train_errors = load_jsonl(DATASET_DIR / "train.jsonl")
    test_records, test_errors = load_jsonl(DATASET_DIR / "test.jsonl")
    manifest = json.loads((DATASET_DIR / "manifest.json").read_text(encoding="utf-8"))
    taxonomy = MitreTaxonomyV20_1(DEFAULT_STIX_PATH)

    all_records = train_records + test_records

    # Event ID duplicates
    train_ids = [r.get("event_id") for r in train_records]
    test_ids = [r.get("event_id") for r in test_records]
    train_id_counts = Counter(train_ids)
    test_id_counts = Counter(test_ids)
    dup_train_ids = {k: v for k, v in train_id_counts.items() if v > 1}
    dup_test_ids = {k: v for k, v in test_id_counts.items() if v > 1}
    overlap_ids = sorted(set(train_ids) & set(test_ids) - {None})

    # Exact text & template duplicates
    def text_key(r: dict[str, Any]) -> str:
        return str(r.get("text") or r.get("raw_event") or "").strip()

    train_texts = [text_key(r) for r in train_records]
    test_texts = [text_key(r) for r in test_records]
    train_hashes = Counter(hashlib.sha256(t.encode("utf-8")).hexdigest() for t in train_texts)
    test_hashes = Counter(hashlib.sha256(t.encode("utf-8")).hexdigest() for t in test_texts)
    exact_train_dups = sum(v - 1 for v in train_hashes.values() if v > 1)
    exact_test_dups = sum(v - 1 for v in test_hashes.values() if v > 1)
    exact_train_test_overlap = len(set(train_texts) & set(test_texts))

    train_templates = {normalize_template(t) for t in train_texts}
    test_templates = [normalize_template(t) for t in test_texts]
    test_template_overlap = sum(1 for tmpl in test_templates if tmpl in train_templates)

    tr_raw = {json.dumps(r.get("raw_event", {}), sort_keys=True) for r in train_records}
    te_raw = {json.dumps(r.get("raw_event", {}), sort_keys=True) for r in test_records}
    raw_overlap = len(tr_raw & te_raw)

    # Distributions
    source_dist = Counter(str(r.get("source", "<missing>")) for r in all_records)
    log_source_dist = Counter(str(r.get("log_source", "<missing>")) for r in all_records)
    severity_dist = Counter(str(r.get("severity", "<missing>")) for r in all_records)

    # MITRE ID validation across all records
    missing_mitre_rows = 0
    invalid_id_counts: Counter[str] = Counter()
    invalid_reason_counts: Counter[str] = Counter()
    valid_id_counts: Counter[str] = Counter()
    tactic_counts: Counter[str] = Counter()

    for r in all_records:
        tids = extract_technique_ids(r.get("attack_technique_id"))
        if not tids:
            missing_mitre_rows += 1
            continue
        for tid in tids:
            res = taxonomy.validate_id(tid)
            if res["valid"]:
                valid_id_counts[tid] += 1
                for tac in res["tactics"]:
                    tactic_counts[tac] += 1
            else:
                invalid_id_counts[tid] += 1
                invalid_reason_counts[res["reason"]] += 1

    report = {
        "counts": {
            "train_actual": len(train_records),
            "test_actual": len(test_records),
            "total_actual": len(all_records),
            "train_parse_errors": len(train_errors),
            "test_parse_errors": len(test_errors),
            "manifest": manifest,
            "manifest_sources_sum": sum(manifest.get("sources", {}).values()),
        },
        "schema_train": inspect_schema(train_records),
        "schema_test": inspect_schema(test_records),
        "duplicates": {
            "duplicate_event_ids_in_train": len(dup_train_ids),
            "duplicate_event_ids_in_test": len(dup_test_ids),
            "event_id_overlap_train_test": len(overlap_ids),
            "exact_text_duplicates_in_train": exact_train_dups,
            "exact_text_duplicates_in_test": exact_test_dups,
            "exact_text_overlap_train_test": exact_train_test_overlap,
            "near_dup_template_overlap_in_test": test_template_overlap,
            "unique_train_templates": len(train_templates),
            "unique_test_templates": len(set(test_templates)),
            "unique_raw_event_train": len(tr_raw),
            "unique_raw_event_test": len(te_raw),
            "raw_event_overlap_train_test": raw_overlap,
        },
        "distributions": {
            "source": dict(source_dist),
            "log_source": dict(log_source_dist),
            "severity": dict(severity_dist),
        },
        "mitre_v20_1_validation": {
            "rows_missing_technique_id": missing_mitre_rows,
            "unique_valid_ids": len(valid_id_counts),
            "total_valid_id_mentions": sum(valid_id_counts.values()),
            "unique_invalid_ids": len(invalid_id_counts),
            "total_invalid_id_mentions": sum(invalid_id_counts.values()),
            "invalid_reasons": dict(invalid_reason_counts),
            "invalid_ids_detail": dict(invalid_id_counts.most_common(30)),
            "resolved_tactic_distribution": dict(tactic_counts.most_common()),
        },
    }

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
