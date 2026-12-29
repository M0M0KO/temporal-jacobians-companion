"""Generate diagnostics from the public A002 cohort rows only."""
import csv
from collections import Counter
from pathlib import Path
import sys

from build_browser import DIMENSIONS, validated_data
from recovery import interval


def export(folder):
    rows = validated_data()["cohorts"]
    folder.mkdir(exist_ok=False)
    tables = {key: [] for key in ("dimension", "rank", "overlap", "components", "recovery")}
    for d in DIMENSIONS:
        group = sorted((r for r in rows if int(r["true_dimension"]) == d),
                       key=lambda r: int(r["replicate"]))
        for key, field in [("dimension", "selected_minimal_dimension"), ("rank", "recovered_j_rank")]:
            for value, n in sorted(Counter(int(r[field]) for r in group).items()):
                tables[key].append({"true_dimension": d, field: value, "cohorts": n,
                                    "proportion": n / len(group)})
        for r in group:
            tables["overlap"].append({key: r[key] for key in (
                "true_dimension", "replicate", "output_influence_overlap", "complete_recovery")})
        criteria = {
            "Complete recovery": lambda r: r["complete_recovery"] == "TRUE",
            "Exact recovered J-rank": lambda r: int(r["recovered_j_rank"]) == d,
            "Exact selected dimension": lambda r: int(r["selected_minimal_dimension"]) == d,
            "Finite R2 >= 0.8": lambda r: float(r["finite_effect_r2"]) >= .8,
            "Overlap >= 0.8": lambda r: float(r["output_influence_overlap"]) >= .8,
            "Sign accuracy >= 0.9": lambda r: float(r["finite_sign_accuracy"]) >= .9,
        }
        for label, passes in criteria.items():
            result = interval([passes(r) for r in group])
            lo, hi = result["wilson95"]
            row = dict(study="A002 confirmatory", true_dimension=d, component=label,
                       successes=result["count"], total=len(group), estimate=result["proportion"],
                       ci_low=0 if result["count"] == 0 else lo,
                       ci_high=1 if result["count"] == len(group) else hi)
            tables["components"].append(row)
            if label == "Complete recovery":
                tables["recovery"].append({k: v for k, v in row.items() if k != "component"})
    for name, values in tables.items():
        with (folder / f"{name}.csv").open("x", encoding="utf8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(values[0]))
            writer.writeheader()
            writer.writerows(values)


if __name__ == "__main__":
    export(Path(sys.argv[1]))
