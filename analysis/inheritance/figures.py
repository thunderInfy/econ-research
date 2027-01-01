"""Draw the finite results at 6.5 inches wide. Requires only Matplotlib."""

import csv
from collections import defaultdict

import matplotlib as mpl
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

from experiment import OUTPUT, REPEAT

mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "pdf.fonttype": 42})
INK = "#162e43"
MUTED = "#40576a"
FLOORS = ("0", "0.05")
LABELS = ("No delivery floor", "Three minutes per job")  # teams.pdf
DELIVERY = ("Zero delivery time", "Three minutes of delivery per invoice")  # ownership.pdf
WIDTH = 468  # points


def canvas(height, title, subtitle):
    fig = plt.figure(figsize=(WIDTH/72, height/72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, WIDTH), ylim=(height, 0))
    ax.set_axis_off()
    label(ax, 4, 11, title, size=12, bold=True)
    label(ax, 4, 28, subtitle, color=MUTED)
    return ax


def label(ax, x, y, text, *, color=INK, size=9, bold=False, align="left"):
    ax.text(x, y, text, va="center", ha=align, fontsize=size, color=color,
            weight="bold" if bold else "normal")


def box(ax, x, y, width, height, color):
    ax.add_patch(Rectangle((x, y), width, height, facecolor=color, edgecolor="none"))


def save(ax, name):
    ax.figure.savefig(OUTPUT.with_name(name), metadata={
        "CreationDate": None, "ModDate": None})
    plt.close(ax.figure)


def teams(data):
    ax = canvas(329, "How many operating teams minimize hours?",
                "Columns give illustrative jobs per period. Shading follows the log of the team count.")
    colors = mpl.colors.LinearSegmentedColormap.from_list(
        "teams", ["#f3f5f6", "#b9ded8", "#6ab0ad", "#175c71", "#102f53"])
    norm = mpl.colors.LogNorm(1, 11000)
    rows = ["From scratch", "Repeat 1/3", "Repeat 1/10", "Repeat 0.01%", "Full inheritance"]
    for i, tau in enumerate(FLOORS):
        y = 51 + 133*i
        label(ax, 4, y, LABELS[i], bold=True, size=10)
        for j, col in enumerate(["100", "1k", "10k", "100k", "1m", "10m", "100m", "1bn"]):
            x = 92 + 46.5*j
            label(ax, x + 23, y + 17, col, align="center", color=MUTED, bold=True)
            for r, rho in enumerate(REPEAT):
                key = (10**(j+2), tau, str(rho), "team" if rho == 1 else "open", False)
                cell = y + 26 + 19*r
                if j == 0:
                    label(ax, 4, cell + 9, rows[r])
                values = [int(p["teams"]) for p in data[key]]
                maximum = max(values)
                box(ax, x, cell, 45.5, 18, colors(norm(maximum)))
                label(ax, x + 23, cell + 9, "/".join(f"{k:,}" for k in values),
                      color=INK if maximum < 120 else "white", align="center")
    label(ax, 4, 319, "Each team repeats the stated share of development. All teams share the rest.",
          color=MUTED, size=8.5)
    save(ax, "teams.pdf")


def ownership(data):
    ax = canvas(320, "Hours for 2,000 invoices with one firm or two",
                "After a split, each firm supplies 1,000 invoices. Internal sharing requires two libraries.")
    colors = ("#c5d7e3", "#167976", "#d77734")
    for x, color, key in zip((4, 107, 296), colors,
                             ("Delivery", "Operating hours above delivery", "Development")):
        box(ax, x, 43, 9, 9, color)
        label(ax, x + 14, 47.5, key, size=8.5)
    for x, name, align in [(4, "Organization", "left"), (100, "Sites", "center"),
                           (225, "Hours per period", "center"), (375, "Total", "right"),
                           (463, "Split cost", "right")]:
        label(ax, x, 70, name, align=align, color=MUTED, size=8.5)
    for i, tau in enumerate(FLOORS):
        y = 88 + i*110
        box(ax, 4, y-10, 459, 0.6, "#c5d7e3")
        label(ax, 4, y + 1, DELIVERY[i], size=10, bold=True)
        for j, (name, rho, access, half) in enumerate([
                ("Single site", "1", "team", False),
                ("One firm", "0", "internal", False),
                ("Two, open", "0", "open", True),
                ("Two, internal", "0", "internal", True)]):
            p, = data[2000, tau, rho, access, half]
            level = y + 20 + j*20
            label(ax, 4, level, name)
            label(ax, 100, level, p["teams"], align="center")
            x = 124
            floor, excess, build = (float(p[key]) for key in ("floor", "excess", "development"))
            for amount, color in zip((floor, excess-build, build), colors):
                box(ax, x, level - 6, amount * 0.89, 12, color)
                x += amount * 0.89
            label(ax, 375, level, f"{float(p['total']):.2f}", align="right")
            if half:
                pct = float(p["added_pct"])
                delta = float(p["added_hours"])
                text = f"+{delta:.2f} ({pct:.1f}%)" if delta else "0 (0%)"
                label(ax, 463, level, text, align="right", bold=True, size=8.5)
    label(ax, 4, 305, "Split cost is the change in hours relative to one firm free to choose its site count.",
          size=8.5, color=MUTED)
    save(ax, "ownership.pdf")


if __name__ == "__main__":
    records = defaultdict(list)
    with OUTPUT.open(encoding="ascii") as source:
        for row in csv.DictReader(source):
            records[int(row["Q"]), row["tau"], row["rho"], row["access"],
                    row["shares"] == "halves"].append(row)
    teams(records)
    ownership(records)
