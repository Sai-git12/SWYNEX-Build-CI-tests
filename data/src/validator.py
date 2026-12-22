import csv
import json
import sys

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def validate_records(records):
    errors = []
    seen_ids = set()

    if not records:
        return ["Input contains no records"]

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


def load_records(file_path):
    if file_path.endswith(".csv"):
        with open(file_path, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    if file_path.endswith(".json"):
        with open(file_path, encoding="utf-8") as file:
            return json.load(file)

    raise ValueError("Only CSV and JSON files are supported")


if __name__ == "__main__":
    records = load_records(sys.argv[1])
    errors = validate_records(records)

    if errors:
        print("\n".join(errors))
        sys.exit(1)

    print(f"PASS: {len(records)} records validated successfully")
