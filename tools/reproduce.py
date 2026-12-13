"""Rebuild the two featured examples and their charts with standard Python."""
import subprocess
import sys
from pathlib import Path

from figures import draw_horizons, draw_replication

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "replications" / "2002-lo-sharpe-ratios"
STUDY = ROOT / "studies" / "return-persistence"


def main() -> None:
    for folder in (PAPER, STUDY):
        subprocess.run([sys.executable, "run.py"], cwd=folder, check=True)
    draw_replication(PAPER / "results")
    draw_horizons(STUDY / "results")
    print("Rebuilt both CSV tables and SVG figures.")


if __name__ == "__main__":
    main()
