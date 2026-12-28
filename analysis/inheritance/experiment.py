"""Write the finite comparisons. No external data or plotting dependencies."""

import csv
from fractions import Fraction as F
from pathlib import Path

from solver import Market, split

OUTPUT = Path(__file__).with_name("results.csv")
OUTPUTS = sorted([10**i for i in range(10)] + [2000])
FLOORS = (0, F(1, 20))
REPEAT = (1, F(1, 3), F(1, 10), F(1, 10000), 0)


def row(market, plan, access, *, copies=1, baseline=None):
    shares = "partitions"
    if (access == "internal" and plan.depth > 0) or plan.teams == 1:
        shares = "one"
    added = pct = ""
    if baseline is not None:
        shares = "halves"
        added = copies * plan.excess - baseline[0].excess
        if copies == 1 and plan.teams in {p.teams for p in baseline}:
            added = 0
        elif added <= copies * plan.error:
            raise ArithmeticError("split premium unresolved at reporting precision")
        pct = 100 * added / baseline[0].hours
    return dict(Q=market.output, tau=market.tau, rho=str(market.rho), access=access,
                shares=shares, teams=copies * plan.teams, jobs_per_team=plan.load,
                staff_per_team=plan.local, depth=plan.depth, development=copies * plan.build,
                floor=copies * plan.floor, excess=copies * plan.excess,
                total=copies * plan.hours, added_hours=added, added_pct=pct)


def results(q, tau):
    for rho in REPEAT:
        market = Market(q, tau, rho)
        best = market.solve()
        for plan in best:
            yield row(market, plan, "team" if rho == 1 else "open")
            if not rho:
                yield row(market, plan, "internal")
        if not rho:
            for access in ("internal", "open"):
                for copies, plan in split(market, access == "internal"):
                    yield row(market, plan, access, copies=copies, baseline=best)


def rows():
    for tau in FLOORS:
        for q in OUTPUTS:
            yield from results(q, tau)
    yield from results(2000, F(1, 100))


def write(path):
    with path.open("w", newline="", encoding="ascii") as out:
        writer = csv.DictWriter(out, fieldnames=next(rows()).keys(), lineterminator="\n")
        writer.writeheader()
        for record in rows():
            writer.writerow({k: format(float(v), ".13g") if isinstance(v, F) else v
                             for k, v in record.items()})


if __name__ == "__main__":
    write(OUTPUT)
