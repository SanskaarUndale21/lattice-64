"""Capacitance matrix from 3D electrostatics: gmsh mesh + Palace finite elements."""
import csv
import json
import os
import subprocess

try:
    import gmsh
except (ImportError, OSError):      # only needed to build meshes
    gmsh = None
import numpy as np
import shapely

from .layout import GAP, N, build, couplers

SUBSTRATE_EPS = 11.45     # silicon at millikelvin temperatures
FIRST_TERMINAL = 10
GROUND_TAG, SUBSTRATE_TAG, VACUUM_TAG = 3, 1, 2


def _loops(poly):
    occ = gmsh.model.occ

    def loop(coords):
        pts = [occ.addPoint(x, y, 0) for x, y in list(coords)[:-1]]
        return occ.addCurveLoop([occ.addLine(a, b) for a, b in zip(pts, pts[1:] + pts[:1])])

    return [loop(poly.exterior.coords)] + [loop(i.coords) for i in poly.interiors]


def cluster(row=3, col=3):
    """
    A piece of the real layout around the pair (row, col), (row, col + 1).

    Conductors in order: the two qubits, the coupler they share, the six other couplers
    touching them, the six qubits around them. Returns (names, shapes, etched area).
    """
    qubits, bars, _, etch = build()
    a = row * N + col
    b = a + 1
    links = couplers()
    shared = next(k for k, l in enumerate(links) if l[:2] == (a, b))
    others = [k for k, l in enumerate(links) if k != shared and {a, b} & set(l[:2])]
    around = [next(q for q in links[k][:2] if q not in (a, b)) for k in others]
    names = ["qa", "qb", "c"] + [f"c{k}" for k in range(len(others))] + [f"n{k}" for k in range(len(others))]
    shapes = [qubits[a], qubits[b], bars[shared]] + [bars[k] for k in others] + [qubits[q] for q in around]
    near = shapely.unary_union([s.buffer(GAP, join_style=2) for s in shapes])
    owner = [0 if a in links[k][:2] else 1 for k in others]          # which of the two qubits each outer coupler touches
    return names, shapes, etch.intersection(near).difference(shapely.unary_union(shapes)).buffer(0), owner


def build_mesh(islands, etch, path, h=6.0, margin=250.0, depth=400.0):
    """Mesh the chip surface (metal sheets of zero thickness), substrate and vacuum.

    h is the element size at metal edges in micrometres; it grows away from them.
    """
    x0, y0, x1, y1 = etch.bounds
    x0, y0, x1, y1 = x0 - margin, y0 - margin, x1 + margin, y1 + margin
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.option.setNumber("General.NumThreads", 2)
    occ = gmsh.model.occ
    sub = occ.addBox(x0, y0, -depth, x1 - x0, y1 - y0, depth)
    vac = occ.addBox(x0, y0, 0, x1 - x0, y1 - y0, depth)
    etch_faces = [(2, occ.addPlaneSurface(_loops(p))) for p in getattr(etch, "geoms", [etch])]
    metal = {n: (2, occ.addPlaneSurface(_loops(s))) for n, s in enumerate(islands)}
    tools = etch_faces + list(metal.values())
    _, mapping = occ.fragment([(3, sub), (3, vac)], tools)
    occ.synchronize()

    pieces = dict(zip([(3, sub), (3, vac)] + tools, mapping))
    metal_faces = {n: {t for d, t in pieces[metal[n]] if d == 2} for n in metal}
    etch_all = {t for f in etch_faces for d, t in pieces[f] if d == 2}
    all_metal = set().union(*metal_faces.values())
    ground, outer = [], []
    for _, s in gmsh.model.getEntities(2):
        bx = gmsh.model.getBoundingBox(2, s)
        if abs(bx[2]) < 1e-3 and abs(bx[5]) < 1e-3:          # lies on the chip surface
            if s not in etch_all and s not in all_metal:
                ground.append(s)
        else:
            outer.append(s)
    gmsh.model.addPhysicalGroup(3, [t for d, t in pieces[(3, sub)] if d == 3], SUBSTRATE_TAG)
    gmsh.model.addPhysicalGroup(3, [t for d, t in pieces[(3, vac)] if d == 3], VACUUM_TAG)
    gmsh.model.addPhysicalGroup(2, ground + outer, GROUND_TAG)
    for n in metal:
        gmsh.model.addPhysicalGroup(2, sorted(metal_faces[n]), FIRST_TERMINAL + n)

    edges = {abs(t) for s in etch_all | all_metal for _, t in gmsh.model.getBoundary([(2, s)], oriented=False)}
    f = gmsh.model.mesh.field
    dist = f.add("Distance")
    f.setNumbers(dist, "CurvesList", sorted(edges))
    f.setNumber(dist, "Sampling", 60)
    th = f.add("Threshold")
    for k, v in dict(InField=dist, SizeMin=h, SizeMax=140.0, DistMin=0.0, DistMax=300.0).items():
        f.setNumber(th, k, v)
    f.setAsBackgroundMesh(th)
    for o in ("MeshSizeExtendFromBoundary", "MeshSizeFromPoints", "MeshSizeFromCurvature"):
        gmsh.option.setNumber("Mesh." + o, 0)
    gmsh.option.setNumber("Mesh.Algorithm3D", 10)
    gmsh.model.mesh.generate(3)
    gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
    gmsh.option.setNumber("Mesh.Binary", 0)
    gmsh.write(path)
    n = len(gmsh.model.mesh.getElementsByType(4)[0])
    gmsh.finalize()
    return n


def palace_config(mesh, out, count, order=2):
    return {
        "Problem": {"Type": "Electrostatic", "Verbose": 1, "Output": out,
                    "OutputFormats": {"Paraview": False}},
        "Model": {"Mesh": mesh, "L0": 1.0e-6},
        "Domains": {"Materials": [
            {"Attributes": [SUBSTRATE_TAG], "Permittivity": SUBSTRATE_EPS},
            {"Attributes": [VACUUM_TAG], "Permittivity": 1.0}]},
        "Boundaries": {
            "Ground": {"Attributes": [GROUND_TAG]},
            "Terminal": [{"Index": i + 1, "Attributes": [FIRST_TERMINAL + i]} for i in range(count)]},
        "Solver": {"Order": order, "Device": "CPU",
                   "Electrostatic": {"Save": 0},
                   "Linear": {"Type": "BoomerAMG", "KSPType": "CG", "Tol": 1e-8, "MaxIts": 200}},
    }


def run_palace(mesh, workdir, count, order=2, nproc=2, palace=None):
    """Maxwell capacitance matrix in femtofarads, conductors in the order of the terminals."""
    palace = palace or os.environ.get("PALACE", "palace")
    os.makedirs(workdir, exist_ok=True)
    out = os.path.join(workdir, "postpro")
    cfg = os.path.join(workdir, "palace.json")
    with open(cfg, "w") as f:
        json.dump(palace_config(os.path.abspath(mesh), out, count, order), f, indent=1)
    with open(os.path.join(workdir, "palace.log"), "w") as log:
        subprocess.run([palace, "-np", str(nproc), cfg], check=True, stdout=log, stderr=subprocess.STDOUT,
                       env={**os.environ, "OMP_NUM_THREADS": "1"})
    with open(os.path.join(out, "terminal-C.csv")) as f:
        rows = [[float(x) for x in r] for r in list(csv.reader(f))[1:]]
    return np.array(rows)[:, 1:] * 1e15
