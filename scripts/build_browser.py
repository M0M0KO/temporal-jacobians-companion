"""Validate the frozen aggregate tables and rebuild the offline page (standard library)."""

import csv
import json
import math
import os
import tempfile
from pathlib import Path
from statistics import NormalDist


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source-data"
TABLES = {
    "exact": "figure2a_recovery_rates.csv",
    "cohorts": "figure3a_3b_a002_cohort_metrics.csv",
    "human": "figure4b_architecture_equivalence.csv",
}
DIMENSIONS = (1, 2, 4)
EXACT = "Exact known system"
FITTED = "Trained-model recovery"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read_table(name):
    with (SOURCE / name).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        require(fields and len(set(fields)) == len(fields), f"Missing or duplicate headers in {name}")
        rows = list(reader)
        require(all(None not in row and all(v and v == v.strip() for v in row.values()) for row in rows),
                f"Empty, padded or misaligned fields in {name}")
        return rows


def numbers(row, *fields):
    values = tuple(float(row[k]) for k in fields)
    require(all(map(math.isfinite, values)), f"Nonfinite value in {fields}")
    return values


def check_rate(row):
    # Match the original two-sided 95% Wilson intervals, with no continuity correction.
    n, k = int(row["total"]), int(row["successes"])
    require(n > 0 and 0 <= k <= n, "Invalid recovery count")
    p = k / n
    z = NormalDist().inv_cdf(.975)
    center = (p + z*z/(2*n)) / (1 + z*z/n)
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
    observed = numbers(row, "estimate", "ci_low", "ci_high")
    expected = (p, center - half, center + half)
    require(all(abs(x-y) < 1e-12 for x, y in zip(observed, expected)), "Inconsistent Wilson interval")
    return k, n


def check_recovery(data, benchmark):
    rates = {}
    for row in data["exact"]:
        key = row["condition"], int(row["true_dimension"])
        require(key not in rates, "Duplicate condition and dimension")
        rates[key] = check_rate(row)
    require(set(rates) == {(c, d) for c in (EXACT, FITTED) for d in DIMENSIONS},
            "Expected both conditions for dimensions 1, 2 and 4")

    cohorts = {d: {} for d in DIMENSIONS}
    for row in data["cohorts"]:
        d, rep = int(row["true_dimension"]), int(row["replicate"])
        require(row["study"] == "A002 confirmatory" and d in cohorts and rep not in cohorts[d],
                "Unexpected study, dimension or duplicate replicate")
        overlap, r2, sign, error = numbers(row, "output_influence_overlap", "finite_effect_r2",
                                           "finite_sign_accuracy", "finite_prediction_error")
        require(0 <= overlap <= 1 and .80 <= r2 <= 1 and .90 <= sign <= 1,
                "Perturbation checks or overlap differ from the frozen study")
        require(abs(error - max(1-r2, math.ulp(1.0))) < 1e-12, "Inconsistent perturbation error")
        recovered = (abs(int(row["selected_minimal_dimension"]) - d) <= 1
                     and abs(int(row["recovered_j_rank"]) - d) <= 1 and overlap >= .8)
        require(row["complete_recovery"] == str(recovered).upper(), "Inconsistent recovery flag")
        cohorts[d][rep] = recovered

    require(benchmark["all_finite_r2_pass"] and benchmark["all_finite_sign_pass"],
            "Conflicting perturbation summary")
    for d, records in cohorts.items():
        recovered, count = rates[FITTED, d]
        require(set(records) == set(range(count)) and sum(records.values()) == recovered,
                f"Fitted records disagree with aggregate for dimension {d}")
        saved, = benchmark["learned_by_dimension"][str(d)]
        require(saved["true_dimension"] == d and saved["condition"] == FITTED
                and check_rate(saved) == (recovered, count), f"Summary mismatch for dimension {d}")
    for condition, prefix in [(EXACT, "exact"), (FITTED, "learned")]:
        for index, key in enumerate(("recovered", "total")):
            require(sum(rates[condition, d][index] for d in DIMENSIONS) == benchmark[f"{prefix}_{key}"],
                    f"Incorrect {prefix} {key}")


def check_human(rows, human):
    expected = {f"{arch}_h{size}" for arch in ("gru", "rnn", "switching_gru")
                for size in (1, 2, 3, 4, 6, 8, 12, 16)}
    require(human["participants"] == 109 and human["common_events"] == 73219, "Wrong event set")
    for row in rows:
        spec = row["specification"]
        require(spec in expected and spec == f"{row['architecture']}_h{row['hidden_dimension']}",
                "Unexpected or duplicate architecture specification")
        expected.remove(spec)
        estimate, lo, hi = numbers(row, "estimate", "ci_low", "ci_high")
        require(lo <= estimate <= hi and float(row["confidence_level"]) == .90
                and int(row["bootstrap_replicates"]) == 2000 and float(row["equivalence_margin"]) == .005
                and int(row["n_participants"]) == human["participants"], f"Invalid interval for {spec}")
        # A passing interval is necessary but not sufficient for the original decision.
        require(row["equivalent"] in ("TRUE", "FALSE")
                and (row["equivalent"] == "FALSE" or (-.005 <= lo and hi <= .005)),
                f"Invalid archived decision for {spec}")
    require(not expected, "Missing architecture specifications")
    require(sum(r["equivalent"] == "TRUE" for r in rows) == human["equivalent_architecture_ensembles"],
            "Incorrect archived equivalence count")
    best = min(rows, key=lambda r: float(r["estimate"]))
    saved = human["best_architecture_ensemble"]
    require(best["specification"] == saved["specification"]
            and all(float(best[k]) == saved[k] for k in ("estimate", "ci_low", "ci_high")),
            "Best specification differs from archived summary")


def validated_data():
    data = {key: read_table(name) for key, name in TABLES.items()}
    summary = json.loads((SOURCE / "analysis_summary.json").read_text(encoding="utf-8-sig"))
    check_recovery(data, summary["synthetic"])
    check_human(data["human"], summary["human_prediction"])
    data["humanEvents"] = summary["human_prediction"]["common_events"]
    return data


def embedded_data():
    data = validated_data()
    return json.dumps(data, separators=(",", ":"), ensure_ascii=True).replace("<", r"\u003c")


def build():
    token = "__PUBLIC_FROZEN_TABLES__"
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    require(template.count(token) == 1, "Expected one embedding marker")
    page = template.replace(token, embedded_data())
    target = ROOT / "index.html"
    fd, path = tempfile.mkstemp(dir=ROOT, prefix=".index-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as output:
            output.write(page)
        os.chmod(path, 0o644)
        os.replace(path, target)
    finally:
        Path(path).unlink(missing_ok=True)


if __name__ == "__main__":
    build()
