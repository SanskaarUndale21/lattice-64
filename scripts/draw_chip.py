#!/usr/bin/env python3
"""Check the layout, write results/lattice64.gds, read it back, and draw the chip."""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
import gdstk  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import shapely  # noqa: E402

from lattice.layout import N, build, check  # noqa: E402
from lattice.yields import tile  # noqa: E402

LAYERS = dict(island=1, etch=2, junction=3, outline=10)


def pieces(g):
    """Polygons without holes: GDS cannot store holes, so cut shapes into tiles where needed."""
    for p in getattr(g, "geoms", [g]):
        if p.geom_type != "Polygon" or p.area < 1e-6:
            continue
        if not p.interiors:
            yield p
            continue
        x0, y0, x1, y1 = p.bounds
        hole = p.interiors[0].centroid
        cut = shapely.box(x0, y0, hole.x, y1) if x1 - x0 >= y1 - y0 else shapely.box(x0, y0, x1, hole.y)
        yield from pieces(p.intersection(cut))
        yield from pieces(p.difference(cut))


def main():
    qubits, bars, jj, etch = build()
    info = check(qubits, bars, jj, etch)
    lib, path = gdstk.Library(), os.path.join(ROOT, "results", "lattice64.gds")
    cell = lib.new_cell("LATTICE64")
    for name, shapes in (("island", qubits + bars), ("etch", [etch]), ("junction", jj), ("outline", [shapely.box(-2500, -2500, 2500, 2500)])):
        for s in shapes:
            for p in pieces(s):
                cell.add(gdstk.Polygon(list(p.exterior.coords)[:-1], layer=LAYERS[name]))
    lib.write_gds(path)
    back = gdstk.read_gds(path).cells[0].polygons
    for name, want in (("island", sum(s.area for s in qubits + bars)), ("etch", etch.area)):
        got = sum(p.area() for p in back if p.layer == LAYERS[name])
        if abs(got / want - 1) > 1e-4:
            raise ValueError(f"{name} area changed on export: {got} instead of {want}")
    json.dump(info, open(os.path.join(ROOT, "results", "layout.json"), "w"), indent=1)
    print(info)

    fig, ax = plt.subplots(1, 2, figsize=(17, 8.6))
    rows = json.load(open(os.path.join(ROOT, "results", "yield.json")))["rows"]
    plan = 5000 + 1000 * tile(next(r["values"] for r in rows if r["tile"] == 4 and r["sigma"] == 0.005), N)
    shade = plt.cm.ScalarMappable(plt.Normalize(plan.min() - 60, plan.max()), "Blues")
    colour = shade.to_rgba(plan)
    for a in ax:
        a.set_facecolor("#c9ced6")
        for p in pieces(etch):
            a.fill(*p.exterior.xy, color="#22262e", lw=0)
        for q, k in zip(qubits, colour):
            a.fill(*q.exterior.xy, color=k, lw=0)
        for b in bars:
            a.fill(*b.exterior.xy, color="#e8923a", lw=0)
        for j in jj:
            a.fill(*j.exterior.xy, color="#e0344b", lw=0)
        a.set_aspect("equal")
        a.set_xlabel("micrometres")
    ax[0].set_xlim(-1750, 1750); ax[0].set_ylim(-1750, 1750)
    ax[1].set_xlim(-430, 430); ax[1].set_ylim(-430, 430)
    ax[0].set_title("64 qubits (blue) and 112 tunable couplers (orange)")
    ax[1].set_title("Centre of the chip. Red: Josephson junctions")
    fig.tight_layout()
    fig.colorbar(shade, ax=ax, label="planned qubit frequency (MHz)", shrink=0.8, pad=0.015)
    fig.savefig(os.path.join(ROOT, "docs", "images", "chip.png"), dpi=110, bbox_inches="tight")


if __name__ == "__main__":
    main()
