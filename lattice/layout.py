"""
The 64-qubit chip as polygons, in micrometres.

The unit cell is the simulated pair of tunable-coupler-chip: cross-shaped qubits whose arms face
each other, with a coupler bar lying alongside. In a grid, two bars would collide in the corner
between arms. So the squares between qubits alternate like a chess board: one holds the two
horizontal couplers of its top and bottom edge, the next the two vertical ones of its left and right.
"""
import shapely
from shapely.affinity import rotate, translate
from shapely.geometry import box

N = 8
PITCH = 400.0
ARM, WIDTH, GAP = 160.0, 24.0, 24.0
BAR_L, BAR_H, SIDE = 230.0, 80.0, 40.0
OFFSET = WIDTH / 2 + SIDE + BAR_H / 2         # arm axis to bar axis
JJ = 10.0


def cross(grow=0.0):
    a, w = ARM + grow, WIDTH / 2 + grow
    return box(-a, -w, a, w).union(box(-w, -a, w, a))


def centre(r, c):
    return (c - (N - 1) / 2) * PITCH, ((N - 1) / 2 - r) * PITCH


def couplers():
    """(qubit a, qubit b, x, y, angle) of every coupler. The bar goes into the square of its own kind."""
    out = []
    for r in range(N):
        for c in range(N):
            x, y = centre(r, c)
            if c + 1 < N:                      # horizontal: the square below (r, c) if r + c is even, else above
                s = -1 if (r + c) % 2 == 0 else 1
                out.append((r * N + c, r * N + c + 1, x + PITCH / 2, y + s * OFFSET, 0 if s < 0 else 180))
            if r + 1 < N:                      # vertical: the square to the right of (r, c) if r + c is odd, else left
                s = 1 if (r + c) % 2 == 1 else -1
                out.append((r * N + c, (r + 1) * N + c, x + s * OFFSET, y - PITCH / 2, 90 if s > 0 else 270))
    return out


def build():
    """Shapes: qubits, couplers, junctions, and the area where the ground metal is removed."""
    qubits, bars, jj, etch = [], [], [], []
    for r in range(N):
        for c in range(N):
            x, y = centre(r, c)
            qubits.append(translate(cross(), x, y))
            etch.append(translate(cross(GAP), x, y))
            # junction from the side of the west arm, near its root, to ground
            up = 1 if (r + c) % 2 == 0 else -1
            y0, y1 = sorted((y + up * WIDTH / 2, y + up * (WIDTH / 2 + GAP)))
            jj.append(box(x - 50 - JJ / 2, y0, x - 50 + JJ / 2, y1))
    bar = box(-BAR_L / 2, -BAR_H / 2, BAR_L / 2, BAR_H / 2)
    # the coupler junction sits on the side facing away from the qubit arms
    cj = box(-JJ / 2, -BAR_H / 2 - GAP, JJ / 2, -BAR_H / 2)
    for _, _, x, y, angle in couplers():
        put = lambda g: translate(rotate(g, angle, origin=(0, 0)), x, y)
        bars.append(put(bar))
        etch.append(put(box(*bar.bounds).buffer(GAP, join_style=2)))
        jj.append(put(cj))
    metal = shapely.unary_union(qubits + bars)
    return qubits, bars, jj, shapely.unary_union(etch).difference(metal)


def check(qubits, bars, jj, etch):
    """Raise unless every island is separate, clear of the others, and wired to ground by exactly one junction."""
    islands = qubits + bars
    tree = shapely.STRtree(islands)
    closest = min(islands[i].distance(islands[j]) for i, g in enumerate(islands) for j in tree.query(g.buffer(100)) if i < j)
    if closest < 20:
        raise ValueError(f"islands only {closest:.1f} um apart")
    ground = box(-2500, -2500, 2500, 2500).difference(shapely.unary_union(islands + [etch]))
    largest = max(getattr(ground, "geoms", [ground]), key=lambda g: g.area)
    for i, j in enumerate(jj):
        touch = [k for k in tree.query(j.buffer(0.01)) if islands[k].distance(j) < 1e-6]
        if touch != [i]:
            raise ValueError(f"junction {i} touches islands {touch}")
        if ground.distance(j) > 1e-6:
            raise ValueError(f"junction {i} does not reach ground")
    return dict(qubits=len(qubits), couplers=len(bars), junctions=len(jj), closest_um=round(closest, 2),
                ground_pieces=len(getattr(ground, "geoms", [ground])), ground_connected=round(largest.area / ground.area, 4))
