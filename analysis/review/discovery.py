"""How fast do repeated reviews stop finding flaws?

s(k) is the probability that a flaw is still unfound after k reviews.  If a
review finds flaw i with probability p_i, independently given p_i, then
s(k) = E(1-p)^k.  This script reads detections.csv and tallies.csv, computes
the observed s(k), fits four distributions of p and writes discovery.json.

    python3 -I analysis/review/discovery.py            # print
    python3 -I analysis/review/discovery.py --write    # and save discovery.json
"""

import argparse
import csv
import json
import random
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from itertools import combinations, product
from math import comb, exp, inf, lgamma, log, log10, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "discovery.json"
MODELS = ("common", "common+mass", "beta", "beta+mass")
BOUND = log(1000)
DRAWS = 400
HORIZONS = (20, 100, 1000)
TEN_PASS = (("validation", "haiku"), ("validation", "haiku-strict"),
            ("martian", "haiku"), ("martian", "haiku-strict"))


# Data

def detections():
    with (HERE / "detections.csv").open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def tallies():
    """dataset -> group -> [reviews, Counter(found -> flaws)]"""
    out = defaultdict(dict)
    with (HERE / "tallies.csv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            cell = out[row["dataset"]].setdefault(
                row["group"], [int(row["reviews"]), Counter()])
            cell[1][int(row["found"])] += int(row["flaws"])
    return out


