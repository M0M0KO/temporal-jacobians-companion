"""Check presence and readability of archived R inputs without processing records."""
import argparse
from pathlib import Path

REQUIRED = (
    "FETCH_MANIFEST.json", "a002/release.json", "a002/study.json",
    "a002/synthetic/recovery.json", "a002/inference/rashomon.json",
    "a002/jlens/summary.json", "a002/models/summary.json",
    "a002/report/gate_summary.json", "a002/report/gate_criteria.jsonl",
    "a003-development/recovery.json", "a003-development/controller-decision.json",
)
RECORDS = ("a002/jlens/records.jsonl", "a002/jlens/records.jsonl.gz")


def inspect(root):
    errors = []
    root = root.resolve()
    record = RECORDS[0] if (root / RECORDS[0]).exists() else RECORDS[1]
    for name in (*REQUIRED, record):
        path = root / name
        try:
            if not path.resolve().is_relative_to(root) or not path.is_file() or not path.stat().st_size:
                raise ValueError
            with path.open("rb"):
                pass
        except (OSError, ValueError):
            errors.append(name if name != RECORDS[1] else " or ".join(RECORDS))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frozen_results", type=Path)
    missing = inspect(parser.parse_args().frozen_results)
    for item in missing:
        print("Missing, empty or inaccessible:", item)
    if missing:
        raise SystemExit(1)
    print("12 input slots present. Verify provenance, hashes and permissions separately.")
