"""Check an independently obtained snapshot without importing its code."""
import argparse
import hashlib
import json
from pathlib import Path


def verify(root):
    manifest = json.loads(Path(__file__).with_name("source.json").read_text())
    errors = []
    for name, expected in manifest["files"].items():
        source = root / name
        if not source.is_file():
            errors.append(f"Missing {name}")
        elif hashlib.sha256(source.read_bytes().replace(b"\r\n", b"\n")).hexdigest() != expected:
            errors.append(f"Changed {name}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Verified {len(manifest['files'])} source files against {manifest['revision']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    verify(parser.parse_args().root)
