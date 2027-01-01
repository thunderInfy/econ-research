"""Write the auditing tables: python experiments.py [name ...] [--jobs N]."""

import argparse
import csv
from dataclasses import replace
from math import exp, log, log10
from multiprocessing import Pool
from pathlib import Path

from auditing import (MIXED, PURE, Equal, Setting, audited, best, claimed_constant,
                      claimed_exponent, critical_cost, distributed, distributed_exponent,
                      golden, partition)

HERE = Path(__file__).parent
NAMES = {"pure": PURE, "mixed": MIXED, "a=1/4": Equal(1 / 4), "a=1/3": Equal(1 / 3)}
SETUPS = (1, 10, 100, 1000)
PER_DECADE, TOP = 10, 12  # adoption scan: jobs 1 to 10^12
EXACT = 2000  # integer jobs in the exact partition problem
STEPS = 500  # steps of the coarser output grids
FEW = 5  # a division with a firm smaller than this many steps is not resolved


def digits(value, n=8):
    return f"{value:.{n}g}" if isinstance(value, float) else value


def gain(s, jobs):
    """Hours saved by auditors before paying for their setup."""
    return distributed(s, jobs).overhead - audited(replace(s, K=0.0), jobs).overhead


def adoption_case(case):
    """The output at which auditing starts to pay, for each K."""
    name, tau, beta, lam, rho = case
    s = Setting(NAMES[name], beta, tau=tau, lam=lam, rho=rho)
    grid = [10 ** (i / PER_DECADE) for i in range(PER_DECADE * TOP + 1)]
    gains = [gain(s, b) for b in grid]
    rows = []
    for K in SETUPS:
        switches = [i for i in range(len(grid) - 1) if (gains[i] > K) != (gains[i + 1] > K)]
        row = [name, tau, beta, lam, rho, K, len(switches)]
        if switches:
            i = switches[0]
            lo, hi = log(grid[i]), log(grid[i + 1])
            for _ in range(25):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if gain(s, exp(mid)) > K else (mid, hi)
            jobs = exp(hi)
            with_auditors = replace(s, K=K)
            d = distributed(s, jobs)
            row += [jobs, d.hours, d.sites, audited(with_auditors, jobs).sites]
            for scale in (10, 100):
                old = distributed(s, scale * jobs).hours
                row.append(100 * (1 - audited(with_auditors, scale * jobs).hours / old))
        else:
            row += [""] * 6
        rows.append(row)
    return rows


def adoption():
    cases = []
    for name in ("pure", "mixed"):
        for tau in (0.05, 0.0):
            for beta in (0.25, 0.5, 0.51, 0.6, 0.75, 0.9, 1.0):
                cases += [(name, tau, beta, lam, 0.0) for lam in (0.5, 1.0, 2.0, 4.0)]
                cases += [(name, tau, beta, 1.0, rho) for rho in (0.1, 0.5)]
    header = ("technology tau beta lam rho K switches jobs hours sites_before sites_after "
              "saving_pct_10x saving_pct_100x")
    return header, adoption_case, cases


def slopes_case(case):
    """Overhead by decade, the local slope to the next decade and the claims."""
    name, beta, tau = case
    s = Setting(NAMES[name], beta, tau=tau, K=100.0)
    a = s.tech.a
    p, constant = claimed_exponent(a, beta, tau), claimed_constant(s)
    old = distributed_exponent(a, beta, tau) if a > beta else ""
    plans = [audited(s, 10.0**k) for k in range(3, 19)]
    return [[name, a, beta, tau, f"1e{k}", here.sites, here.build, here.overhead,
             log10(there.overhead / here.overhead),
             log10((there.overhead - s.K) / (here.overhead - s.K)), p, old,
             here.overhead / (constant * 10.0 ** (k * p))]
            for k, here, there in zip(range(3, 18), plans, plans[1:])]


