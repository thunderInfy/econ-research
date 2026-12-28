"""Draw the equal-split comparison when firms flag 1% of exceptions."""

import csv

import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

from review import BREADTH_GRID, BRACKETS, GRID, RESULTS


def plot():
    with RESULTS.open(encoding="utf-8") as source:
        values = {(r["technology"], r["beta"], int(r["Q"])): float(r["change_pct"])
                  for r in csv.DictReader(source) if r["tau"] == "0.05" and r["e"] == "0.01"}

    plt.rcParams.update({"pdf.fonttype": 42, "font.size": 9, "text.color": "#182a36",
                         "axes.labelcolor": "#182a36", "xtick.color": "#354550",
                         "ytick.color": "#354550", "axes.spines.top": False,
                         "axes.spines.right": False, "axes.spines.left": False,
                         "axes.spines.bottom": False})
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(6.5, 3.45))
    fig.subplots_adjust(left=.085, right=.96, bottom=.22, top=.78, wspace=.15)
    fig.text(.5, .935, "Change in total hours from one owner to two equal owners",
             ha="center", fontsize=11, weight="bold")
    fig.text(.5, .875, "Firms flag 1% of exceptions. Delivery takes three minutes per job.",
             ha="center", fontsize=8.5, color="#354550")

    left, right = axes
    marked = {left: 5000, right: 50000}
    styles = {("mixed", "1"): ("#006887", "o", "-"),
              ("pure", "1"): ("#ab4116", "s", "--"),
              ("pure", "1/2"): ("#534298", "o", "-"),
              ("pure", "3/4"): ("#14674c", "^", "-")}

    def series(ax, tech, beta, grid, align, offset):
        color, marker, style = styles[tech, beta]
        x = marked[ax]
        points = {q: values[tech, beta, q] for q in grid}
        ax.plot(points.keys(), points.values(), color=color, marker=marker,
                ls=style, ms=3, mew=0, lw=1.35)
        ax.plot(x, points[x], color=color, marker=marker, ms=6,
                mec="white", mew=.7, zorder=3)
        name = f"β = {beta}  " if ax is right else tech.capitalize()
        label = f"{name} {points[x]:+.2f}%".replace("-", "−")
        ax.annotate(label, (x, points[x]), xytext=offset, textcoords="offset points",
                    ha=align, va="center", bbox=dict(fc="white", ec="none", pad=.7),
                    color=color, weight="bold", fontsize=8.5)

    left.set_title("All sites review flagged cases (β = 1)", fontsize=9.5, pad=8)
    right.set_title(r"Pure teams, $N^\beta$ sites per flagged case", fontsize=9.5, pad=8)
    for ax, ticks in [(left, [100, 1000, 10000, 100000]), (right, [5000, 50000, 500000])]:
        x = marked[ax]
        ax.set_xscale("log")
        ax.set_xlim(ticks[0] * .78, ticks[-1] * 1.35)
        ax.set_xticks(ticks, [f"{q:,}" for q in ticks])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_ylim(-52, 44)
        ax.set_yticks([-40, -20, 0, 20, 40], ["−40%", "−20%", "0%", "+20%", "+40%"])
        ax.tick_params(length=0, pad=4, labelsize=8.5)
        ax.grid(axis="y", color="#d8dfe3", lw=.6)
        ax.axhline(0, lw=1, color="#50606b")
        ax.vlines(x, values["pure", "1", x], 25, color="#95a2af", lw=.7, zorder=1)
        ax.text(x, 30, f"{x:,} jobs", ha="center", va="center")

    series(left, "mixed", "1", GRID, "left", (8, 3.5))
    series(left, "pure", "1", sorted(GRID + BRACKETS["0.01"]), "right", (-8, -6))
    series(right, "pure", "1/2", BREADTH_GRID, "left", (6, 15.5))
    series(right, "pure", "3/4", BREADTH_GRID, "center", (0, -14.5))
    series(right, "pure", "1", BREADTH_GRID, "right", (-6, -6))

    fig.text(.52, .092, "Total jobs per period (log scale)", ha="center", fontsize=9.5)
    fig.text(.52, .018, "Negative values mean two equal owners need fewer hours.",
             ha="center", fontsize=8.5, color="#354550")
    fig.savefig(RESULTS.with_name("premium.pdf"),
                metadata={"Author": "The Econ Office", "CreationDate": None,
                          "Title": "Cost of two equal owners relative to one"})


if __name__ == "__main__":
    plot()
