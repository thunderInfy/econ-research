"""Draw the limiting firm counts for pure invoice teams in Proposition 4."""

from itertools import pairwise
from pathlib import Path

from crossover import benchmark


def diagram():
    """Return (firm count, left, right) steps and the point at twice s_1."""
    cutoffs = [float(benchmark(k)) for k in range(1, 5)]
    end = 1_500_000
    if not cutoffs[-1] < end < float(benchmark(5)):
        raise ValueError("the plot must end strictly inside the five-firm interval")
    steps = [(n, lo, hi) for n, (lo, hi) in enumerate(pairwise([0, *cutoffs, end]), 1)]
    x = 2 * cutoffs[0]
    return steps, (x, next(n for n, lo, hi in steps if lo < x < hi))


def plot(output=Path(__file__).with_name("counts.pdf")):
    import matplotlib.pyplot as plt

    steps, marker = diagram()
    edges = [0] + [right for _, _, right in steps]
    ink, slate = "#182a36", "#354550"
    blue, rust = "#006887", "#ab4116"
    plt.rcParams.update({"pdf.fonttype": 42, "font.size": 9, "text.color": ink,
                         "axes.labelcolor": ink, "xtick.color": slate, "ytick.color": slate})
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    fig.subplots_adjust(left=.08, right=.945, bottom=.22, top=.78)
    title = "Efficient firm counts in the limit as β ↓ 1/2 and Q → ∞"
    fig.text(.5, .905, title, ha="center", fontsize=11, weight="bold")
    fig.text(.5, .825, "Internal sharing and uniform rotation for pure invoice teams"
             " without imitation (ε = .01, τ = .05).", ha="center", fontsize=8.5, color=slate)

    ax.set_xlim(edges[0], edges[-1])
    ax.set_ylim(.45, 5.35)
    ax.set_yticks(range(1, 6))
    labels = [f"{s} ≈ {x:,.0f}" for s, x in zip(("s₁", "s₂", "s₃", "s₄"), edges[1:-1])]
    ax.set_xticks(edges, ["0", *labels, f"{edges[-1]:,}"])
    ax.tick_params(length=0, pad=6, labelsize=8.5)
    ax.spines[:].set_visible(False)
    ax.set_ylabel("Number of firms", fontsize=9.5, labelpad=6)
    ax.set_xlabel(r"Scaled market output  $s = \lim\,\delta^2 Q$  (invoices per period),"
                  r"  $\delta = \beta - 1/2$", fontsize=9.5, labelpad=8)
    ax.grid(axis="y", color="#d8dfe3", lw=.6)

    circle = dict(marker="o", ms=5.3, mfc="white", mec=blue, mew=1.4, ls="none", zorder=3)
    for n, left, right in steps:
        ax.hlines(n, left, right, color=blue, lw=2.2)
        if right != edges[-1]:
            ax.vlines(right, .45, n+1, color="#95a2af", ls="--", lw=.7)
            ax.plot([right, right], [n, n+1], **circle)

    ax.text(.02, 4.5, "Open circles mark both candidates at each cutoff.",
            transform=ax.get_yaxis_transform(), va="center", fontsize=8.5)
    ax.plot(*marker, marker="D", ms=6.5, color=rust, mec="white", mew=.8, zorder=4)
    ax.annotate(f"2s₁ ≈ {marker[0]:,.0f}", marker, xytext=(0, 9), textcoords="offset points",
                ha="center", color=rust, weight="bold")
    fig.savefig(output, metadata={"Author": "The Econ Office", "CreationDate": None,
                                  "Title": title})
    plt.close(fig)


if __name__ == "__main__":
    plot()
