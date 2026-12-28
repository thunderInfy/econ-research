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
        for tech, color, marker, style in [("mixed", "#006887", "o", "-"),
                                           ("pure", "#ab4116", "s", "--")]:
            points = {int(r["Q"]): float(r["change_pct"]) for r in rows
                      if r["technology"] == tech and r["tau"] == "0.05" and r["e"] == rate}
            ax.plot(points.keys(), points.values(), color=color, marker=marker,
                    ls=style, ms=3, mew=0, lw=1.35)
            label = tech.capitalize()
            if rate == "0.01":
                x = 5000
                label += f" {points[x]:+.2f}%".replace("-", "−")
                ax.plot(x, points[x], color=color, marker=marker, ms=6,
                        mec="white", mew=.7, zorder=3)
                offset = (8, 3.5) if tech == "mixed" else (-8, -6)
                if tech == "pure":
                    ax.vlines(x, points[x], 25, color="#95a2af", lw=.7, zorder=1)
                    ax.text(x, 30, f"{x:,} jobs", ha="center", va="center")
            else:
                x, offset = (500, (5, 8)) if tech == "mixed" else (1000, (-5, -14))
            ax.annotate(label, (x, points[x]), xytext=offset, textcoords="offset points",
                        ha="left" if tech == "mixed" else "right", va="center",
                        color=color, weight="bold", fontsize=8.5)
    fig.text(.52, .092, "Total jobs per period (log scale)", ha="center", fontsize=9.5)
    fig.text(.52, .018, "Negative values favor two owners. Delivery takes three minutes per job.",
             ha="center", fontsize=8.5, color="#354550")
    fig.savefig(RESULTS.with_name("premium.pdf"),
                metadata={"Author": "The Econ Office", "CreationDate": None,
                          "Title": "Cost of two equal owners relative to one"})


if __name__ == "__main__":
    plot()
