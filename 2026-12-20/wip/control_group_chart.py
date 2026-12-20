#!/usr/bin/env python3
"""
Table for Thirteen · Control Group chart (Dec 20, 2026)

Reruns the control-group Monte Carlo from the committed inputs, checks it
against the Numiqo run, and draws the chart in two sizes.

    pip install numpy matplotlib
    python control_group_chart.py           # final export (refuses placeholders)
    python control_group_chart.py --draft   # preview, footer marked DRAFT

Outputs in ./out/:
    control-group-1600.png        inline chart
    control-group-1200x630.png    social preview
    control-group-results.csv     mean, sd, percentiles for every output
    control-group-run.txt         seed, versions, inputs, cross-check log
"""
import argparse
import csv
import platform
import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

# ── 1. Inputs: must match spec v1.0 and the Dec 20 changelog ────────────────
SEED = 20261220                 # committed before the first run
N_DRAWS = 10_000
HORIZON = "100-year horizon"
WEIGHTS = {"R": 1, "O": 1, "T": 1, "N": 1}   # default reader weights
D_MAX = 10

# Draw order = dict order. Keep scored seats first so toggling the
# exploratory row never changes the scored numbers.
SEATS = {
    "asteroid": {
        "label": "Asteroid impact (10 km)",
        "logp": (-6.00, 0.25),          # Normal(mean, sigma) on log10 p, truncated at 0
        "d": (9.0, 9.5, 10.0),          # Triangular(low, mode, high)
        "R": 5, "O": 1, "T": 2, "N": 3,
        "scored": True,
    },
    "supervolcano": {
        "label": "Supervolcano (VEI 8)",
        "logp": (-2.23, 0.25),
        "d": (6.0, 7.5, 9.0),           # RECONSTRUCTED: replace with your Numiqo inputs
        "R": 2, "O": 2, "T": 1, "N": 5, # R and O: confirm
        "scored": True,
    },
    "asteroid_1km": {
        "label": "Asteroid impact (\u22651 km)",
        "logp": (-4.00, 0.25),
        "d": (8.5, 9.0, 9.5),
        "R": 5, "O": 1, "T": 2, "N": 3,
        "scored": False,                # exploratory: shown hollow, never a score
    },
}
ROW_ORDER = ["supervolcano", "asteroid", "asteroid_1km"]   # top to bottom

# Numiqo summary, Dec 20: (p5, p50, p95). Used only as a cross-check.
NUMIQO = {
    ("asteroid", "risk"):         (2.98, 3.50, 4.03),
    ("asteroid", "priority"):     (2.73, 3.25, 3.78),
    ("supervolcano", "risk"):     (3.65, 4.75, 5.86),
    ("supervolcano", "priority"): (3.65, 4.75, 5.86),
    ("diff", "priority"):         (0.277, 1.49, 2.73),
}
NUMIQO_P_BELOW_0 = 0.0199
TOL = 0.05       # max allowed percentile gap, log10 units
TOL_P = 0.01     # max allowed gap on P(diff < 0)

# ── 2. Text and footer ───────────────────────────────────────────────────────
TITLE = "Which disaster I chose to measure mattered more than any dial"
MODEL_TAG = "model v1.0"
MODEL_COMMIT = "1cd21b7"          # short hash of the commit with inputs + changelog
SOURCE_IDS = "NRC-2010, ROUG-2018"             # registry IDs, e.g. NRC-2010, ROUG-2018
DATE = "2026-12-20"

# ── 3. Brand palette (§7) ───────────────────────────────────────────────────
BG, INK, MID, GRAY, GRID = "#FAFAF7", "#111111", "#707070", "#999999", "#E6E6E1"

LAYOUTS = {
    "control-group-1600.png": dict(
        size=(1600, 900), axes=[0.30, 0.25, 0.62, 0.38],
        title=(18, 48), sub=(10.5, 95), label=11, num=12, note=10, foot=8.5,
        y_title=0.95, y_sub=0.77),
    "control-group-1200x630.png": dict(
        size=(1200, 630), axes=[0.34, 0.25, 0.58, 0.33],
        title=(15, 44), sub=(8.5, 90), label=9, num=10, note=8.5, foot=7,
        y_title=0.95, y_sub=0.74),
}
PCTS = (5, 10, 50, 90, 95)
OUT = Path("out")


def pick_font(name, fallback):
    installed = {f.name for f in font_manager.fontManager.ttflist}
    if name in installed:
        return name
    print(f"WARN: {name} not installed, falling back to {fallback}. "
          f"Install it for brand-correct output.", file=sys.stderr)
    return fallback


