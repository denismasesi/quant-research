"""Make the README figures directly from the research CSVs. No graphics packages."""
import csv
from pathlib import Path
from xml.sax.saxutils import escape

INK = "#0c2133"
GRID = "#2b4153"
WHITE = "#f6fafb"
PALE = "#b3c7d4"
MINT = "#53e2c5"
GOLD = "#ffc06c"


def read_table(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Chart:
    def __init__(self, title: str, desc: str, bg: str, height: int = 492):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" '
            f'viewBox="0 0 1100 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            f'<rect width="1100" height="{height}" fill="{bg}" rx="16"/>',
            '<g font-family="Arial, Helvetica, sans-serif">',
        ]

    def text(self, x, y, value, size, color, weight=400, anchor="start", spacing=0):
        self.parts.append(
            f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}">'
            f'{escape(str(value))}</text>'
        )

    def line(self, pts, color, width=1.5, dash="none"):
        coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        self.parts.append(f'<polyline points="{coords}" fill="none" stroke="{color}" '
                          f'stroke-width="{width}" stroke-linecap="round" '
                          f'stroke-linejoin="round" stroke-dasharray="{dash}"/>')

    def dot(self, x, y, r, color, border):
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}" '
                          f'stroke="{border}" stroke-width="2.2"/>')

    def save(self, path):
        path.write_text("\n".join([*self.parts, "</g>", "</svg>", ""]), encoding="utf-8",
                        newline="\n")


def draw_horizons(folder: Path) -> None:
    rows = read_table(folder / "horizons.csv")
    title = "One monthly Sharpe, three annual values"
    chart = Chart(title, "Multipliers for sums of one to twelve monthly excess returns. "
                  "The two correlated models agree for two months, then diverge.", INK)
    chart.text(46, 46, "01    /    RETURN PERSISTENCE", 16, MINT, 700, spacing=2)
    chart.text(46, 91, title, 36, WHITE, 700)
    chart.text(46, 126, "MA(1) and AR(1) both have a correlation of 0.40 between adjacent months.",
               21, PALE)

    def x(q):
        return 93 + (q - 1) * 66

    def y(factor):
        return 399 - (factor - 1) * 94

    for tick in (1, 1.5, 2, 2.5, 3, 3.5):
        chart.line([(x(1), y(tick)), (x(12), y(tick))], GRID)
        chart.text(73, y(tick) + 6, f"{tick:.1f}×", 17, PALE, anchor="end")
    for q in range(1, 13):
        chart.text(x(q), 433, q, 18, PALE, anchor="middle")
    chart.text(456, 470, "Months aggregated", 19, PALE, anchor="middle")
    for key, label, color, offset in (
        ("uncorrelated", "Uncorrelated", WHITE, 0),
        ("ma1", "MA(1)", MINT, -5),
        ("ar1", "AR(1)", GOLD, 8),
    ):
        pts = [(x(int(r["months"])), y(float(r[key]))) for r in rows]
        dashed = key == "uncorrelated"
        chart.line(pts, color, 3 if dashed else 4, "8 8" if dashed else "none")
        for px, py in pts[2:-1]:
            if not dashed:
                chart.dot(px, py, 4.5, color, INK)
        ex, ey = pts[-1]
        chart.dot(ex, ey, 6, color, INK)
        chart.text(841, ey + 7 + offset, label, 19, color, 700)
        chart.text(1056, ey + 7 + offset, f'{float(rows[-1][key]):.2f}×',
                   24, color, 700, "end")
    chart.dot(x(1), y(1), 5, WHITE, INK)
    chart.dot(x(2), y(float(rows[1]["ma1"])), 5, WHITE, INK)
    chart.save(folder / "horizons.svg")


def draw_replication(folder: Path) -> None:
    rows = read_table(folder / "comparison.csv")
    title = "The annual multiplier falls as persistence rises"
    chart = Chart(title, "Annualization of monthly Sharpe under an AR(1) model. "
                  "Each point is a computed row of Lo (2002), Table 2, q = 12.", "#f5f5ef")
    teal, muted, grid = "#007364", "#465c69", "#cfdad7"
    chart.text(46, 46, "LO (2002)    /    TABLE 2    /    12 MONTHS", 16, teal, 700, spacing=2)
    chart.text(46, 91, title, 35, INK, 700)
    chart.text(46, 126, "Each dot gives the annual Sharpe ratio divided by the monthly Sharpe ratio.",
               21, muted)

    def x(rho):
        return 100 + (rho + 0.9) * 520

    def y(factor):
        return 398 - factor * 19

    for tick in (0, 3, 6, 9, 12):
        chart.line([(x(-0.9), y(tick)), (x(0.9), y(tick))], grid)
        chart.text(75, y(tick) + 6, f"{tick}×", 17, muted, anchor="end")
    for tick in (-0.9, -0.6, -0.3, 0, 0.3, 0.6, 0.9):
        chart.text(x(tick), 432, f"{tick:.1f}".replace("-", "−"), 18, muted, anchor="middle")
    chart.text(x(0), 470, "Correlation between adjacent months", 19, muted, anchor="middle")
    pts = [(x(float(r["rho"])), y(float(r["computed"]))) for r in rows]
    chart.line([(x(0), y(12)), (x(0), y(0))], "#86a19e", 1.8, "4 6")
    chart.line(pts, teal, 3.8)
    for px, py in pts:
        chart.dot(px, py, 5.6, teal, "#f5f5ef")
    for i, dx, dy, anchor in ((0, 20, 6, "start"), (9, 15, -24, "start"), (18, 0, -22, "end")):
        px, py = pts[i]
        chart.text(px + dx, py + dy, f'{float(rows[i]["computed"]):.2f}×',
                   21, INK, 700, anchor)
    chart.save(folder / "annualization.svg")
