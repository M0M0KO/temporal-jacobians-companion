"""Independent Figure 2A redraw, with optional authorized frozen tables."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HASHES = json.loads((ROOT / "configs/study/tables.json").read_text())
ARCH = {"gru": "GRU", "rnn": "RNN", "switching_gru": "Switching GRU"}
WIDTHS = (1, 2, 3, 4, 6, 8, 12, 16)


def load(folder, name):
    data = (folder / name).read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != HASHES["manuscript/source-data/" + name]:
        raise ValueError("Unexpected frozen input: " + name)
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def scores(original=None):
    rows = load(ROOT / "data/panels", "figure4b_architecture_equivalence.csv")
    delta = {(r["architecture"], int(r["hidden_dimension"])): float(r["estimate"]) for r in rows}
    if len(rows) != 24 or set(delta) != {(a, w) for a in ARCH for w in WIDTHS}:
        raise ValueError("Incomplete architecture grid")
    if original is None:
        return delta, {"GRU-64": 0.0}
    folder = original / "manuscript/source-data"
    means = load(folder, "figure4a_capacity_mean_loss.csv")
    refs = load(folder, "figure4a_reference_mean_loss.csv")
    levels = {(r["architecture"], int(r["hidden_dimension"])): float(r["mean_success_log_loss"])
              for r in means}
    baselines = {r["specification"]: float(r["mean_success_log_loss"]) for r in refs}
    if set(levels) != set(delta) or set(baselines) != {"gru64", "logistic_history"}:
        raise ValueError("Incompatible reference data")
    for key in levels:
        if not math.isclose(levels[key] - baselines["gru64"], delta[key], rel_tol=0, abs_tol=1e-10):
            raise ValueError("Loss contrast differs for " + str(key))
    return levels, {"GRU-64": baselines["gru64"], "Logistic history": baselines["logistic_history"]}


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", type=Path, help="Authorized original project root")
    parser.add_argument("--out", required=True, type=Path, help="New PNG path")
    args = parser.parse_args()
    data, refs = scores(args.original)
    if args.original and (args.out.resolve().is_relative_to(ROOT) or
                          args.out.resolve().is_relative_to(args.original.resolve())):
        parser.error("Write original-data outputs outside both repositories")
    fig, ax = plt.subplots(figsize=(7.5, 4.5), layout="constrained")
    for (key, label), color in zip(ARCH.items(), ("#2068a2", "#bf4628", "#27765b")):
        ax.plot(WIDTHS, [data[key, w] for w in WIDTHS], "o-", color=color, label=label)
    for (name, value), style in zip(refs.items(), ("--", ":")):
        ax.axhline(value, color="#444444", linestyle=style, label=name)
    ax.set(xticks=WIDTHS, xlabel="Hidden units", title="Held-participant prediction",
           ylabel="Mean log loss (nats/event)" if args.original else "Excess log loss vs GRU-64 (nats/event)")
    ax.legend(frameon=False)
    with args.out.open("xb") as output:
        fig.savefig(output, format="png", dpi=200)
    print("24 absolute losses checked against contrasts" if args.original else "24 reference-relative losses")


if __name__ == "__main__":
    main()
