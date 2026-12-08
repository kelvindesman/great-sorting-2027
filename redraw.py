"""Redraw three charts from The Great Sorting 2027 using only the CSVs in data/.

Standard library only. Writes SVG files to out/.
    python3 redraw.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)


def rows(name):
    with open(os.path.join(HERE, "data", name), newline="") as f:
        return list(csv.DictReader(f))


def official():
    return {(r["series"], r["period"]): float(r["value"]) for r in rows("official-bps-sakernas.csv")}


def svg(name, w, h, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="13">'
                f'<rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>')
    print("wrote", os.path.join("out", name))


def approx(v):
    if v < 0:
        return f"about −{round(abs(v) * 100) * 10_000:,}"
    return f"+{v:.2f} million"


def hero(o):
    # Underemployed, Aug 2025 (derived): 7.91% of 146.54M employed; Aug 2026: 12.84M.
    under_2025 = o[("underemployment_rate", "2025-08")] / 100 * o[("employed_people", "2025-08")]
    d_under = o[("underemployed_people", "2026-08")] - under_2025
    # Unemployed, Aug 2025 (derived): labour force = employed / (1 - rate).
    lf_2025 = o[("employed_people", "2025-08")] / (1 - o[("open_unemployment_rate", "2025-08")] / 100)
    d_unemp = o[("unemployed_people", "2026-08")] - lf_2025 * o[("open_unemployment_rate", "2025-08")] / 100
    m = max(abs(d_under), abs(d_unemp))
    W = 640
    b = f'<text x="20" y="28" font-size="16" font-weight="bold">Change in people, Aug 2025 to Aug 2026 (derived)</text>'
    for i, (lab, v, c) in enumerate([("Unemployed", d_unemp, "#c7c7cc"), ("Underemployed", d_under, "#006edc")]):
        y = 60 + i * 60
        wbar = abs(v) / m * (W - 260)
        b += f'<text x="20" y="{y + 20}">{lab}</text><rect x="150" y="{y}" width="{wbar:.1f}" height="28" fill="{c}"/>'
        b += f'<text x="{150 + wbar + 8:.1f}" y="{y + 20}">{approx(v)}</text>'
    b += '<text x="20" y="205" font-size="11">Derived from BPS Sakernas via Katadata. With published rounding, the fall in unemployed is about 76,000 to 103,000.</text>'
    svg("hero.svg", W, 220, b)


def tpt(o):
    pts = sorted((int(p[:4]), v) for (s, p), v in o.items() if s == "open_unemployment_rate")
    W, H, L, T, B = 640, 320, 50, 40, 40
    X = lambda yr: L + (yr - 2019) / 7 * (W - L - 20)
    Y = lambda v: T + (8 - v) / 5 * (H - T - B)
    b = '<text x="20" y="24" font-size="16" font-weight="bold">Open unemployment rate, every August</text>'
    for v in range(3, 9):
        b += f'<line x1="{L}" x2="{W - 20}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#eee"/><text x="{L - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v}%</text>'
    b += '<polyline fill="none" stroke="#006edc" stroke-width="2.5" points="' + " ".join(f"{X(yr):.1f},{Y(v):.1f}" for yr, v in pts) + '"/>'
    for yr, v in pts:
        b += f'<circle cx="{X(yr):.1f}" cy="{Y(v):.1f}" r="4" fill="#006edc"/><text x="{X(yr):.1f}" y="{H - 14}" text-anchor="middle">{yr}</text>'
    b += f'<text x="20" y="{H + 6}" font-size="11">BPS Sakernas, August releases as first published; 2026 via Katadata. 2019 on pre-2020-census weights (5.28%).</text>'
    svg("unemployment-rate.svg", W, H + 12, b)


def glints_pay():
    pts = [(int(r["year"]), float(r["real_median_oct2026"])) for r in rows("advertised-pay-indonesia-2026-11.csv") if r["series"] == "glints"]
    W, H, L, T, B = 640, 320, 80, 40, 40
    X = lambda yr: L + (yr - 2021) / 5 * (W - L - 90)
    Y = lambda v: T + (10e6 - v) / 10e6 * (H - T - B)
    b = '<text x="20" y="24" font-size="16" font-weight="bold">Glints median advertised pay, Oct 2026 rupiah</text>'
    for v in range(0, 11, 2):
        b += f'<line x1="{L}" x2="{W - 30}" y1="{Y(v * 1e6):.1f}" y2="{Y(v * 1e6):.1f}" stroke="#eee"/><text x="{L - 8}" y="{Y(v * 1e6) + 4:.1f}" text-anchor="end">Rp{v}M</text>'
    for yr, v in pts:
        b += f'<circle cx="{X(yr):.1f}" cy="{Y(v):.1f}" r="5" fill="#006edc"/><text x="{X(yr) + 9:.1f}" y="{Y(v) + 4:.1f}">Rp{v / 1e6:.1f}M</text><text x="{X(yr):.1f}" y="{H - 14}" text-anchor="middle">{yr}</text>'
    b += f'<text x="20" y="{H + 13}" font-size="11">2021–2025 from archived Glints pages; 2026 from our live feed, so the years sample differently.</text>'
    svg("glints-advertised-pay.svg", W, H + 20, b)


if __name__ == "__main__":
    o = official()
    hero(o)
    tpt(o)
    glints_pay()
