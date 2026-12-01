"""Convert CSV files to JSON."""

import csv
import json


def csv_to_json(csv_path, json_path=None, indent=2):
    """Read a CSV file and convert it to JSON.

    Each CSV row becomes a dictionary keyed by the header row.

    Args:
        csv_path: Path to the input CSV file.
        json_path: Optional path to write the JSON output. If omitted,
            no file is written.
        indent: Indentation level for the JSON output.

    Returns:
        The list of row dictionaries.
    """
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    if json_path:
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=indent, ensure_ascii=False)

    return rows


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python csv_to_json.py <input.csv> [output.json]")
        sys.exit(1)

    data = csv_to_json(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(data, indent=2, ensure_ascii=False))
