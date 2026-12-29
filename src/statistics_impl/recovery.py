"""Reconstruct fitted recovery from cohort criteria and check published intervals."""
import json
import math
from collections import Counter
from statistics import NormalDist
from build_browser import DIMENSIONS, FITTED, validated_data


def interval(values):
    k, n = sum(values), len(values)
    z = NormalDist().inv_cdf(.975)
    p = k / n
    centre = (p + z*z/(2*n)) / (1 + z*z/n)
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
    return {"count": k, "n": n, "proportion": p, "wilson95": [centre-half, centre+half]}


def diagnostics(rows):
    return {
        "exact_dimension": interval([r["selected_minimal_dimension"] == r["true_dimension"] for r in rows]),
        "exact_rank": interval([r["recovered_j_rank"] == r["true_dimension"] for r in rows]),
        "overlap_at_least_0.8": interval([float(r["output_influence_overlap"]) >= .8 for r in rows]),
        "complete": interval([r["complete_recovery"] == "TRUE" for r in rows]),
    }


def summarize():
    data = validated_data()  # Includes all six Wilson intervals and replicate checks.
    counts, distributions = {}, {}
    for d in DIMENSIONS:
        rows = [r for r in data["cohorts"] if int(r["true_dimension"]) == d]
        distributions[d] = {
            "overlap": [float(r["output_influence_overlap"]) for r in rows],
            "selected_dimension": dict(Counter(r["selected_minimal_dimension"] for r in rows)),
            "rank": dict(Counter(r["recovered_j_rank"] for r in rows)),
        }
        count = sum(abs(int(r["selected_minimal_dimension"]) - d) <= 1
                    and abs(int(r["recovered_j_rank"]) - d) <= 1
                    and float(r["output_influence_overlap"]) >= .8 for r in rows)
        saved, = [r for r in data["exact"] if r["condition"] == FITTED
                  and int(r["true_dimension"]) == d]
        if count != int(saved["successes"]) or len(rows) != int(saved["total"]):
            raise ValueError(f"Recovery mismatch for dimension {d}")
        counts[d] = {"successes": count, "total": len(rows), "rate": count / len(rows)}
    inside = [r["specification"] for r in data["human"]
              if -.005 <= float(r["ci_low"]) <= float(r["ci_high"]) <= .005]
    return {"fitted_recovery": counts, "diagnostics": diagnostics(data["cohorts"]),
            "by_true_dimension": distributions, "intervals_checked": len(data["human"]),
            "intervals_within_margin_only": inside}


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
