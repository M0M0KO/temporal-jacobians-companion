"""Check archived statistical summaries against the released panel tables."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(test, message):
    if not test:
        raise ValueError(message)


def check(original):
    folder = original / "manuscript/statistics"
    files = {}
    for name, digest in json.loads((ROOT / "configs/study/statistics.json").read_text()).items():
        raw = (folder / name).read_bytes().replace(b"\r\n", b"\n")
        require(hashlib.sha256(raw).hexdigest() == digest, "Unexpected archive file: " + name)
        files[name] = raw.decode("utf-8")
    summary = json.loads(files["analysis_summary.json"])
    report = files["analysis_validation.txt"].splitlines()
    stats = list(csv.DictReader(io.StringIO(files["statistical_summary.csv"])))

    def metric(label):
        hits = [s for s in stats if s["metric"] == label]
        require(len(hits) == 1, "Missing or duplicate metric: " + label)
        return hits[0]

    def panel(name):
        with (ROOT / "data/panels" / name).open(encoding="utf-8") as stream:
            return list(csv.DictReader(stream))

    rates = panel("figure2a_recovery_rates.csv")
    require(len(rates) == 6, "Unexpected number of recovery rows")
    for key, label in (("exact", "Exact known system"), ("learned", "Trained-model recovery")):
        group = [r for r in rates if r["condition"] == label]
        require({r["true_dimension"] for r in group} == {"1", "2", "4"}, label)
        for r in group:
            row = metric(label + " true dimension " + r["true_dimension"])
            require((row["numerator"], row["denominator"]) == (r["successes"], r["total"]), label)
        n = sum(int(r["successes"]) for r in group)
        d = sum(int(r["total"]) for r in group)
        require((n, d) == (summary["synthetic"][key+"_recovered"], summary["synthetic"][key+"_total"]), key)
        require(f"A002 {key} recovery: {n}/{d}" in report, key)

    models = panel("figure4b_architecture_equivalence.csv")
    require(len(models) == len({r["specification"] for r in models}) == 24, "Architecture grid")
    human = summary["human_prediction"]
    count = 0
    for model in models:
        require(int(model["n_participants"]) == human["participants"], "Participant count")
        lo, mid, hi = [float(model[k]) for k in ("ci_low", "estimate", "ci_high")]
        require(lo <= mid <= hi and float(model["equivalence_margin"]) == 0.005, "Interval")
        inside = lo > -0.005 and hi < 0.005
        require(model["equivalent"] == str(inside).upper(), "Equivalence flag")
        count += inside
    best = min(models, key=lambda m: float(m["estimate"]))
    row = metric(best["specification"] + " minus 64-unit GRU success log loss")
    require(best["specification"] == human["best_architecture_ensemble"]["specification"], "Best model")
    for field in ("estimate", "ci_low", "ci_high"):
        require(float(best[field]) == float(row[field]) == human["best_architecture_ensemble"][field], field)
    require(int(metric("common outer-test events")["estimate"]) == human["common_events"], "Events")
    require(int(metric("records")["estimate"]) == summary["human_jlens"]["records"], "Record total")
    require(count == human["equivalent_architecture_ensembles"], "Equivalence count")
    require(f"Human architecture ensembles equivalent: {count}/24" in report, "Validation count")
    dev = summary["a003_development"]
    require(dev["publication_evidence"] is False and dev["decision"] == "REJECT", "A003 scope")
    require((dev["recovered"], dev["total"]) == (0, 9) and "A003 development recovery: 0/9" in report, "A003")
    require(f"J-lens records: {summary['human_jlens']['records']}" in report, "Record count")
    print("Six recovery rows, 24 equivalence flags and the best-model interval agree. A003 remains separate.")
    print("Archive summary consistency only. No participant records or models were processed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    check(parser.parse_args().original)
