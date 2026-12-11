from scripts.validate_mitre_ids import DEFAULT_STIX_PATH, MitreTaxonomyV20_1

TAX = MitreTaxonomyV20_1(DEFAULT_STIX_PATH)


def test_taxonomy_has_15_tactics():
    assert len(TAX.tactics) == 15
    assert "Stealth" in TAX.tactics.values()
    assert "Defense Impairment" in TAX.tactics.values()


def test_active_vs_revoked_and_missing_ids():
    active = TAX.validate_id("T1003.001")
    assert active["valid"] is True
    assert "Credential Access" in active["tactics"]

    revoked = TAX.validate_id("T1562.001")
    assert revoked["valid"] is False
    assert revoked["reason"] == "revoked"

    missing = TAX.validate_id("T9999.999")
    assert missing["valid"] is False
    assert missing["reason"] == "missing_from_v20_1"
