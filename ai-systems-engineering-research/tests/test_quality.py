from ssdt import RequirementQualityAnalyzer

qa = RequirementQualityAnalyzer()


def test_good_requirement_passes():
    r = qa.analyze("R1", "The system shall deliver 11.2 kW at 120 V DC.")
    assert r.passed and r.issues == []


def test_ambiguous_and_escape_flagged():
    r = qa.analyze("R2", "The system should handle anomalies appropriately if possible.")
    kinds = {k for k, _ in r.issues}
    assert "escape_clause" in kinds and "weak_imperative" in kinds
    assert not r.passed


def test_missing_measurability():
    r = qa.analyze("R3", "The radiator shall reject excess heat.")
    assert ("not_measurable", "no quantitative criterion") in r.issues


def test_compound_detected():
    r = qa.analyze("R4", "The ECU shall verify data at 10 Hz and shall log 2 errors.")
    assert any(k == "compound" for k, _ in r.issues)
