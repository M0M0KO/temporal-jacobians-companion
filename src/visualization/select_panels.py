"""Select axes from the original plotting functions in a prepared native directory."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt

def render(native, target):
    sys.path[:0] = [str(native), str(native / "scripts")]
    from build_browser import validated_data
    from plot_panels import draw
    from plot_diagnostics import draw as diagnostics
    target.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"svg.hashsalt": "jacobian-display", "svg.fonttype": "none"})
    for number, indices, labels in [
        ("1", [2, 3], ["1A    Perturbation prediction", "1B    Direction accuracy"]),
        ("2", [1], ["2B    Behavioural equivalence"]),
        ("S2", [0], ["S2A    Generator recovery"]),
    ]:
        fig = draw(validated_data())
        axes = list(fig.axes)
        for i, ax in enumerate(axes):
            if i not in indices:
                ax.remove()
        fig.set_layout_engine(None)
        fig.set_size_inches(7.5, 7 if number != "S2" else 4.4)
        for j, i in enumerate(indices):
            ax = axes[i]
            ax.set_title(labels[j], loc="left")
            ax.set_position([.2, .6 - .48*j, .75, .32] if len(indices)==2 else [.25, .16, .69, .73])
        fig.savefig(target / ("Figure_" + number + ".svg"), bbox_inches="tight", metadata={"Date": None})
        plt.close(fig)
    diagnostics(target / "diagnostics.svg")


if __name__ == "__main__":
    render(Path(sys.argv[1]).resolve(), Path(sys.argv[2]))
