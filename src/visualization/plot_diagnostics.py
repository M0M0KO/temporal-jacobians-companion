"""Independent views of the released A002 cohort diagnostics."""
import sys
import matplotlib.pyplot as plt
from recovery import summarize


def draw(path):
    report = summarize()
    fig, axes = plt.subplots(2, 2, figsize=(10, 7), constrained_layout=True)
    ax, overlap, selection, ranks = axes.ravel()
    for i, (name, row) in enumerate(report["diagnostics"].items()):
        lo, hi = row["wilson95"]
        ax.plot([lo, hi], [i, i], color="#356883")
        ax.scatter(row["proportion"], i, color="#356883")
    ax.set_yticks(range(4), ["Exact dimension", "Exact rank", "Overlap ≥ 0.8", "Complete"])
    ax.set(xlim=(-.03, 1.03), title="1C   Diagnostic rates (95% Wilson intervals)")
    groups = report["by_true_dimension"]
    for d, rows in groups.items():
        overlap.scatter(rows["overlap"], [d] * len(rows["overlap"]), alpha=.45)
    overlap.axvline(.8, ls=":", color="black")
    overlap.set(yticks=list(groups), ylabel="True dimension", title="S2B   Output-influence overlap")
    for axis, key, title in [(selection, "selected_dimension", "S2C   Selected dimension"),
                             (ranks, "rank", "S2D   Recovered J-rank")]:
        levels = sorted({x for row in groups.values() for x in row[key]}, key=int)
        matrix = [[row[key].get(x, 0) for x in levels] for row in groups.values()]
        axis.imshow(matrix, cmap="Blues", aspect="auto", vmin=0, vmax=20)
        axis.set_xticks(range(len(levels)), levels)
        axis.set_yticks(range(len(groups)), list(groups))
        axis.set(title=title, ylabel="True dimension")
        for i, row in enumerate(matrix):
            for j, count in enumerate(row):
                axis.text(j, i, f"{count} ({count/sum(row):.0%})", ha="center", va="center",
                          color="white" if count > 10 else "black", fontsize=8)
    with open(path, "xb") as stream:
        fig.savefig(stream, format="svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    draw(sys.argv[1])
