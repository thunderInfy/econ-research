"""Check the two equal-price generalists in the roster comparison."""
from decimal import Decimal
from pathlib import Path
from runpy import run_path

solver = run_path(str(Path(__file__).resolve().parent / "verifier/verify.py"))
base = dict(solver["cases"]())["pair-GG"]
if base["r"] != [Decimal(1), Decimal("1.2")] or base["y"] != [[5, 5], [5, 5]]:
    raise ValueError("unexpected generalist benchmark")

# Only the duplicate's rent changes. Rental allocations may differ at a tie.
for rents in (base["r"], [Decimal(1), Decimal(1)]):
    row = solver["solve"]("GG", **dict(base, r=rents))
    lower, upper = row["ranges"]["H"]
    for actual, expected in ((row["Q"], "6.4"), (lower, ".8"), (upper, ".8")):
        if abs(actual - Decimal(expected)) >= Decimal("1e-60"):
            raise ValueError((rents, actual, expected))
    print(f"GG rents {rents[0]}, {rents[1]}: Q = {row['Q']:.1f}, "
          f"H = [{lower:.1f}, {upper:.1f}], {len(row['vertices'])} vertices")
