import hashlib
import json
from pathlib import Path


def test_locked_eval_250_integrity_and_zero_train_overlap():
    eval_path = Path("data/processed/eval_250.jsonl")
    hashes_path = Path("data/processed/eval_250_hashes.json")
    train_path = Path("data/processed/train_non_overlapping_templates.jsonl")

    manifest = json.loads(hashes_path.read_text(encoding="utf-8"))
    actual_sha = hashlib.sha256(eval_path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
    assert actual_sha == manifest["eval_file_sha256"]

    eval_rows = [json.loads(l) for l in eval_path.open(encoding="utf-8") if l.strip()]
    assert len(eval_rows) == 250
    assert any(r["eval_id"] == "ALT-23DCCC6A" for r in eval_rows)

    train_rows = [json.loads(l) for l in train_path.open(encoding="utf-8") if l.strip()]
    eval_prompts = {r["prompt"] for r in eval_rows}
    assert all(r["prompt"] not in eval_prompts for r in train_rows)
