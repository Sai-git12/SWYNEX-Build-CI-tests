from data.src.validator import validate_records

VALID_RECORD = {
    "run_id": "RUN-TEST-001",
    "stage": "processing",
    "status": "pending",
    "duration_seconds": 41,
    "version": "Version 1",
}


def test_normal_input():
    assert validate_records([VALID_RECORD]) == []


def test_missing_input():
    record = VALID_RECORD.copy()
    record["status"] = ""
    errors = validate_records([record])
    assert any("Missing status" in error for error in errors)


def test_negative_duration():
    record = VALID_RECORD.copy()
    record["duration_seconds"] = -5
    errors = validate_records([record])
    assert any("must be positive" in error for error in errors)
