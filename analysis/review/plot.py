"""Draw the equal-split comparison at positive cross-site review rates."""

import csv

import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

from review import RESULTS


def plot():
    with RESULTS.open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source))

    plt.rcParams.update({"pdf.fonttype": 42, "font.size": 9, "text.color": "#182a36",
                         "axes.labelcolor": "#182a36", "xtick.color": "#354550",
                         "ytick.color": "#354550", "axes.spines.top": False,
                         "axes.spines.right": False, "axes.spines.left": False,
                         "axes.spines.bottom": False})
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(6.5, 3.45))
    fig.subplots_adjust(left=.085, right=.96, bottom=.22, top=.78, wspace=.15)
    fig.text(.5, .935, "Change in total hours when two owners split output equally",
             ha="center", fontsize=11, weight="bold")
    for ax, rate in zip(axes, ("0.01", "0.05")):
        ax.set_title(f"{float(rate):.0%} of exceptions reviewed across sites",
                     fontsize=9.5, pad=8)
        ax.set_xscale("log")
        ax.set_xlim(78, 135000)
        ax.set_xticks([100, 1000, 10000, 100000], ["100", "1,000", "10,000", "100,000"])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_ylim(-52, 44)
        ax.set_yticks([-40, -20, 0, 20, 40], ["−40%", "−20%", "0%", "+20%", "+40%"])
        ax.tick_params(length=0, pad=4, labelsize=8.5)
        ax.grid(axis="y", color="#d8dfe3", lw=.6)
        ax.axhline(0, lw=1, color="#50606b")
        for tech, color, marker in [("mixed", "#006887", "o"), ("pure", "#ab4116", "s")]:
            points = [(int(r["Q"]), float(r["change_pct"])) for r in rows
                      if r["technology"] == tech and r["tau"] == "0.05" and r["e"] == rate]
            ax.plot(*zip(*points), color=color, marker=marker, ms=3, mew=0, lw=1.35)
            if tech == "mixed":
                x, offset = 500, (5, 5)
            else:
                x, offset = (3000 if rate == "0.01" else 1000), (-28, -15)
            ax.annotate(tech.capitalize(), (x, dict(points)[x]), xytext=offset,
                        textcoords="offset points", color=color, weight="bold")
    fig.text(.52, .092, "Total jobs per period (log scale)", ha="center", fontsize=9.5)
    fig.text(.52, .018, "Negative values favor two owners. Delivery takes three minutes per job.",
             ha="center", fontsize=8.5, color="#354550")
    fig.savefig(RESULTS.with_name("premium.pdf"),
                metadata={"Author": "The Econ Office", "CreationDate": None,
                          "Title": "Cost of two equal owners relative to one"})


if __name__ == "__main__":
    plot()
