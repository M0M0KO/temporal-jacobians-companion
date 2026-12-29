"""Verify public panel inputs or all tables in an authorized export, offline."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PUBLIC = ("figure2a_recovery_rates.csv", "figure3a_3b_a002_cohort_metrics.csv",
          "figure4b_architecture_equivalence.csv")


def verify(root=None):
    hashes = json.loads((HERE / "tables.json").read_text())
    if len(hashes) != 13:
        raise ValueError("Expected thirteen historical tables")
    files = {name: HERE.parent / "source-data" / name for name in PUBLIC}
    if root is not None:
        files.update({name: root / name for name in hashes})
    for name, path in files.items():
        key = name if name in hashes else "manuscript/source-data/" + name
        if not path.is_file():
            raise ValueError(f"Missing {name}")
        digest = hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        if digest != hashes[key]:
            raise ValueError(f"Unexpected contents: {name}")
    print(f"Verified {len(files)} tables including three public copies")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?")
    verify(parser.parse_args().root)
