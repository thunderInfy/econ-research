"""Exact volume restrictions. All costs, totals and quantities are rational."""
from fractions import Fraction as F


def require(condition, context):
    if not condition:
        raise ValueError(context)


def assisted_interval(rates, budgets, totals, costs):
    """Theorem 1 at a solo price tie. Return the closed optional interval."""
    x0, y0 = totals
    u2 = (F(x0)/y0)**2
    bill = k = 0
    remaining = F(x0)
    caps = []
    for (x, y), time, cost in zip(rates, budgets, costs, strict=True):
        require(time > 0 and cost >= 0 and min(x, y) > 0, "invalid tie inputs")
        if cost:
            caps.append(F(time)/cost)
        bill += max(x, u2*y)*cost
        if x > u2*y:
            k += x*cost
            remaining -= x*time
    require(bill == 1 and remaining >= 0 and k <= 1, "expected solo price tie")
    if k < 1:
        caps.append(remaining/(1-k))
    return F(0), min(caps)


def check_help(rates, budgets, totals, costs, quantity, required=False):
    low, high = assisted_interval(rates, budgets, totals, costs)
    require(low <= quantity <= high, "help outside optimal interval")
    if required:
        require(quantity == totals[0], "compulsory tie needs all code")


def transfers(methods, quantities, totals, rates, w, tau):
    """Decode physical files, indexed by task then origin. Either flag is harmless
    on an absent origin. This checks the optimal policy on the mirror roster.
    """
    a, b = rates[0]
    require(tuple(rates[1]) == (b, a) and a >= b > 0 and 0 <= w <= 1 and tau >= 0,
            "invalid mirror inputs")
    stop = F(1)/b - F(1)/a
    target = 1/(F(1)/a + (1-w)*min(tau, stop))
    require(tuple(totals) == (target, target), "mirror totals")
    sent = [[F(0), F(0)] for _ in range(2)]
    volume = [0, 0]
    for (name, j, _), q in zip(methods, quantities, strict=True):
        require(q >= 0 and name[0] == 'XY'[j] and name[1:] in ('00','01','10','11'),
                "invalid policy")
        volume[j] += q
        for i in (0, 1):
            if name[1+i] == "1":
                sent[j][i] += q*(w if i == j else 1-w)
    require(volume == list(totals), "policy quantities")
    if a == b and not tau:
        return sent  # Both desks have the same speed. The budget check still applies.
    for j in (0, 1):
        require(sent[j][j] == 0, "outbound from fast or balanced desk")
    x, y = sent[0][1], sent[1][0]
    require(0 <= x == y <= (1-w)*target, "unequal or excessive slow transfers")
    if tau != stop:
        require(x == ((1-w)*target if tau < stop else 0), "wrong slow transfers")
    return sent
