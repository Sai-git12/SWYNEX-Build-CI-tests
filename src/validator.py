REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def validate_records(records):
    errors = []

    if not records:
        return ["Input contains no records"]

    seen_ids = set()

    for row_number, record in enumerate(records, start=1):
        for field in REQUIRED_FIELDS:
            if field not in record or str(record[field]).strip() == "":
                errors.append(f"Row {row_number}: Missing {field}")

        run_id = record.get("run_id", "")

        if run_id:
            if run_id in seen_ids:
                errors.append(f"Row {row_number}: Duplicate run_id")
            seen_ids.add(run_id)

        try:
            duration = int(record.get("duration_seconds", ""))
            if duration <= 0:
                errors.append(
                    f"Row {row_number}: duration_seconds must be positive"
                )
        except (ValueError, TypeError):
            errors.append(
                f"Row {row_number}: duration_seconds must be numeric"
            )

    return errors
