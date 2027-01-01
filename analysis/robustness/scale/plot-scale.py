"""Project the archived points to a three-panel TikZ figure. Read JSON only."""
import hashlib
import json
import math
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != "a5aba197d231750c15e3392ea7fedd397f9b7db5fdd9a69c1b67716dcc37aa10":
    raise ValueError("Expected the repaired scale archive")
worlds = json.loads(raw)["paths"]["worlds"]
names = ("rise", "reverse", "ceiling", "overshoot")
inks = ("006357", "A13A21", "443290", "AF6300")
lines = ("", ",dash pattern=on 4pt off 1.6pt", ",dash pattern=on 1.2pt off 1.3pt",
         ",dash pattern=on 5pt off 1.4pt on 1pt off 1.4pt")
print(r"\begin{tikzpicture}[x=1pt,y=1pt,font=\sffamily\footnotesize,inner sep=1pt,line join=round]")
for i, name in enumerate(names):
    print(r"\definecolor{sc%s}{HTML}{%s}" % (name, inks[i]))
    left = 83 + i*90
    print(r"\draw[sc%s,line width=1.2pt%s] (%d,112) -- ++(19,0) node[right=2pt,black]{%s};" %
          (name, lines[i], left, name.title()))

panels = [
    ("k", r"Effective coordination $k$", .9, 1.15, [.9, .95, 1, 1.05, 1.10, 1.15]),
    ("elasticity", r"Output elasticity $\varepsilon_F$", .9, 1.15, [.9, .95, 1, 1.05, 1.10, 1.15]),
    ("B", r"Ceiling and Overshoot, output per hour $B$", 1.33, 1.39, [1.33, 1.35, 1.37, 1.39])
]
for j, (field, title, bottom, top, ticks) in enumerate(panels):
    start = 10 if j == 2 else 0
    origin = 23 + j*168

    def horizontal(m):
        return origin + 132 * math.log((1+m)/(1+start)) / math.log(10001/(1+start))

    def vertical(y):
        return (y-bottom)*79/(top-bottom)

    print(r"\node at (%d,94) {%s};" % (origin+66, title))
    for level in ticks:
        y = vertical(level)
        shade = 48 if level == 1 else 18
        print(r"\draw[black!%d,line width=.35pt] (%d,%.5f) node[left=2pt,black]{%.2f} -- ++(132,0);" %
              (shade, origin, y, level))
    for tick in ([10, 24, 100, 1000, 10000] if j == 2 else [0, 4, 24, 100, 1000, 10000]):
        print(r"\draw[black!55] (%.5f,0) -- ++(0,-2) node[below,black]{%d};" % (horizontal(tick), tick))
    if j == 2:
        print(r"\draw[black!55,line width=.5pt] (%d,%.5f) -- ++(132,0);" %
              (origin, vertical(worlds["ceiling"]["tail"]["A"])))
    else:
        print(r"\draw[black!55,line width=.5pt] (%.5f,0) -- ++(0,79);" % horizontal(4))
    for i, name in enumerate(names):
        if (j == 2 and i < 2) or (j == 0 and i == 3):
            continue
        curve = worlds[name]["curve"]
        assert len(curve) == 245
        data = [row for row in curve if row["m"] >= start]
        if j < 2:
            if i == 0:
                print(r"\draw[black!80,line width=1.2pt] " +
                      " -- ".join("(%.5f,%.5f)" % (horizontal(r["m"]), vertical(r[field]))
                                  for r in data if r["m"] <= 4) + ";")
            data = [r for r in data if r["m"] >= 4]
        print(r"\draw[sc%s,line width=1.15pt%s]" % (name, lines[i]))
        for n, row in enumerate(data):
            print("(%.5f,%.5f)%s" % (horizontal(row["m"]), vertical(row[field]),
                                     ";" if n == len(data)-1 else " --"))
    if j == 2:
        peak = next(r for r in worlds["overshoot"]["curve"] if r["m"] == 24)
        print(r"\fill[scovershoot] (%.5f,%.5f) circle[radius=1.9pt];" %
              (horizontal(24), vertical(peak["B"])))
print(r"\end{tikzpicture}")