SANS = pick_font("IBM Plex Sans", "DejaVu Sans")
MONO = pick_font("IBM Plex Mono", "DejaVu Sans Mono")


# ── 4. Model ─────────────────────────────────────────────────────────────────
def validate_inputs():
    flags = [s["scored"] for s in SEATS.values()]
    assert flags == sorted(flags, reverse=True), "Put scored seats before exploratory ones."
    for key, s in SEATS.items():
        lo, mode, hi = s["d"]
        assert lo <= mode <= hi <= D_MAX, f"{key}: d must satisfy low <= mode <= high <= {D_MAX}"
        assert s["logp"][0] <= 0, f"{key}: mean log10 p must be <= 0 (check the sign)"
        for dial in "ROTN":
            assert s[dial] in range(1, 6), f"{key}: {dial} must be an integer 1-5"


def truncated_normal(rng, mean, sd, n, upper=0.0):
    x = rng.normal(mean, sd, n)
    out = x > upper
    while out.any():                      # resample, don't clip (spec: truncated)
        x[out] = rng.normal(mean, sd, out.sum())
        out = x > upper
    return x


def simulate(show_exploratory):
    rng = np.random.default_rng(SEED)
    bound = D_MAX + 0.5 * (WEIGHTS["R"] + WEIGHTS["O"])
    sims = {}
    for key, s in SEATS.items():
        if not s["scored"] and not show_exploratory:
            continue
        logp = truncated_normal(rng, *s["logp"], N_DRAWS)
        d = rng.triangular(*s["d"], N_DRAWS)
        risk = (logp + d
                + 0.25 * WEIGHTS["R"] * (s["R"] - 3)
                + 0.25 * WEIGHTS["O"] * (s["O"] - 3))
        priority = (risk
                    + 0.25 * WEIGHTS["T"] * (s["T"] - 3)
                    + 0.25 * WEIGHTS["N"] * (s["N"] - 3))
        assert risk.max() <= bound, f"{key}: Risk {risk.max():.2f} exceeds cap {bound}"
        sims[key] = {"risk": risk, "priority": priority}
    sims["diff"] = {"priority": sims["supervolcano"]["priority"] - sims["asteroid"]["priority"]}
    return sims


def summarize(x):
    p = np.percentile(x, PCTS)
    return {"mean": x.mean(), "sd": x.std(ddof=1), **{f"p{q}": v for q, v in zip(PCTS, p)}}


def cross_check(stats, p_below):
    ok, log = True, []
    for (seat, out), ref in NUMIQO.items():
        s = stats[(seat, out)]
        got = (s["p5"], s["p50"], s["p95"])
        dev = max(abs(g - r) for g, r in zip(got, ref))
        ok &= dev <= TOL
        log.append(f"{seat:>12}{out:<8} script {got[0]:.2f}/{got[1]:.2f}/{got[2]:.2f}  "
                   f"numiqo {ref[0]:.2f}/{ref[1]:.2f}/{ref[2]:.2f}  "
                   f"max dev {dev:.3f}{'OK' if dev <= TOL else 'MISMATCH'}")
    dev = abs(p_below - NUMIQO_P_BELOW_0)
    ok &= dev <= TOL_P
    log.append(f"{'diff':>12} P(<0)    script {p_below:.4f}  numiqo {NUMIQO_P_BELOW_0:.4f}  "
               f"{'OK' if dev <= TOL_P else 'MISMATCH'}")
    return ok, log


