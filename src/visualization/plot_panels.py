"""Independent redraw of four panels from the three public aggregate tables."""

import argparse
from pathlib import Path

import matplotlib
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter

from build_browser import DIMENSIONS, EXACT, FITTED, validated_data


COLORS = ("#1B6579", "#BC472B", "#7662A5")
INK = "#233F47"


def draw(data):
    fig, axes = plt.subplot_mosaic([["rates", "human"], ["error", "human"], ["sign", "human"]],
                                   figsize=(11, 10), layout="constrained")
    fig.get_layout_engine().set(wspace=.05, hspace=.04)
    for axis in axes.values():
        axis.spines[["top", "right"]].set_visible(False)
        axis.tick_params(length=3)
        axis.grid(axis="x" if axis is axes["human"] else "y", color="#E1E8E8", linewidth=.6)
        axis.set_axisbelow(True)

    rates = axes["rates"]
    rates.set_title("2a    Generator recovery", loc="left")
    rates.axhline(.8, color=INK, linestyle=":", linewidth=.9)
    for i, condition in enumerate((EXACT, FITTED)):
        rows = sorted((r for r in data["exact"] if r["condition"] == condition),
                      key=lambda r: int(r["true_dimension"]))
        x = [j + (i-.5)*.18 for j in range(len(rows))]
        rates.vlines(x, [float(r["ci_low"]) for r in rows], [float(r["ci_high"]) for r in rows],
                     color=COLORS[i], linewidth=1.8)
        rates.scatter(x, [float(r["estimate"]) for r in rows], color=COLORS[i],
                      marker=["o", "s"][i], label=["Exact", "Fitted"][i])
    rates.set(xticks=range(3), xticklabels=DIMENSIONS, xlabel="True latent dimension",
              ylabel="Recovery (95% Wilson CI)", xlim=(-.45, 2.45), ylim=(-.05, 1.05))
    rates.yaxis.set_major_formatter(PercentFormatter(1))
    rates.legend(loc="center right", frameon=False, fontsize=9)

    error, sign = axes["error"], axes["sign"]
    error.set_title("3a    Perturbation prediction", loc="left")
    sign.set_title("3b    Direction of finite effects", loc="left")
    error.axvline(.8, color=INK, linestyle=":", linewidth=.9)
    sign.axhline(.90, color=INK, linestyle=":", linewidth=.9)
    for i, d in enumerate(DIMENSIONS):
        rows = sorted((r for r in data["cohorts"] if int(r["true_dimension"]) == d),
                      key=lambda r: int(r["replicate"]))
        for flag, marker in [("FALSE", "o"), ("TRUE", "^")]:
            group = [r for r in rows if r["complete_recovery"] == flag]
            error.scatter([float(r["output_influence_overlap"]) for r in group],
                          [float(r["finite_prediction_error"]) for r in group], marker=marker,
                          color=COLORS[i], edgecolor=INK, linewidth=.4, alpha=.85,
                          label=f"d = {d}" if flag == "FALSE" else None)
        y = [float(r["finite_sign_accuracy"]) for r in rows]
        sign.boxplot(y, positions=[i], widths=.45, showfliers=False,
                     medianprops={"color": INK}, boxprops={"color": COLORS[i]})
        x = [i + .24*((j+.5)/len(rows) - .5) for j in range(len(rows))]
        sign.scatter(x, y, s=15, color=COLORS[i], zorder=3)
    error.set(xlim=(-.02, 1.02), yscale="log", xlabel="Output-influence overlap",
              ylabel="Prediction error (1 − R²)")
    error.legend(framealpha=1, edgecolor="none", ncol=3, loc="upper right", fontsize=8, handletextpad=0,
                 columnspacing=.8, title="Triangle = complete recovery", title_fontsize=8)
    sign.set(xticks=range(3), xticklabels=DIMENSIONS, ylim=(.79, 1.005),
             xlabel="True latent dimension", ylabel="Sign accuracy")
    sign.set_yticks([.8, .85, .90, .95, 1.])
    sign.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))

    human = axes["human"]
    human.set_title("4b    Behavioural prediction", loc="left")
    rows = sorted(data["human"], key=lambda r: float(r["estimate"]))
    human.axvspan(-.005, .005, color="#D1E6DD", label="Equivalence band")
    human.axvline(0, color=INK, linewidth=.8)
    colors = dict(zip(("gru", "switching_gru", "rnn"), COLORS))
    for i, row in enumerate(rows):
        color = colors[row["architecture"]]
        human.hlines(i, float(row["ci_low"]), float(row["ci_high"]), color=color, linewidth=1.8)
        human.scatter(float(row["estimate"]), i, color=color, s=22)
    human.set(yticks=range(len(rows)), yticklabels=[r["specification"] for r in rows],
              ylim=(len(rows)-.35, -.65), xlabel="Excess log loss vs GRU-64 (nats/event, 90% CI)")
    human.legend(loc="upper right", frameon=False)
    return fig


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New SVG file")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".svg":
        parser.error("Choose an .svg output")
    matplotlib.use("Agg")
    with plt.rc_context({"svg.fonttype": "none", "svg.hashsalt": "temporal-jacobians",
                         "axes.titleweight": "bold", "axes.titlecolor": INK, "font.size": 10}):
        figure = draw(validated_data())
        with args.output.open("xb") as stream:
            figure.savefig(stream, format="svg", metadata={"Date": None})
        plt.close(figure)
