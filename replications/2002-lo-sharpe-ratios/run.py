"""Check the q=12 column of Lo (2002), Table 2. See README.md for source."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ar_multiplier(q: int, rho: float) -> float:
    """Lo's equation 20 with the AR(1) autocorrelations from equation 21."""
    if q < 1 or not -1 < rho < 1:
        raise ValueError("Expected a positive horizon and -1 < rho < 1.")
    # There are q-k pairs of months at lag k. Count both matrix triangles.
    cross = math.fsum((q - k) * rho**k for k in range(1, q))
    return q / math.sqrt(q + 2 * cross)


def main() -> None:
    with (HERE / "targets.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    if [float(r["rho"]) for r in rows] != [i / 10 for i in range(-9, 10)]:
        raise ValueError("Expected the 19 distinct Table 2 inputs in ascending order.")

    results = HERE / "results"
    results.mkdir(exist_ok=True)
    matches = 0
    with (results / "comparison.csv").open("w", encoding="utf-8", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(["rho", "reported", "computed", "computed_minus_reported", "match_2dp"])
        for row in rows:
            estimate = ar_multiplier(12, float(row["rho"]))
            delta = estimate - float(row["reported"])
            match = f"{estimate:.2f}" == row["reported"]
            matches += match
            out.writerow([row["rho"], row["reported"], f"{estimate:.8f}",
                          f"{delta:.8f}", "yes" if match else "no"])
    print(f"Lo (2002), Table 2, q=12: {matches}/{len(rows)} match at two decimals.")
    if matches != len(rows):
        raise SystemExit("Inspect results/comparison.csv for differences.")


if __name__ == "__main__":
    main()