# ── 5. Chart ─────────────────────────────────────────────────────────────────
def draw(stats, p_below, filename, L, draft):
    dpi = 200
    w, h = L["size"]
    fig = plt.figure(figsize=(w / dpi, h / dpi), dpi=dpi, facecolor=BG)
    ax = fig.add_axes(L["axes"], facecolor=BG)

    rows = [r for r in ROW_ORDER if (r, "priority") in stats]
    ys = np.arange(len(rows))[::-1]
    lows, highs = [], []
    for y, key in zip(ys, rows):
        s, scored = stats[(key, "priority")], SEATS[key]["scored"]
        lo, med, hi = s["p10"], s["p50"], s["p90"]
        lows.append(lo); highs.append(hi)
        ax.barh(y, hi - lo, left=lo, height=0.38,
                color=GRAY if scored else BG, edgecolor=GRAY,
                linewidth=1.2, linestyle="-" if scored else "--")
        ax.vlines(med, y - 0.26, y + 0.26, color=INK, linewidth=2.2)
        ax.text(hi + 0.08, y, f"{med:.1f}", va="center",
                fontfamily=MONO, fontsize=L["num"], color=INK)

    labels = [SEATS[r]["label"] + ("" if SEATS[r]["scored"] else "\nexploratory, not a score")
              for r in rows]
    ax.set_yticks(ys, labels, fontfamily=SANS, fontsize=L["label"], color=INK)
    ax.set_ylim(-0.6, len(rows) - 0.4)

    xmin, xmax = np.floor(min(lows) - 0.4), np.ceil(max(highs) + 0.7)
    ax.set_xlim(xmin, xmax)
    ticks = np.arange(xmin, xmax + 1)
    ax.set_xticks(ticks, [f"{t:.0f}" for t in ticks],
                  fontfamily=MONO, fontsize=L["label"], color=MID)
    ax.set_xlabel("Priority (log\u2081\u2080 units \u00b7 +1 = 10\u00d7 more)",
                  fontfamily=SANS, fontsize=L["label"], color=MID)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRAY)
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", colors=MID)

    size, width = L["title"]
    fig.text(0.04, L["y_title"], textwrap.fill(TITLE, width), va="top",
             fontfamily=SANS, fontsize=size, fontweight="bold", color=INK)
    sub = (f"Control group Priority, median and 80% interval, {N_DRAWS:,} draws, {HORIZON}."
           + (" Hollow row: exploratory, not a score." if "asteroid_1km" in rows else ""))
    size, width = L["sub"]
    fig.text(0.04, L["y_sub"], textwrap.fill(sub, width), va="top",
             fontfamily=SANS, fontsize=size, color=MID)
    fig.text(0.04, 0.095,
             f"The supervolcano outranks the 10 km asteroid in {100 * (1 - p_below):.0f}% of runs.",
             fontfamily=SANS, fontsize=L["note"], color=INK)
    foot = (f"th13th \u00b7 {MODEL_TAG} \u00b7 commit {MODEL_COMMIT} \u00b7 seed {SEED} "
            f"\u00b7 source: {SOURCE_IDS} \u00b7 {DATE}" + (" \u00b7 DRAFT" if draft else ""))
    fig.text(0.04, 0.035, foot, fontfamily=MONO, fontsize=L["foot"], color=MID)

    fig.savefig(OUT / filename, dpi=dpi, facecolor=BG)   # no bbox_inches: exact pixels
    plt.close(fig)


# ── 6. Run ───────────────────────────────────────────────────────────────────
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", action="store_true", help="allow placeholders and mismatches")
    ap.add_argument("--no-exploratory", action="store_true", help="hide the 1 km row")
    args = ap.parse_args()

    if not args.draft:
        for name, val in (("MODEL_COMMIT", MODEL_COMMIT), ("SOURCE_IDS", SOURCE_IDS)):
            if val.startswith("["):
                sys.exit(f"Fill in {name} first, or run with --draft.")

    validate_inputs()
    sims = simulate(show_exploratory=not args.no_exploratory)
    stats = {(k, o): summarize(x) for k, outs in sims.items() for o, x in outs.items()}
    p_below = float((sims["diff"]["priority"] < 0).mean())

    ok, log = cross_check(stats, p_below)
    print("\n".join(log))
    if not ok and not args.draft:
        sys.exit("Cross-check failed: inputs don't reproduce the Numiqo run. Fix them first.")

    OUT.mkdir(exist_ok=True)
    cols = ["mean", "sd", *[f"p{q}" for q in PCTS]]
    with open(OUT / "control-group-results.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["seat", "output", *cols])
        for (seat, out), s in stats.items():
            wr.writerow([seat, out, *(f"{s[c]:.4f}" for c in cols)])
        wr.writerow(["diff", "P(below 0)", f"{p_below:.4f}"])

    with open(OUT / "control-group-run.txt", "w") as f:
        f.write(f"seed={SEED} draws={N_DRAWS} horizon={HORIZON} weights={WEIGHTS}\n")
        f.write(f"python={platform.python_version()} numpy={np.__version__} "
                f"matplotlib={matplotlib.__version__}\n")
        f.write(f"fonts: sans={SANS} mono={MONO}\n\ninputs:\n")
        for k, s in SEATS.items():
            f.write(f"  {k}: {s}\n")
        f.write("\ncross-check vs Numiqo:\n" + "\n".join(log) + "\n")

    for filename, layout in LAYOUTS.items():
        draw(stats, p_below, filename, layout, args.draft)
    print(f"Wrote {len(LAYOUTS)} charts, results and run log to {OUT}/")


if __name__ == "__main__":
    main()