"""Compare two autocorrelation profiles with identical lag-one correlations."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHI = 0.4     # AR(1) coefficient
THETA = 0.5   # MA(1) coefficient, giving theta / (1 + theta**2) = 0.4


def multiplier(acf: list[float]) -> float:
    """Scale a population Sharpe using a valid autocorrelation sequence from lag 0."""
    if not acf or acf[0] != 1:
        raise ValueError("Start the autocorrelation sequence at lag zero with 1.")
    n = len(acf)
    # Sum the entire n x n correlation matrix, including the diagonal.
    variance = math.fsum(acf[abs(i - j)] for i in range(n) for j in range(n))
    if variance <= 0:
        raise ValueError("Aggregate variance must be positive.")
    return n / math.sqrt(variance)


def factors(q: int) -> tuple[float, float, float]:
    if q < 1:
        raise ValueError("Horizon must be positive.")
    ma_rho = THETA / (1 + THETA**2)
    ar = [PHI**k for k in range(q)]
    ma = [1.0] + [ma_rho if k == 1 else 0.0 for k in range(1, q)]
    return math.sqrt(q), multiplier(ma), multiplier(ar)


def main() -> None:
    if not math.isclose(PHI, THETA / (1 + THETA**2)):
        raise ValueError("The two models must have the same lag-one correlation.")
    path = HERE / "results" / "horizons.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(["months", "uncorrelated", "ma1", "ar1", "ma1_minus_ar1"])
        for q in range(1, 13):
            base, ma, ar = factors(q)
            out.writerow([q, *(f"{v:.8f}" for v in (base, ma, ar, ma - ar))])
    print(f"12 months: uncorrelated {base:.4f} | MA(1) {ma:.4f} | AR(1) {ar:.4f}")


if __name__ == "__main__":
    main()