def slopes():
    header = ("technology a beta tau jobs sites build overhead slope slope_without_K "
              "claimed_slope distributed_slope ratio_to_claimed_level")
    groups = {"pure": (0.25, 0.5, 0.6, 0.75, 0.9), "mixed": (0.5, 0.75, 1.0), "a=1/4": (0.25, 0.3)}
    return header, slopes_case, [(n, b, tau) for n, betas in groups.items() for b in betas
                                 for tau in (0.05, 0.0)]


def critical_case(case):
    """Hours per job at a = beta/(1+beta), and how the excess over the limit grows."""
    name, beta, tau = case
    s = Setting(NAMES[name], beta, tau=tau, K=100.0)
    limit = critical_cost(s)
    excess = [best(s, 10.0**k)[0].overhead - (limit - tau) * 10.0**k for k in range(1, 14)]
    return [[name, beta, tau, f"1e{k}", limit, limit + e / 10.0**k, e, log10(f / e)]
            for k, e, f in zip(range(1, 13), excess, excess[1:])]


def critical():
    header = "technology beta tau jobs claimed_limit hours_per_job excess_hours excess_slope"
    return header, critical_case, [(n, b, t) for n, b in (("pure", 1.0), ("a=1/3", 0.5))
                                   for t in (0.05, 0.0)]


def shares_case(case):
    name, beta, tau = case
    s = Setting(NAMES[name], beta, tau=tau, K=100.0)
    rows = []
    for k in range(2, 11):
        jobs = 10.0**k
        a, d = audited(s, jobs), distributed(s, jobs)
        rows.append([name, beta, tau, f"1e{k}", a.hours < d.hours, a.sites, a.hours,
                     100 * a.audit / a.hours, 100 * a.site_hours / a.hours,
                     a.audit / a.site_hours, 100 * (a.setup + a.build) / a.hours,
                     d.sites, 100 * d.site_hours / d.hours])
    return rows


def shares():
    header = ("technology beta tau jobs auditing_cheaper sites hours audit_pct largest_site_pct "
              "audit_over_site_hours setup_and_build_pct distributed_sites distributed_site_pct")
    groups = {"pure": (0.25, 0.5, 0.75, 1.0), "mixed": (0.5, 1.0)}
    return header, shares_case, [(n, b, t) for n, betas in groups.items() for b in betas
                                 for t in (0.05, 0.0)]


PARTITION_CASES = [("pure", b) for b in (0.25, 0.5, 0.55, 0.6, 0.75, 0.9, 1.0)]
PARTITION_CASES += [("mixed", 1.0), ("a=1/4", 1.0), ("a=1/3", 0.5)]


def size_case(case):
    """The output with the fewest hours per job, by review arrangement."""
    name, beta, tau, rho = case
    old = rho == "distributed"
    s = Setting(NAMES[name], beta, tau=tau, rho=0.0 if old else rho, K=100.0)
    plan = distributed if old else audited
    top = 16
    grid = [10 ** (i / 5) for i in range(5 * top + 1)]
    unit = [plan(s, b).overhead / b for b in grid]
    i = unit.index(min(unit))
    if i == len(grid) - 1:
        return [[name, beta, tau, rho, f">1e{top}", "", unit[i] + tau]]
    y = golden(lambda y: plan(s, exp(y)).overhead / exp(y), log(grid[i - 1]), log(grid[i + 1]), 40)
    p = plan(s, exp(y))
    return [[name, beta, tau, rho, exp(y), p.sites, p.hours / exp(y)]]


def sizes():
    header = "technology beta tau rho cheapest_jobs sites hours_per_job"
    return header, size_case, [(n, b, t, r) for n, b in PARTITION_CASES for t in (0.05, 0.0)
                               for r in ("distributed", 0.0, 0.001, 0.01, 0.1, 0.5, 1.0)]