def yields():
    """program -> defects found by each reviewer"""
    out = defaultdict(list)
    with (HERE / "yields.csv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            out[row["program"]].append(int(row["found"]))
    return out


def clusters(rows, dataset, reviewer):
    """Tallies of repeated reviews, one Counter per cluster, and n."""
    out, lengths = defaultdict(Counter), set()
    for row in rows:
        if row["dataset"] == dataset and row["reviewer"] == reviewer:
            out[row["cluster"]][row["runs"].count("1")] += 1
            lengths.add(len(row["runs"]))
    (n,) = lengths
    return list(out.values()), n


def total(parts):
    out = Counter()
    for part in parts:
        out.update(part)
    return out


# The observed curve

def unfound(tally, n, k):
    """Share of flaws missed by k of n reviews, averaged over all k-subsets."""
    flaws = sum(tally.values())
    return sum(m * comb(n - x, k) for x, m in tally.items()) / comb(n, k) / flaws


def slope(tally, n, low, high):
    """-d log s / d log k between two values of k: alpha under an exact power law."""
    return log(unfound(tally, n, low) / unfound(tally, n, high)) / log(high / low)


def gain(tally, n, k):
    """s(k) - s(k+1), what one more review finds.  A mass at p=0 drops out."""
    return unfound(tally, n, k) - unfound(tally, n, k + 1)


def gain_slope(tally, n):
    """-d log gain / d log k between k = n/5 and 4n/5: 1+alpha under a power law."""
    return log(gain(tally, n, n // 5) / gain(tally, n, 4 * n // 5)) / log(4)


# Fits

def log_beta(a, b):
    return lgamma(a) + lgamma(b) - lgamma(a + b)


def log_pmf(x, n, a, b):
    """Beta-binomial log probability."""
    return log(comb(n, x)) + log_beta(a + x, b + n - x) - log_beta(a, b)


def log_binomial(x, n, p):
    return log(comb(n, x)) + x * log(p) + (n - x) * log(1 - p)


def likelihood(tally, n, law, mass):
    """Log likelihood and mass.  mass=None picks the best mass at p=0 given law."""
    flaws, zeros = sum(tally.values()), tally.get(0, 0)
    positive = sum(m * law(x) for x, m in tally.items() if x)
    none = exp(law(0))
    if mass is None:
        mass = max(0.0, (zeros / flaws - none) / (1 - none)) if none < 1 else 0.0
    if mass >= 1:
        return -inf, mass
    value = positive + (flaws - zeros) * log(1 - mass)
    if zeros:
        value += zeros * log(mass + (1 - mass) * none)
    return value, mass


def simplex(function, start, step=0.7, tolerance=1e-7, limit=400):
    """Nelder-Mead minimiser for two parameters."""
    points = [start, (start[0] + step, start[1]), (start[0], start[1] + step)]
    points = sorted((function(p), p) for p in points)
    for _ in range(limit):
        if points[-1][0] - points[0][0] < tolerance and max(
                abs(points[-1][1][i] - points[0][1][i]) for i in (0, 1)) < 1e-4:
            break
        middle = [(points[0][1][i] + points[1][1][i]) / 2 for i in (0, 1)]
        worst = points[2][1]

        def move(t):
            p = tuple(middle[i] + t * (worst[i] - middle[i]) for i in (0, 1))
            return function(p), p

        new = move(-1)
        if new[0] < points[0][0]:
            new = min(new, move(-2))
        elif new[0] >= points[1][0]:
            new = min(move(0.5), move(-0.5))
            if new[0] >= points[2][0]:
                best = points[0][1]
                shrunk = [tuple((best[i] + p[i]) / 2 for i in (0, 1)) for _, p in points[1:]]
                points = sorted([points[0], *((function(p), p) for p in shrunk)])
                continue
        points = sorted([*points[:2], new])
    return points[0]


def fit_beta(tally, n, mass, starts=((-1.5, 0.0), (0.0, 1.5), (1.5, 1.5))):
    """Best beta mixture with the given mass at p=0 (None: best mass)."""
    def loss(point):
        if max(map(abs, point)) > BOUND:
            return inf
        a, b = map(exp, point)
        return -likelihood(tally, n, lambda x: log_pmf(x, n, a, b), mass)[0]

    value, point = min(simplex(loss, start) for start in starts)
    a, b = map(exp, point)
    mass = likelihood(tally, n, lambda x: log_pmf(x, n, a, b), mass)[1]
    return {"loglik": -value, "a": a, "b": b, "mass": mass}


def fit_common(tally, n, mass):
    """Best single detection probability with the given mass at p=0."""
    if not any(tally[x] for x in tally if x):
        return {"loglik": 0.0, "p": 0.0, "mass": 0.0}

    def value(p):
        return likelihood(tally, n, lambda x: log_binomial(x, n, p), mass)[0]

    grid = [i / 200 for i in range(1, 200)]
    best = max(grid, key=value)
    low, high = max(1e-9, best - 1 / 200), min(1 - 1e-9, best + 1 / 200)
    for _ in range(60):
        left, right = low + 0.382 * (high - low), low + 0.618 * (high - low)
        low, high = (low, right) if value(left) > value(right) else (left, high)
    p = (low + high) / 2
    loglik, mass = likelihood(tally, n, lambda x: log_binomial(x, n, p), mass)
    return {"loglik": loglik, "p": p, "mass": mass}


def fit(tally, n, model):
    family = fit_common if model.startswith("common") else fit_beta
    return family(tally, n, None if model.endswith("+mass") else 0.0)


def fitted_unfound(result, k):
    """s(k) implied by a fit."""
    if "p" in result:
        rest = (1 - result["p"]) ** k
    else:
        rest = exp(log_beta(result["a"], result["b"] + k) - log_beta(result["a"], result["b"]))
    return result["mass"] + (1 - result["mass"]) * rest


def saturated(tally):
    """Largest log likelihood any distribution of the counts can reach."""
    flaws = sum(tally.values())
    return sum(m * log(m / flaws) for m in tally.values() if m)


def edge(inside, outside, kept):
    """Boundary between a point that kept() accepts and one that it does not."""
    for _ in range(14):
        middle = (inside + outside) / 2
        inside, outside = (middle, outside) if kept(middle) else (inside, middle)
    return inside


def mass_range(tally, n, best, drop=1.92):
    """Masses at p=0 whose profile likelihood is within drop of the best beta+mass fit."""
    def kept(mass):
        value = fit_beta(tally, n, mass, ((-1.0, 0.0), (0.5, 0.5)))["loglik"]
        return value >= best["loglik"] - drop

    return [0.0 if kept(0.0) else edge(best["mass"], 0.0, kept), edge(best["mass"], 0.99, kept)]


def alpha_range(tally, n, best, drop=1.92):
    """First beta parameters within drop of the best fit, with b and the mass left free."""
    def kept(log_a):
        a, low, high = 10 ** log_a, -3.0, 3.0

        def value(log_b):
            return likelihood(tally, n, lambda x: log_pmf(x, n, a, 10 ** log_b), None)[0]

        for _ in range(30):
            left, right = low + (high - low) / 3, high - (high - low) / 3
            low, high = (left, high) if value(left) < value(right) else (low, right)
        return value(low) >= best["loglik"] - drop

    top = log10(best["a"])
    return [10 ** edge(top, top - 2, kept), 10 ** edge(top, top + 2, kept)]


def floor_test(tally, n, floor):
    """Largest P-value for "every p is at least floor", from the share of 0 among 0, 1, 2.

    That share is highest when every p equals floor, whatever the mixture."""
    chance = [comb(n, x) * floor ** x * (1 - floor) ** (n - x) for x in range(3)]
    share, few = chance[0] / sum(chance), tally[0] + tally[1] + tally[2]
    return sum(comb(few, x) * share ** x * (1 - share) ** (few - x)
               for x in range(tally[0], few + 1))


# Fits with no functional form: any distribution of p on a grid

def free_fit(tally, n, floor=0.0, mass=True, rounds=3000):
    """EM over all distributions of p on a grid in [floor, 1), plus p=0 if mass."""
    low = max(floor, 1e-4)
    points = [low * (0.995 / low) ** (i / 50) for i in range(51)]
    points += [i / 40 for i in range(1, 40) if i / 40 > low]
    chance = [[(1 - p) ** (n - x) * p ** x * comb(n, x) for p in points] for x in range(n + 1)]
    if mass:
        points.append(0.0)
        for x in range(n + 1):
            chance[x].append(float(x == 0))
    seen = [(x, m) for x, m in tally.items() if m]
    flaws = sum(m for _, m in seen)
    weight = [1 / len(points)] * len(points)
    for _ in range(rounds):
        new = [0.0] * len(points)
        for x, m in seen:
            row = [w * c for w, c in zip(weight, chance[x])]
            scale = m / sum(row) / flaws
            new = [a + r * scale for a, r in zip(new, row)]
        weight = new
    loglik = sum(m * log(sum(w * c for w, c in zip(weight, chance[x]))) for x, m in seen)
    return {"loglik": loglik, "horizons": [
        sum(w * (1 - p) ** k for w, p in zip(weight, points)) for k in HORIZONS]}


def free_fits(tally, n, pool):
    """The same counts under three tails: a mass at 0, and every p at least .01 or .05."""
    shapes = {"mass": (0.1, True), "floor_0.01": (0.01, False), "floor_0.05": (0.05, False)}
    jobs = {name: pool.submit(free_fit, tally, n, *shape) for name, shape in shapes.items()}
    return {name: job.result() for name, job in jobs.items()}


def interval(values, level=0.95):
    values = sorted(values)
    cut = int(len(values) * (1 - level) / 2)
    return [values[cut], values[len(values) - 1 - cut]]


def one_draw(parts, n, seed):
    rng = random.Random(seed)
    tally = total(rng.choices(parts, k=len(parts)))
    beta, massed = fit(tally, n, "beta"), fit(tally, n, "beta+mass")
    return {"curve": [unfound(tally, n, k) for k in range(1, n + 1)],
            "slopes": [slope(tally, n, 1, 3), slope(tally, n, 3, n)],
            "gain_slope": gain_slope(tally, n), "a": beta["a"], "mass": massed["mass"], "massed_a": massed["a"],
            "far": [[fitted_unfound(f, k) for k in HORIZONS] for f in (beta, massed)]}


def repeated(parts, n, pool):
    """Everything we report for one reviewer repeated n times."""
    tally = total(parts)
    fits = {model: fit(tally, n, model) for model in MODELS}
    draws = list(pool.map(partial(one_draw, parts, n), range(DRAWS), chunksize=20))
    best = fits["beta+mass"]
    return {
        "flaws": sum(tally.values()), "clusters": sum(1 for p in parts if p), "reviews": n,
        "tally": [tally[x] for x in range(n + 1)],
        "curve": [unfound(tally, n, k) for k in range(1, n + 1)],
        "curve_interval": [interval([d["curve"][k] for d in draws]) for k in range(n)],
        "slopes": [slope(tally, n, 1, 3), slope(tally, n, 3, n)],
        "gain_slope": gain_slope(tally, n),
        "gain_slope_interval": interval([d["gain_slope"] for d in draws]),
        "slopes_interval": [interval([d["slopes"][i] for d in draws]) for i in (0, 1)],
        "fits": fits, "saturated": saturated(tally), "free": free_fits(tally, n, pool),
        "a_interval": interval([d["a"] for d in draws]),
        "mass_interval": interval([d["mass"] for d in draws]),
        "massed_a_interval": interval([d["massed_a"] for d in draws]),
        "mass_profile": mass_range(tally, n, best),
        "a_profile": alpha_range(tally, n, best),
        "floor_test_0.05": floor_test(tally, n, 0.05),
        "horizons": {model: [fitted_unfound(fits[model], k) for k in HORIZONS]
                     for model in MODELS},
        "horizon_intervals": {
            model: [interval([d["far"][i][j] for d in draws]) for j in range(len(HORIZONS))]
            for i, model in enumerate(("beta", "beta+mass"))},
    }


# Same reviewer again, or another reviewer

def matrix(rows, datasets, origin="external", runs=None):
    """(cluster, flaw) -> reviewer -> runs, dropping flaws with fewer scored runs."""
    out = defaultdict(dict)
    for row in rows:
        if row["dataset"] in datasets and row["list"] == origin:
            out[row["cluster"], row["flaw"]][row["reviewer"]] = row["runs"].replace(".", "")
    if runs:
        out = {k: v for k, v in out.items() if all(len(r) >= runs for r in v.values())}
    return out


def missed_by(row, team):
    """Chance that one random set of reviews misses the flaw; team: reviewer -> reviews."""
    value = 1.0
    for reviewer, k in team.items():
        runs = row[reviewer]
        value *= comb(runs.count("0"), k) / comb(len(runs), k)
    return value


def compare(rows, teams, seed=1, draws=2000):
    """Mean share unfound for each team, and same-minus-mixed with a cluster bootstrap."""
    groups = defaultdict(list)
    for (cluster, _), row in rows.items():
        groups[cluster].append([missed_by(row, team) for team in teams])
    keys, rng = sorted(groups), random.Random(seed)

    def means(chosen):
        values = [v for key in chosen for v in groups[key]]
        return [sum(c) / len(values) for c in zip(*values)]

    samples = [means(rng.choices(keys, k=len(keys))) for _ in range(draws)]
    point = means(keys)
    # The last team is the mixed one; the others repeat one reviewer.
    same = len(teams) - 1
    return {"flaws": len(rows), "clusters": len(keys), "unfound": point,
            "intervals": [interval(c) for c in zip(*samples)],
            "average_same_minus_mixed": sum(point[:same]) / same - point[-1],
            "average_interval": interval([sum(s[:same]) / same - s[-1] for s in samples]),
            "best_same_minus_mixed": min(point[:same]) - point[-1],
            "best_interval": interval([min(s[:same]) - s[-1] for s in samples])}


def different(rows):
    """Eleven reviewers of one set of patches, one review each: pooled curve."""
    out = {}
    for dataset in ("patches-wrong", "patches-correct"):
        parts = defaultdict(Counter)
        for (cluster, _), row in matrix(rows, (dataset,)).items():
            parts[cluster][sum(r == "1" for r in row.values())] += 1
        tally, n, rng = total(parts.values()), 11, random.Random(2)
        parts = list(parts.values())
        samples = [total(rng.choices(parts, k=len(parts))) for _ in range(1000)]
        out[dataset] = {
            "flaws": sum(tally.values()), "tally": [tally[x] for x in range(n + 1)],
            "curve": [unfound(tally, n, k) for k in range(1, n + 1)],
            "curve_interval": [interval([unfound(s, n, k) for s in samples])
                               for k in range(1, n + 1)]}
    return out


def unrelated(found, flaws, k):
    """Share missed by k reviewers if their misses were independent across reviewers."""
    misses = [1 - f / flaws for f in found]
    return sum(map(prod, combinations(misses, k))) / comb(len(misses), k)


def overlap(found, flaws):
    """Law of the number missed by all, if each reviewer's finds fall at random."""
    law = {flaws: 1.0}
    for f in found:
        new = defaultdict(float)
        for left, chance in law.items():
            for hit in range(max(0, f - flaws + left), min(f, left) + 1):
                new[left - hit] += chance * comb(left, hit) * comb(flaws - left, f - hit) / comb(
                    flaws, f)
        law = new
    return law


def all_miss(groups, found, most):
    """Chance that at most this many flaws are missed by everybody, over all programs."""
    law = {0: 1.0}
    for name, (_, tally) in groups.items():
        new = defaultdict(float)
        for (x, p), (y, q) in product(law.items(),
                                      overlap(found[name], sum(tally.values())).items()):
            new[x + y] += p * q
        law = new
    return sum(p for x, p in law.items() if x <= most)


def humans(groups, found):
    """Five programs, four or five inspectors each: curves pooled over programs, k <= 4."""
    def pooled(cells, k):
        flaws = sum(sum(t.values()) for _, t in cells)
        return sum(unfound(t, n, k) * sum(t.values()) for n, t in cells) / flaws

    cells, rng, samples = list(groups.values()), random.Random(3), []
    for _ in range(1000):
        drawn = []
        for n, tally in cells:
            flaws = list(tally.elements())
            drawn.append((n, Counter(rng.choices(flaws, k=len(flaws)))))
        samples.append([pooled(drawn, k) for k in range(1, 5)])
    return {"flaws": sum(sum(t.values()) for _, t in cells),
            "never_found": sum(t[0] for _, t in cells),
            "unrelated_chance": all_miss(groups, found, sum(t[0] for _, t in cells)),
            "curve": [pooled(cells, k) for k in range(1, 5)],
            "curve_interval": [interval(c) for c in zip(*samples)],
            "unrelated_curve": [
                sum(unrelated(found[g], sum(t.values()), k) * sum(t.values())
                    for g, (_, t) in groups.items()) / sum(sum(t.values()) for _, t in cells)
                for k in range(1, 5)],
            "unrelated_never_found": sum(
                unrelated(found[g], sum(t.values()), n) * sum(t.values())
                for g, (n, t) in groups.items()),
            "programs": {name: [unfound(t, n, k) for k in range(1, n + 1)]
                         for name, (n, t) in groups.items()}}


def union_bias(tally, n):
    """What a list made only of found flaws does to s(n): drop the never-found ones."""
    seen = Counter({x: m for x, m in tally.items() if x})
    return [unfound(seen, n, k) for k in range(1, n + 1)]


# How many reviews and flaws would tell a mass from a power law?

def expected_gap(n, a, b, mass):
    """Expected log-likelihood loss per flaw of the best plain beta when a mass is true."""
    truth = {x: (1 - mass) * exp(log_pmf(x, n, a, b)) + (mass if x == 0 else 0)
             for x in range(n + 1)}
    plain = fit_beta(truth, n, 0.0, ((-1.5, 0.0), (0.0, 0.0)))
    return saturated(truth) - plain["loglik"], plain


def flaws_needed(n, a, b, mass):
    """Independent flaws for 80% power in a 5% test of mass = 0 (normal approximation)."""
    gap, plain = expected_gap(n, a, b, mass)
    return (1.645 + 0.842) ** 2 / (2 * gap), plain


def rejects(n, a, b, mass, flaws, seed):
    """Simulate one experiment; does the likelihood-ratio test reject mass = 0?"""
    rng, tally = random.Random(seed), Counter()
    for _ in range(flaws):
        p = 0.0 if rng.random() < mass else rng.betavariate(a, b)
        tally[sum(rng.random() < p for _ in range(n))] += 1
    gain = fit(tally, n, "beta+mass")["loglik"] - fit(tally, n, "beta")["loglik"]
    return 2 * gain > 2.706


def slope_error(n, a, b, mass):
    """gain_slope for a beta with a mass at 0, and its standard error times sqrt(flaws)."""
    chance = {x: (1 - mass) * exp(log_pmf(x, n, a, b)) + mass * (x == 0) for x in range(n + 1)}
    low, high = n // 5, 4 * n // 5
    means = gain(chance, n, low), gain(chance, n, high)
    variance = sum(c * (gain({x: 1}, n, low) / means[0] - gain({x: 1}, n, high) / means[1]) ** 2
                   for x, c in chance.items())
    return log(means[0] / means[1]) / log(4), variance ** 0.5 / log(4)


def _reject(arguments):
    return rejects(*arguments)


def power(n, a, b, mass, flaws, pool, draws=400):
    jobs = ((n, a, b, mass, flaws, seed) for seed in range(draws))
    return sum(pool.map(_reject, jobs, chunksize=10)) / draws


def compute():
    rows, counted = detections(), tallies()
    out = {"draws": DRAWS, "horizons": list(HORIZONS)}
    with ProcessPoolExecutor(4) as pool:
        out["repeated"] = {
            f"{dataset}/{reviewer}": repeated(*clusters(rows, dataset, reviewer), pool)
            for dataset, reviewer in TEN_PASS}
        real = counted["firmware-real"]["file"][1]
        out["firmware"] = {"tally": [real[x] for x in range(11)],
                           "curve": [unfound(real, 10, k) for k in range(1, 11)]}
        for name in ("validation/haiku", "martian/haiku"):
            cell = out["repeated"][name]
            tally = Counter(dict(enumerate(cell["tally"])))
            cell["union_curve"] = union_bias(tally, 10)

        opus, sonnet = "claude-opus-5.6", "claude-sonnet-5.6"
        merged = matrix(rows, ("merged",))
        out["pairs"] = {"merged": compare(
            merged, ({opus: 2}, {sonnet: 2}, {opus: 1, sonnet: 1}))}
        out["pairs"]["merged_question"] = compare(
            merged, ({opus: 2}, {opus: 1, opus + "-other-question": 1}))
        out["merged_found"] = {name: sum("1" in row[name] for row in merged.values())
                               for name in next(iter(merged.values()))}
        original = [r for r in next(iter(merged.values())) if not r.endswith("question")]
        out["merged_missed_by_ten"] = sum(
            all("1" not in row[r] for r in original) for row in merged.values())
        out["merged_missed_by_all"] = sum(
            all("1" not in r for r in row.values()) for row in merged.values())
        trio = ("codex", "claude", "agy")
        for name, datasets in (("cross_planted", ("cross-planted",)),
                               ("cross_real", ("cross-real",))):
            full = matrix(rows, datasets, runs=3)
            out["pairs"][name] = compare(
                full, (*({r: 3} for r in trio), {r: 1 for r in trio}))
            out["pairs"][name]["tallies"] = {
                r: [sum(row[r].count("1") == x for row in full.values()) for x in range(4)]
                for r in trio}
        out["different"] = different(rows)
        out["humans"] = humans(counted["inspection"], yields())

        design = []
        cases = [(a, 1.0, mass) for a, mass in product((0.3, 0.6, 1.0), (0.1, 0.3))]
        for (a, b, mass), n in product([*cases, (0.381, 0.457, 0.223)], (10, 40, 100)):
            need, plain = flaws_needed(n, a, b, mass)
            design.append({"a": a, "b": b, "mass": mass, "reviews": n, "flaws": need,
                           "plain_a": plain["a"]})
        out["slope_design"] = []
        for a, b, mass in ((0.072, 0.591, 0), (0.213, 0.401, 0), (0.381, 0.457, 0.223),
                           (0.6, 1, 0), (0.6, 1, 0.3), (1, 1, 0), (1, 1, 0.3), (20, 180, 0)):
            for n in (10, 40):
                value, error = slope_error(n, a, b, mass)
                out["slope_design"].append({"a": a, "b": b, "mass": mass, "reviews": n,
                                            "gain_slope": value,
                                            "error_300": error / 300 ** 0.5})
        out["design"] = design
        out["power"] = [
            {"a": a, "b": b, "mass": mass, "reviews": n, "flaws": flaws,
             "power": power(n, a, b, mass, flaws, pool)}
            for a, b, mass, n, flaws in (
                (0.6, 1.0, 0.3, 40, 111), (1.0, 1.0, 0.3, 100, 22), (0.381, 0.457, 0.223, 40, 327),
                (0.6, 1.0, 0.0, 40, 300))]
    return out


def rounded(value):
    if isinstance(value, float):
        return float(f"{value:.5g}")
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [rounded(v) for v in value]
    return value


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    text = json.dumps(rounded(compute()), indent=1) + "\n"
    if arguments.write:
        RESULTS.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
