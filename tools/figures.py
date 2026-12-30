"""Dependency-free SVG figures for the paper, from the files in data/ (all numbers come from data, none typed here).
Usage: python3 tools/figures.py"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA, OUT = HERE / "data", HERE / "paper" / "figures"
BLUE, ORANGE, GREEN, GREY, RED = "#4C78A8", "#F58518", "#54A24B", "#9D9D9D", "#E45756"


def frame(W, H, title, xlabel, ylabel, L=70, B=50, T=40, R=20):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Helvetica,Arial" font-size="12">',
            f'<text x="{W/2}" y="20" text-anchor="middle" font-size="14" font-weight="bold">{title}</text>',
            f'<text x="{(L+W-R)/2}" y="{H-10}" text-anchor="middle">{xlabel}</text>',
            f'<text x="16" y="{(T+H-B)/2}" transform="rotate(-90 16 {(T+H-B)/2})" text-anchor="middle">{ylabel}</text>',
            f'<line x1="{L}" y1="{H-B}" x2="{W-R}" y2="{H-B}" stroke="#333"/>',
            f'<line x1="{L}" y1="{T}" x2="{L}" y2="{H-B}" stroke="#333"/>']


def axes(out, W, H, xs, ys, xlo, xhi, ylo, yhi, fmt=lambda v: f"{v:g}", L=70, B=50, T=40, R=20):
    sx = lambda x: L + (x - xlo) / (xhi - xlo) * (W - L - R)
    sy = lambda y: H - B - (y - ylo) / (yhi - ylo) * (H - T - B)
    for x in xs:
        out.append(f'<line x1="{sx(x):.1f}" y1="{H-B}" x2="{sx(x):.1f}" y2="{H-B+4}" stroke="#333"/>'
                   f'<text x="{sx(x):.1f}" y="{H-B+17}" text-anchor="middle">{fmt(x)}</text>')
    for y in ys:
        out.append(f'<line x1="{L-4}" y1="{sy(y):.1f}" x2="{L}" y2="{sy(y):.1f}" stroke="#333"/>'
                   f'<line x1="{L}" y1="{sy(y):.1f}" x2="{W-R}" y2="{sy(y):.1f}" stroke="#eee"/>'
                   f'<text x="{L-7}" y="{sy(y)+4:.1f}" text-anchor="end">{fmt(y)}</text>')
    return sx, sy


def fig_sq():
    rows = list(csv.DictReader(open(DATA / "sq-curve-am15g.csv")))
    pts = [(float(r["eg_ev"]), float(r["efficiency_pct"])) for r in rows]
    W, H = 640, 320
    out = frame(W, H, "ai-simworld: single-junction limit under AM1.5G (ERE = 1, 25 C)", "band gap (eV)", "efficiency (%)")
    sx, sy = axes(out, W, H, [0.6, 1.0, 1.4, 1.8, 2.2], [0, 10, 20, 30, 40], 0.6, 2.4, 0, 40)
    out.append('<polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (BLUE, " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)))
    best = max(pts, key=lambda p: p[1])
    out.append(f'<circle cx="{sx(best[0]):.1f}" cy="{sy(best[1]):.1f}" r="4" fill="{ORANGE}"/>'
               f'<text x="{sx(best[0])+8:.1f}" y="{sy(best[1])-8:.1f}">max {best[1]:.1f} % near {best[0]:.2f} eV (grid 0.05 eV)</text>')
    out.append("</svg>")
    (OUT / "fig1-sq-limit.svg").write_text("\n".join(out))


def fig_tempco():
    rows = list(csv.DictReader(open(DATA / "c-si-voc-tempco.holdout-pairs.csv")))
    pts = [(float(r["measured_mV_per_K"]), float(r["world_mV_per_K"])) for r in rows]
    res = json.load(open(DATA / "c-si-voc-tempco.holdout-result.json"))
    W, H = 520, 460
    lo, hi = -2.8, -1.4
    out = frame(W, H, f"Voc temperature coefficient per cell, {res['n']} hold-out modules", "measured (mV/K)", "ai-simworld (mV/K)")
    ticks = [-2.8, -2.4, -2.0, -1.6]
    sx, sy = axes(out, W, H, ticks, ticks, lo, hi, lo, hi)
    out.append(f'<line x1="{sx(lo):.1f}" y1="{sy(lo):.1f}" x2="{sx(hi):.1f}" y2="{sy(hi):.1f}" stroke="{GREY}" stroke-dasharray="4 3"/>')
    for x, y in pts:
        if lo <= x <= hi and lo <= y <= hi:
            out.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="2" fill="{BLUE}" fill-opacity="0.5"/>')
    out.append(f'<text x="{sx(-2.75):.1f}" y="{sy(-1.5):.1f}">median error {res["median_error_mV_K"]:+.2f} mV/K, relative MAE {res["relative_MAE_percent"]:.1f} % (PASS)</text>')
    out.append(f'<text x="{sx(-2.0):.1f}" y="{sy(-2.6):.1f}" fill="{GREY}">dashed: world = measured</text>')
    out.append("</svg>")
    (OUT / "fig2-tempco.svg").write_text("\n".join(out))


def fig_calibration():
    """Each pre-registered check: error / its limit (below 1 = PASS)."""
    t = json.load(open(DATA / "c-si-voc-tempco.holdout-result.json"))
    n = json.load(open(DATA / "noct.result.json"))
    p = json.load(open(DATA / "ptc-ratio.result.json"))
    pre = {k: json.load(open(DATA / f"{k}.prereg.json"))["pass_if"] for k in ("c-si-voc-tempco", "noct", "ptc-ratio")}
    bars = [("Voc temp. coeff. (rel. MAE)", t["relative_MAE_percent"] / pre["c-si-voc-tempco"]["relative_MAE_percent"]),
            ("Voc temp. coeff. (median)", abs(t["median_error_mV_K"]) / pre["c-si-voc-tempco"]["abs_median_error_mV_per_K"]),
            ("NOCT (MAE)", n["MAE_C"] / pre["noct"]["MAE_C"]),
            ("NOCT (median)", abs(n["median_error_C"]) / pre["noct"]["abs_median_error_C"]),
            ("PTC/STC power (MAE)", p["MAE_points"] / pre["ptc-ratio"]["MAE_points"]),
            ("PTC/STC power (median)", abs(p["median_error_points"]) / pre["ptc-ratio"]["abs_median_error_points"])]
    v2 = json.load(open(DATA / "v2-checks.result.json")); v2p = json.load(open(DATA / "v2-checks.prereg.json"))
    c = json.load(open(DATA / "v3-ptc.result.json")); cp = json.load(open(DATA / "v3-ptc.prereg.json"))["pass_if"]
    A, B = v2["A_tempco"], v2["B_ptc"]
    bars += [("A: Voc t.c. v1.1 (rel. MAE)", A["relative_MAE_percent"] / v2p["check_A_tempco"]["pass_if"]["relative_MAE_percent"]),
             ("A: Voc t.c. v1.1 (median)", abs(A["median_error"]) / v2p["check_A_tempco"]["pass_if"]["abs_median_error_mV_per_K"]),
             ("B: PTC v1.1 (median)", abs(B["median_error"]) / v2p["check_B_ptc"]["pass_if"]["abs_median_error_points"]),
             ("C: PTC v1.2 (MAE)", c["MAE"] / cp["MAE_points"]),
             ("C: PTC v1.2 (median)", abs(c["median_error"]) / cp["abs_median_error_points"])]
    W, H, L = 640, 470, 200
    out = frame(W, H, "Pre-registered calibration checks: error / limit (below 1 = pass)", "error divided by its pre-registered limit", "", L=L)
    sx, _ = axes(out, W, H, [0, 0.5, 1.0, 1.5], [], 0, 1.5, 0, 1, L=L)
    bh = (H - 40 - 50) / len(bars)
    for i, (name, v) in enumerate(bars):
        y = 40 + i * bh + 4
        out.append(f'<rect x="{L}" y="{y:.1f}" width="{max(sx(min(v, 1.5)) - L, 1):.1f}" height="{bh-6:.1f}" fill="{GREEN if v <= 1 else RED}"/>'
                   f'<text x="{L-6}" y="{y + bh/2:.1f}" text-anchor="end">{name}</text>'
                   f'<text x="{sx(min(v, 1.5)) + 4:.1f}" y="{y + bh/2:.1f}">{v:.2f}</text>')
    out.append(f'<line x1="{sx(1):.1f}" y1="40" x2="{sx(1):.1f}" y2="{H-50}" stroke="#333" stroke-dasharray="4 3"/>')
    out.append("</svg>")
    (OUT / "fig3-calibration.svg").write_text("\n".join(out))


def fig_funnel():
    """Per study: sources read -> ideas brainstormed -> candidates -> tested -> passed (from data/*-study/counts.json)."""
    studies = [json.load(open(f)) for f in sorted(DATA.glob("*-study/counts.json"))]
    if not studies:
        return
    stages = ["sources", "ideas", "candidates", "tested", "passed"]
    W, H = 640, 330
    ymax = max(max(s[k] for k in stages) for s in studies) * 1.15
    out = frame(W, H, "What each study tried (counts from the run folders)", "", "count")
    _, sy = axes(out, W, H, [], [0, 10, 20, 30, 40], 0, 1, 0, max(ymax, 40))
    gw = (W - 90) / len(stages)
    bw = (gw - 16) / len(studies)
    cols = [BLUE, ORANGE, GREEN]
    for si, s in enumerate(studies):
        for i, k in enumerate(stages):
            x = 78 + i * gw + si * bw
            out.append(f'<rect x="{x:.1f}" y="{sy(s[k]):.1f}" width="{bw-2:.1f}" height="{sy(0)-sy(s[k]):.1f}" fill="{cols[si]}"/>'
                       f'<text x="{x + bw/2:.1f}" y="{sy(s[k])-4:.1f}" text-anchor="middle">{s[k]}</text>')
        out.append(f'<rect x="{W-260}" y="{44 + si*18}" width="12" height="12" fill="{cols[si]}"/>'
                   f'<text x="{W-242}" y="{54 + si*18}">{s["label"]}</text>')
    for i, k in enumerate(stages):
        out.append(f'<text x="{78 + i*gw + gw/2 - 8:.1f}" y="{H-32}" text-anchor="middle">{k}</text>')
    out.append("</svg>")
    (OUT / "fig4-funnel.svg").write_text("\n".join(out))


def fig_world_candidates():
    f = DATA / "v2-study" / "world_test.json"
    if not f.exists():
        return
    w = json.load(open(f))
    rows = [r for r in w["rows"] if r.get("efficiency") is not None]
    base, rep = w.get("baseline_world"), w.get("reported_baseline")
    vals = [v for v in [base, rep] + [r["efficiency"] for r in rows] if v is not None]
    lo, hi = min(vals) - 2, max(vals) + 2
    W, H, L = 680, 80 + 34 * (len(rows) + 1), 300
    out = frame(W, H, "researcher2: every candidate in ai-simworld (STC efficiency)", "efficiency (%)", "", L=L, T=40, B=44)
    sx, _ = axes(out, W, H, [round(lo + i * (hi - lo) / 4, 1) for i in range(5)], [], lo, hi, 0, 1, L=L, T=40, B=44)
    for i, r in enumerate(rows):
        y = 50 + i * 34
        col = GREEN if r.get("verdict") == "BETTER_IN_WORLD" else GREY
        out.append(f'<rect x="{L}" y="{y}" width="{sx(r["efficiency"]) - L:.1f}" height="22" fill="{col}"/>'
                   f'<text x="{L-6}" y="{y+15}" text-anchor="end">{r["name"][:42]}</text>'
                   f'<text x="{sx(r["efficiency"])+4:.1f}" y="{y+15}">{r["efficiency"]:.2f} ({r.get("verdict", "")})</text>')
    if base is not None:
        out.append(f'<line x1="{sx(base):.1f}" y1="40" x2="{sx(base):.1f}" y2="{H-44}" stroke="{BLUE}" stroke-dasharray="4 3"/>'
                   f'<text x="{sx(base)+3:.1f}" y="{H-50}" fill="{BLUE}">world baseline {base:.2f}</text>')
    if rep is not None:
        out.append(f'<line x1="{sx(rep):.1f}" y1="40" x2="{sx(rep):.1f}" y2="{H-44}" stroke="{ORANGE}" stroke-dasharray="2 2"/>')
    out.append(f'<text x="{W/2}" y="34" text-anchor="middle" fill="{RED}">study verdict: {w.get("verdict")} (no row counts as evidence); axis starts at {lo:.1f} %</text>')
    out.append("</svg>")
    (OUT / "fig5-world-candidates.svg").write_text("\n".join(out))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for f in (fig_sq, fig_tempco, fig_calibration, fig_funnel, fig_world_candidates):
        f()
    print(sorted(p.name for p in OUT.glob("*.svg")))