def partitions_case(case):
    """Cheapest division of Q among owners with distributed review, and with the choice.

    Loads are multiples of Q/steps, so the division is exact for integer jobs
    when steps = Q. On coarser grids we leave a result blank if some firm in the
    division is smaller than FEW steps, because the grid then sets its size.
    """
    name, beta, tau, jobs, steps = case
    s = Setting(NAMES[name], beta, tau=tau, K=0.0)
    rows = []
    loads = [jobs * i / steps for i in range(1, steps + 1)]
    old = [0.0] + [distributed(s, b).overhead for b in loads]
    old_parts, old_total = partition(old)
    for rho in (0.0, 0.1, 0.5):
        free = [0.0] + [audited(replace(s, rho=rho), b).overhead for b in loads]
        for K in (10, 100, 1000):
            new = [0.0] + [v + K for v in free[1:]]
            both = [min(x, y) for x, y in zip(old, new)]
            parts, total = partition(both)
            old_fine, fine = (steps == jobs or p[-1] >= FEW for p in (old_parts, parts))
            row = [name, beta, tau, rho, K, jobs, steps]
            row += [len(old_parts), 100 * old_parts[0] / steps] if old_fine else ["", ""]
            row += ([len(parts), sum(new[b] < old[b] for b in parts), 100 * parts[0] / steps]
                    if fine else ["", "", ""])
            row.append(100 * (1 - (total + tau * jobs) / (old_total + tau * jobs))
                       if old_fine and fine else "")
            row.append(100 * ((both[-1] + tau * jobs) / (total + tau * jobs) - 1)
                       if fine else "")
            rows.append(row)
    return rows


MARKETS = [(EXACT, EXACT), (10**4, STEPS), (10**5, STEPS), (10**6, STEPS),
           (10**8, STEPS), (10**8, 2 * STEPS)]


def partitions():
    header = ("technology beta tau rho K Q steps distributed_owners distributed_largest_pct owners "
              "auditing_owners largest_pct saving_pct one_firm_premium_pct")
    cases = [(n, b, t, *m) for n, b in PARTITION_CASES for t in (0.05, 0.0) for m in MARKETS]
    # At beta = 0.51 two firms first beat one at billions of jobs.
    cases += [("pure", 0.51, 0.05, 10**k, STEPS) for k in (9, 10, 11)]
    return header, partitions_case, cases


def falling_case(case):
    """Where overhead per job stops falling, and where two equal firms beat one.

    If a firm of size Q has lower overhead per job than every smaller firm, one
    owner is optimal at Q for divisible output: sum G(b_i) > sum b_i G(Q)/Q = G(Q).
    """
    name, beta, tau = case
    s = Setting(NAMES[name], beta, tau=tau, K=0.0)
    grid = [2 ** (i / PER_DOUBLING) for i in range(PER_DOUBLING * DOUBLINGS + 1)]
    old = [distributed(s, b).overhead for b in grid]
    free = [audited(s, b).overhead for b in grid]
    rows = []
    for K in (*SETUPS, "none"):
        costs = old if K == "none" else [min(d, a + K) for d, a in zip(old, free)]
        low, beaten, split = float("inf"), [], []
        for i, (b, g) in enumerate(zip(grid, costs)):
            if g / b >= low:
                beaten.append(b)
            low = min(low, g / b)
            if i >= PER_DOUBLING and 2 * costs[i - PER_DOUBLING] < g:
                split.append(b)
        row = [name, beta, tau, K]
        for found in (beaten, split):
            row += [found[0], found[-1]] if found else ["", ""]
        rows.append(row)
    return rows


PER_DOUBLING, DOUBLINGS = 16, 34  # 1 to 1.7e10 jobs


def falling():
    header = ("technology beta tau K not_cheapest_from not_cheapest_to "
              "two_equal_firms_from two_equal_firms_to")
    return header, falling_case, [(n, b, t) for n, b in [*PARTITION_CASES, ("pure", 0.51)]
                                  for t in (0.05, 0.0)]


TABLES = {f.__name__: f for f in (adoption, slopes, critical, shares, sizes, falling, partitions)}


def write(name, jobs):
    header, work, cases = TABLES[name]()
    with Pool(jobs) as pool:
        groups = pool.map(work, cases, chunksize=1)
    with (HERE / f"{name}.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header.split())
        out.writerows([digits(v) for v in row] for rows in groups for row in rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help=", ".join(TABLES))
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    for table in args.names or TABLES:
        write(table, args.jobs)
