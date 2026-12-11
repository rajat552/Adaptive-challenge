#!/usr/bin/env python3
"""MITRE ATT&CK Enterprise v20.1 STIX Taxonomy Validator.

Validates technique and sub-technique IDs against the pinned official STIX 2.1
bundle (enterprise-attack-20.1.json), resolves associated tactics, and rejects
missing, deprecated (x_mitre_deprecated), or revoked IDs.

Attribution Notice:
MITRE ATT&CK® and ATT&CK® are registered trademarks of The MITRE Corporation.
Source data: https://github.com/mitre-attack/attack-stix-data (Apache-2.0 / MITRE TOU).
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


DEFAULT_STIX_PATH = Path("data/taxonomy/enterprise-attack-20.1.json")

TACTIC_DISPLAY_NAMES: dict[str, str] = {}


@dataclass(frozen=True)
class TechniqueEntry:
    attack_id: str
    name: str
    is_subtechnique: bool
    tactics: tuple[str, ...]
    deprecated: bool
    revoked: bool


class MitreTaxonomyV20_1:
    """In-memory index of MITRE ATT&CK Enterprise v20.1 attack-patterns."""

    def __init__(self, stix_path: Path = DEFAULT_STIX_PATH) -> None:
        self.stix_path = stix_path
        self.techniques: dict[str, TechniqueEntry] = {}
        self.spec_version: str = ""
        self._load()

    def _load(self) -> None:
        with self.stix_path.open("r", encoding="utf-8") as fh:
            bundle = json.load(fh)

        self.spec_version = bundle.get("spec_version", "unknown")
        self.tactics: dict[str, str] = {}
        for obj in bundle.get("objects", []):
            if obj.get("type") == "x-mitre-tactic":
                short = obj.get("x_mitre_shortname")
                name = obj.get("name")
                if short and name:
                    self.tactics[short] = name

        for obj in bundle.get("objects", []):
            if obj.get("type") != "attack-pattern":
                continue

            attack_id = None
            for ref in obj.get("external_references", []):
                if ref.get("source_name") == "mitre-attack" and ref.get("external_id"):
                    attack_id = ref["external_id"].strip()
                    break

            if not attack_id:
                continue

            tactics: list[str] = []
            for phase in obj.get("kill_chain_phases", []):
                if phase.get("kill_chain_name") == "mitre-attack":
                    short = phase.get("phase_name", "")
                    tactics.append(self.tactics.get(short, short))

            self.techniques[attack_id] = TechniqueEntry(
                attack_id=attack_id,
                name=obj.get("name", ""),
                is_subtechnique=bool(obj.get("x_mitre_is_subtechnique", "." in attack_id)),
                tactics=tuple(dict.fromkeys(tactics)),
                deprecated=bool(obj.get("x_mitre_deprecated", False)),
                revoked=bool(obj.get("revoked", False)),
            )

    def validate_id(self, attack_id: str) -> dict[str, Any]:
        """Validate a single MITRE ATT&CK technique or sub-technique ID."""
        entry = self.techniques.get(attack_id)
        if entry is None:
            return {
                "id": attack_id,
                "valid": False,
                "reason": "missing_from_v20_1",
                "tactics": [],
            }
        if entry.revoked:
            return {
                "id": attack_id,
                "valid": False,
                "reason": "revoked",
                "name": entry.name,
                "tactics": list(entry.tactics),
            }
        if entry.deprecated:
            return {
                "id": attack_id,
                "valid": False,
                "reason": "deprecated",
                "name": entry.name,
                "tactics": list(entry.tactics),
            }
        if entry.is_subtechnique:
            parent_id = attack_id.split(".", 1)[0]
            parent = self.techniques.get(parent_id)
            if parent is None or parent.revoked or parent.deprecated:
                return {
                    "id": attack_id,
                    "valid": False,
                    "reason": "invalid_parent_technique",
                    "name": entry.name,
                    "tactics": list(entry.tactics),
                }

        return {
            "id": attack_id,
            "valid": True,
            "reason": "active",
            "name": entry.name,
            "is_subtechnique": entry.is_subtechnique,
            "tactics": list(entry.tactics),
        }

    def validate_many(self, attack_ids: list[str]) -> dict[str, Any]:
        results = [self.validate_id(tid) for tid in attack_ids]
        valid_ids = [r["id"] for r in results if r["valid"]]
        invalid = [r for r in results if not r["valid"]]
        tactics: list[str] = []
        for r in results:
            if r["valid"]:
                for t in r["tactics"]:
                    if t not in tactics:
                        tactics.append(t)
        return {
            "valid_ids": valid_ids,
            "invalid": invalid,
            "resolved_tactics": tactics or ["None"],
            "all_valid": len(invalid) == 0,
        }

    def summary(self) -> dict[str, int]:
        active = [t for t in self.techniques.values() if not t.deprecated and not t.revoked]
        deprecated = [t for t in self.techniques.values() if t.deprecated]
        revoked = [t for t in self.techniques.values() if t.revoked]
        subtechniques = [t for t in active if t.is_subtechnique]
        return {
            "total_attack_patterns": len(self.techniques),
            "active_total": len(active),
            "active_techniques": len(active) - len(subtechniques),
            "active_subtechniques": len(subtechniques),
            "deprecated": len(deprecated),
            "revoked": len(revoked),
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate MITRE ATT&CK IDs against Enterprise v20.1.")
    parser.add_argument("--stix", type=Path, default=DEFAULT_STIX_PATH, help="Path to enterprise-attack-20.1.json")
    parser.add_argument("ids", nargs="*", help="Optional technique IDs to validate")
    args = parser.parse_args()

    taxonomy = MitreTaxonomyV20_1(args.stix)
    output: dict[str, Any] = {"taxonomy_summary": taxonomy.summary()}
    if args.ids:
        output["validation"] = taxonomy.validate_many(args.ids)
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
