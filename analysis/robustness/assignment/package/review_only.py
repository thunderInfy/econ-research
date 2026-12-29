"""Reoptimize both rosters while varying only seconds of review per transfer."""
from fractions import Fraction as F
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import experiment
from rules import require, transfers
from verify import verify

D, S = F(36, 3600), F(60, 3600)
W = F(1, 2)
RANK, STOP = 544, 3104
STEP = F(3600, 10**8)
SECONDS = sorted([F(624)] + [t+i*STEP for t in (RANK, STOP) for i in (-1, 0, 1)])
GENERAL = ((5, 5), (5, 5))
MIRROR = ((9, 1), (1, 9))


def optimum(rates, seconds):
    r = seconds/3600
    tau = D+S+r
    methods = experiment.home(rates, W, D, S, r)
    row = experiment.solve(methods, (F(1), F(1)))
    require(row["gap"] == 0, "review optimum must be exact")
    params = dict(rates=rates, w=W, d=D, s=S, r=r, tau=tau)
    row.update(label="home", params=params, prediction=row["H"])
    return certify(row)


def certify(row):
    verify(row)
    p = row["params"]
    sent = transfers(row["methods"], row["q"], row["z"], p["rates"], p["w"], p["tau"])
    return dict(row, sent=sent)


def tie_witness(row, alpha, beta=None):
    """Mix all-local and all-slow policies by task. Recheck against the solved bound."""
    if beta is None:
        beta = alpha
    q = []
    for name, j, _ in row["methods"]:
        fraction = (alpha, beta)[j]
        remote = ("X01", "Y10")[j]
        weight = fraction if name == remote else (1-fraction if name.endswith("00") else 0)
        q.append(row["z"][j]*weight)
    return certify(dict(row, q=q))


def run():
    require((F(1,5)-F(1,9))/(1-W)*3600 == RANK+36+60 and
            (1-F(1,9))*3600 == STOP+36+60, "cutoff units")
    rows = []
    for seconds in SECONDS:
        general, mirror = [optimum(rates, seconds) for rates in (GENERAL, MIRROR)]
        m = mirror["H"]
        require(general["H"] == 5 and general["sent"] == [[0, 0], [0, 0]],
                "balanced control")
        require((m > 5) - (m < 5) == (seconds < RANK) - (seconds > RANK), "ranking")
        tx, ty = mirror["sent"][0][1], mirror["sent"][1][0]
        require(tx == ty, "common transfer volume")
        if seconds < STOP:
            require(tx == m/2 and m > F(9,5), "all slow files must move")
        else:
            require(m == F(9,5) and (seconds == STOP or tx == 0), "local plateau")
        if RANK < seconds < STOP:
            require(m < general["H"] and tx == ty == m/2 > 0, "strict interior")
        item = dict(review_seconds=seconds, total_seconds=seconds+96,
                    general=general, mirror=mirror)
        if seconds == STOP:
            item["tie_witnesses"] = []
            for alpha in (F(0), F(1,3), F(1)):
                plan = tie_witness(mirror, alpha)
                require(plan["sent"] == [[0, alpha*F(9,10)], [alpha*F(9,10), 0]],
                        "stop witness")
                item["tie_witnesses"].append(dict(fraction=alpha, plan=plan))
        rows.append(item)
    return rows


def compare(rows, extras, baseline, referee):
    """Match the six archived pairs. Check physical flows using unchanged referee code."""
    reference = {tuple(map(F, v["hours"])): tuple(map(F, v["outputs"]))
                 for v in extras["review_only"]}
    require(len(reference) == 6 and [v["review_seconds"] for v in rows] == SECONDS,
            "review design")
    for item in rows:
        seconds = item["review_seconds"]
        hours = (D, S, seconds/3600)
        outputs = item["general"]["H"], item["mirror"]["H"]
        if seconds == 624:
            for rates, h in zip((GENERAL, MIRROR), outputs, strict=True):
                match, = [c for c in baseline if c["label"] == "home"
                          and F(c["params"]["w"]) == W and F(c["params"]["tau"]) == F(".2")
                          and F(c["params"]["rates"][0][0]) == rates[0][0]]
                require(F(match["H"]) == h == F(match["upper"]), "12-minute comparison")
        else:
            require(reference.pop(hours) == outputs, "referee extras")
        plans = [item["general"], item["mirror"]]
        plans += [v["plan"] for v in item.get("tie_witnesses", [])]
        for plan in plans:
            par = plan["params"]
            require((par["d"], par["s"], par["r"]) == hours and par["w"] == W,
                    "control drift")
            flows = {}
            for j in (0, 1):
                for i in (0, 1):
                    t = plan["sent"][j][i]
                    flows[j,i,i] = plan["z"][j]/2-t
                    flows[j,i,1-i] = t
            checked = referee.file_check(par["rates"][0][0]-5, W, sum(hours), flows,
                                         plan["prices"], plan["p"], split=hours)
            require(checked["lo"] == checked["hi"] == plan["H"], "file certificate")
    require(not reference, "omitted review comparison")


if __name__ == "__main__":
    (ROOT/"review_only.json").write_bytes(experiment.encode(run()))
