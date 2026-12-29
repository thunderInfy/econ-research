"""Exact human entry check with AI review and direct human work before dispatch."""
from fractions import Fraction as F

# Per task, the fast and slow models rent at $1/hour and produce 9 and 1.
# Each receives half of every AI order. Only the slow half might transfer.
FAST, SLOW = F(1, 9), F(1)
FIXED = 36 + 60  # instruction and return, seconds per transfer
CAP, OUTSIDE = F(2, 5), 1  # hours per human specialist and reservation wage


def market(review):
    k = F(FIXED + review, 3600)
    cost = (FAST + min(SLOW, FAST + k)) / 2
    # Equal task prices imply equal inputs z and harmonic output Q = z.
    # Each marginal product is 1/2, so the final price is twice the task price.
    z = 8 - 8 * cost
    assert 2 - z / 4 == 2 * cost
    # Even at the local cost ceiling, demand exceeds full human production.
    # The weak task pays only cost per hour. Each human works on the strong one.
    assert cost < OUTSIDE and z >= F(32, 9) > 6 * CAP
    bid = 6 * cost
    low = CAP if bid > OUTSIDE else F(0)
    high = CAP if bid >= OUTSIDE else F(0)
    # Each task clears independently. Positive rental demand at both endpoints
    # also suffices for every intermediate allocation by linearity.
    for hours in (low, high):
        ai = z - 6 * hours
        assert ai > 0 and 6 * hours + ai == z
        assert (ai / 2) * FAST + (ai / 2) * min(SLOW, FAST + k) == ai * cost
    return cost, z, (low, high)


def main():
    tie = 2 * (F(OUTSIDE, 6) - FAST) * 3600
    assert tie == 400 and tie - FIXED == 304
    assert market(303)[2] == (0, 0)
    assert market(304) == (F(1, 6), F(20, 3), (0, CAP))
    assert market(305)[2] == (CAP, CAP)
    stop = (SLOW - FAST) * 3600 - FIXED
    assert stop == 3104 and market(stop - 1)[0] < F(5, 9)
    assert market(stop) == market(stop + 1) == (F(5, 9), F(32, 9), (CAP, CAP))
    print("400 s per transfer leaves 304 s of AI review. At the tie each human "
          "can work 0 to 2/5 hours. Delivered cost stops rising at 3104 s of review.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for the handoff check")
    main()
