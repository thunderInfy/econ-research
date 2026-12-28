"""Rebuild the finite comparison from the model alone."""

import csv
from math import exp
from pathlib import Path

from solver import branch, pure, root, switch

HERE = Path(__file__).resolve().parent
TAUS = (0, 0.05)
CAPS = (5, 10, 100)
INK, BLUE, ORANGE, GREEN = "#25334A", "#1264A0", "#B64519", "#00786A"


def table(path=HERE / "comparison.csv"):
    with path.open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow("tau,q,team,K,method,side,z1,z2,H,n,m,m_per_q,q_per_m,"
                        "cost_over_mixed,output_elasticity".split(","))

        def row(plan, k="", side=""):
            q, tau, m = plan.q, plan.tau, plan.m
            team = "mixed" if plan.method == "mixed" else "pure"
            values = (plan.z1, plan.z2, plan.H, plan.n, m, m/q, q/m,
                      m/branch(q, tau, "mixed").m, plan.elasticity)
            writer.writerow([tau, f"{q:.12g}", team, k, plan.method, side,
                             *(f"{v:.12g}" for v in values)])

        for tau in TAUS:
            for q in (0.1, 1, 3, 10, 30, 100, 1000, 10000):
                row(branch(q, tau, "mixed"))
                row(pure(q, tau), "inf")
                for k in CAPS:
                    row(pure(q, tau, k), k)
            for k in CAPS:
                q = switch(tau, k)
                row(branch(q, tau, "native"), k, "left")
                row(branch(q, tau, "imitate", k), k, "right")


def grid(start, end, count=240):
    return [start * (end/start)**(i/count) for i in range(count + 1)]


def save(fig, name):
    import matplotlib.pyplot as plt

    fig.savefig(HERE / name, metadata={"CreationDate": None, "Creator": "The Econ Office"})
    plt.close(fig)


def ratios():
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 1, figsize=(6.5, 4.95), sharex=True)
    fig.subplots_adjust(left=.115, right=.965, top=.95, bottom=.105, hspace=.21)
    for ax, tau, letter in zip(axes, TAUS, "AB"):
        ax.set(xscale="log", yscale="log", xlim=(.25, 1e4), ylim=(.93, 50))
        ax.set_yticks([1, 2, 5, 10, 20, 40], ["1", "2", "5", "10", "20", "40"])
        ax.set_title(f"{letter}    τ = {tau}", loc="left")
        ax.set_ylabel("Pure / mixed unit hours")

        def ratio(q, k=None):
            return pure(q, tau, k).m / branch(q, tau, "mixed").m

        jobs = grid(.25, 120)
        ax.plot(jobs, [ratio(q) for q in jobs], color=INK, ls="--")
        ax.text(4.5, 19, "Uncapped", color=INK)
        ax.annotate("", xy=(24, ratio(24)), xytext=(10, 18),
                    arrowprops=dict(arrowstyle="-", lw=.8, color=INK))
        for k, color in zip(CAPS, (GREEN, BLUE, ORANGE)):
            q0 = switch(tau, k)
            jobs = grid(q0, 1e4)
            ax.plot(jobs, [ratio(q, k) for q in jobs], color=color)
            ax.scatter(q0, ratio(q0), s=28, fc=color, ec="white", lw=.8, zorder=4)
            ax.annotate(f"K = {k}", (300, ratio(300, k)),
                        xytext=(0, -11 if k == 5 else 5), textcoords="offset points",
                        color=color)
    axes[-1].set_xticks([.25, 1, 10, 100, 1000, 10000],
                        ["0.25", "1", "10", "100", "1,000", "10,000"])
    axes[-1].set_xlabel("Output q  (jobs)")
    save(fig, "imitation.pdf")


def scale(m, gamma):
    return exp(1.75 * m / (1 + m)) * (1 + m)**(gamma - 1)


def products():
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(6.5, 5.0))
    fig.subplots_adjust(left=.113, right=.96, top=.855, bottom=.115,
                        hspace=.43, wspace=.26)
    cases = [
        ("A  Pure, no imitation", .05, None, .5),
        ("B  Pure, K = 100", .05, 100, 1),
        ("C  Mixed", 0, 1, 2),
        ("D  Mixed", .05, 1, 1),
    ]
    for ax, (label, tau, k, gamma) in zip(axes.flat, cases):
        def solve(q):
            return branch(q, tau, "mixed") if k == 1 else pure(q, tau, k)

        q0, q1 = (root(lambda q: solve(q).m - m, 0, 1) for m in (2, 1000))
        jobs = grid(q0, q1)
        if k == 100:
            tie = solve(switch(tau, k))
            jobs = sorted(jobs + [tie.q])
            point = (tie.m, (tie.q/tie.m)/(q0/2))
            ax.scatter(*point, s=28, color=BLUE, zorder=4)
            ax.annotate(f"{tie.m:.0f} hours, {tie.q:.0f} jobs", point,
                        xytext=(-25, -16), textcoords="offset points",
                        ha="right", va="center", color=BLUE,
                        bbox=dict(fc="white", ec="none", pad=1),
                        arrowprops=dict(arrowstyle="-", color=BLUE, lw=.8,
                                        relpos=(1, .5), shrinkB=4))
        hours = [solve(q).m for q in jobs]
        ax.plot(hours, [(q/m)/(q0/2) for q, m in zip(jobs, hours)], color=BLUE,
                label="Local review")
        ax.plot(hours, [scale(m, gamma)/scale(2, gamma) for m in hours],
                color=ORANGE, ls="--", label="§2.1 at matching tail power")
        ax.set_title(f"{label}  ·  τ = {tau}", loc="left", fontsize=9.5)
        ax.set(xscale="log", xlim=(2, 1000))
        ax.set_xticks([2, 10, 100, 1000], ["2", "10", "100", "1,000"])
        if k == 1:
            ticks = [1, 10, 100, 1000] if tau == 0 else [1, 2, 5, 10, 20, 50]
            ax.set(yscale="log", ylim=(.8, 5000 if tau == 0 else 75))
            ax.set_yticks(ticks, [f"{y:,}" for y in ticks])
        else:
            ax.set(ylim=(0, 2.8), yticks=[0, 1, 2])
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center",
               frameon=False, ncol=2, bbox_to_anchor=(.5, 1))
    fig.text(.5, .02, "Total input m  (agent-hours)", ha="center")
    fig.text(.012, .485, "Average product q/m  (index, 2 hours = 1)",
             rotation=90, va="center")
    save(fig, "productivity.pdf")


if __name__ == "__main__":
    import matplotlib as mpl

    mpl.rcdefaults()
    mpl.rcParams.update({
        "pdf.fonttype": 42, "font.size": 9, "axes.titlesize": 10,
        "axes.titleweight": "bold", "text.color": INK, "axes.labelcolor": INK,
        "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#95A2AF",
        "axes.grid": True, "axes.axisbelow": True, "grid.color": "#DFE5EA",
        "grid.linewidth": .55, "xtick.color": INK, "ytick.color": INK,
        "xtick.minor.size": 0, "ytick.minor.size": 0, "lines.linewidth": 1.9,
        "path.simplify": False,
    })
    table()
    ratios()
    products()
