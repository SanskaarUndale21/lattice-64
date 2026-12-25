#!/usr/bin/env python3
"""
Draws every picture of the course, except the photographs. Curves are calculated, not sketched.

    python learn/make_images.py            all pictures
    python learn/make_images.py grover     only some
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.animation import FuncAnimation, PillowWriter  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

BLUE, ORANGE, AQUA, YELLOW, RED, VIOLET = "#257de0", "#f47230", "#00b894", "#f2a600", "#ec4647", "#6a4ce2"
INK, GREY, PALE = "#191919", "#666666", "#e6e8ec"
METAL, CHIP, RESIST, OXIDE = "#9fb4cc", "#4a5160", "#f6c7a4", "#ec4647"
plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#999999",
                     "axes.labelcolor": INK, "xtick.color": GREY, "ytick.color": GREY, "axes.titlesize": 13, "axes.titleweight": "bold",
                     "legend.frameon": False, "lines.linewidth": 2.2})


def save(fig, name):
    fig.savefig(os.path.join(HERE, "images", name + ".png"), dpi=115, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def blank(ax, x=(0, 10), y=(0, 6)):
    ax.set(xlim=x, ylim=y, aspect="equal")
    ax.axis("off")


def label(ax, x, y, s, size=12, color=INK, **k):
    ax.text(x, y, s, **{**dict(ha="center", va="center", fontsize=size, color=color), **k})


def arrow(ax, a, b, color=GREY, lw=2, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=16, color=color, lw=lw, connectionstyle=f"arc3,rad={rad}", zorder=5))


# ---------------------------------------------------------------- part 1: the ideas

def zoom():
    """The whole machine in five zoom steps."""
    fig, ax = plt.subplots(figsize=(14, 4.2))
    blank(ax, (0, 25), (0, 7))
    steps = [("The fridge", "2 to 3 metres", "keeps it colder\nthan space"), ("The package", "a few cm", "a metal box\nwith plugs"),
             ("The chip", "5 mm", "64 qubits,\n112 couplers"), ("One qubit", "0.3 mm", "a metal cross"), ("The junction", "0.0002 mm", "two metals, a gap\n1 nanometre thick")]
    for i, (a, b, c) in enumerate(steps):
        x = 2.5 + 5 * i
        ax.add_patch(FancyBboxPatch((x - 1.8, 2.2), 3.6, 3.4, boxstyle="round,pad=0.1", fc="#f5f7fa", ec="#cfd6df"))
        label(ax, x, 6.4, a, 14, weight="bold")
        label(ax, x, 1.5, b, 13, BLUE, weight="bold")
        label(ax, x, 0.5, c, 11, GREY)
        if i < 4:
            arrow(ax, (x + 2.0, 3.9), (x + 3.0, 3.9), BLUE)
    for k, w in enumerate((1.5, 1.25, 1.0, 0.75)):
        ax.add_patch(Rectangle((2.5 - w, 5.1 - 0.75 * k), 2 * w, 0.15, fc=YELLOW))
        if k:
            for s in (-0.6, 0.6):
                ax.plot([2.5 + s] * 2, [5.1 - 0.75 * k, 5.85 - 0.75 * k], color=GREY, lw=1.5)
    ax.add_patch(Rectangle((2.25, 2.35), 0.5, 0.5, fc=BLUE))
    ax.add_patch(Rectangle((6.3, 2.7), 2.4, 2.4, fc=YELLOW))
    ax.add_patch(Rectangle((6.8, 3.2), 1.4, 1.4, fc=METAL))
    for q in np.linspace(6.45, 8.55, 6):
        ax.plot([q] * 2, [2.3, 2.7], color=GREY, lw=2)
        ax.plot([q] * 2, [5.1, 5.5], color=GREY, lw=2)
    ax.add_patch(Rectangle((11.2, 2.6), 2.6, 2.6, fc=METAL))
    for r in range(8):
        for c in range(8):
            ax.plot(11.37 + 0.323 * c, 2.77 + 0.323 * r, "+", color=BLUE, ms=6, mew=1.8)
    ax.add_patch(Rectangle((16.1, 2.5), 2.8, 2.8, fc=METAL))
    for w, h in ((2.4, 0.7), (0.7, 2.4)):
        ax.add_patch(Rectangle((17.5 - w / 2, 3.9 - h / 2), w, h, fc=CHIP))
    for w, h in ((2.0, 0.3), (0.3, 2.0)):
        ax.add_patch(Rectangle((17.5 - w / 2, 3.9 - h / 2), w, h, fc=BLUE))
    ax.add_patch(Rectangle((16.75, 4.05), 0.16, 0.22, fc=RED))
    ax.add_patch(Rectangle((20.9, 3.2), 2.0, 0.6, fc=BLUE))
    ax.add_patch(Rectangle((21.9, 3.95), 2.1, 0.6, fc=BLUE))
    ax.add_patch(Rectangle((21.9, 3.8), 1.0, 0.15, fc=RED))
    save(fig, "zoom")


def sphere(ax, title=""):
    u, v = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
    ax.plot_surface(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color="#dfe7f1", alpha=0.25, lw=0)
    t = np.linspace(0, 2 * np.pi, 100)
    ax.plot(np.cos(t), np.sin(t), 0, color="#aab4c2", lw=1)
    ax.plot(np.cos(t), 0 * t, np.sin(t), color="#d3d9e2", lw=0.8)
    ax.text(0, 0, 1.22, "0", ha="center", fontsize=14, weight="bold")
    ax.text(0, 0, -1.42, "1", ha="center", fontsize=14, weight="bold")
    ax.set(xlim=(-0.8, 0.8), ylim=(-0.8, 0.8), zlim=(-0.8, 0.8))
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(18, 25)
    ax.axis("off")
    ax.set_title(title, y=1.14)


def ray(ax, v, color, ls="-"):
    ax.quiver(0, 0, 0, *v, color=color, lw=3, arrow_length_ratio=0.16, linestyle=ls)


def bit_qubit():
    fig = plt.figure(figsize=(11, 4.4))
    ax = fig.add_subplot(1, 2, 1)
    blank(ax, (0, 10), (0, 9))
    ax.set_title("Bit: a light switch", y=1.06)
    for x, on in ((2.7, True), (7.3, False)):
        ax.add_patch(FancyBboxPatch((x - 1.1, 2.4), 2.2, 4.2, boxstyle="round,pad=0.15", fc="#f5f7fa", ec="#aab4c2"))
        ax.add_patch(Rectangle((x - 0.45, 4.6 if on else 2.8), 0.9, 1.6, fc=BLUE if on else "#aab4c2"))
        label(ax, x, 1.2, "1" if on else "0", 20, weight="bold")
    b = fig.add_subplot(1, 2, 2, projection="3d")
    sphere(b, "Qubit: an arrow that can point anywhere")
    for th, ph, c in ((0.9, 0.9, BLUE), (np.pi / 2, 2.2, ORANGE), (2.2, -0.6, AQUA)):
        ray(b, (np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)), c)
    save(fig, "bit-qubit")


def waves():
    x = np.linspace(0, 4 * np.pi, 400)
    fig, ax = plt.subplots(3, 2, figsize=(10, 5), sharex=True, sharey=True)
    for k, (phase, name) in enumerate(((0, "In step: they add up"), (np.pi, "Out of step: they cancel"))):
        for r, (y, c) in enumerate(((np.sin(x), BLUE), (np.sin(x + phase), ORANGE), (np.sin(x) + np.sin(x + phase), AQUA))):
            a = ax[r, k]
            a.axhline(0, color=PALE, lw=1)
            a.plot(x, y, color=c, lw=2.8)
            a.axis("off")
        ax[0, k].set_title(name)
    for r, s in enumerate(("wave 1", "+ wave 2", "= together")):
        ax[r, 0].text(-1.0, 0, s, ha="right", va="center", fontsize=13)
    save(fig, "waves")


def amplitudes():
    """Same probabilities, different signs; a Hadamard tells them apart."""
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    fig, ax = plt.subplots(2, 3, figsize=(11, 5.6))
    for r, v in enumerate((np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2))):
        for c, (y, t) in enumerate(((v, "amplitudes"), (v**2, "chances if you look now"), ((H @ v) ** 2, "chances after an H gate"))):
            a = ax[r, c]
            a.bar(["0", "1"], y, color=[BLUE if q >= 0 else ORANGE for q in y], width=0.5)
            a.axhline(0, color=GREY, lw=1)
            a.set_ylim(-1.05, 1.3) if c == 0 else a.set_ylim(0, 1.3)
            for i, q in enumerate(y):
                a.text(i, q + (0.05 if q >= 0 else -0.05), f"{q:.2f}" if c == 0 else f"{100 * q:.0f}%", ha="center", va="bottom" if q >= 0 else "top")
            a.set_yticks([])
            a.spines["left"].set_visible(False)
            if r == 0:
                a.set_title(t)
        ax[r, 0].set_ylabel(("plus state", "minus state")[r], fontsize=13)
    fig.tight_layout()
    save(fig, "amplitudes")


def gates():
    fig = plt.figure(figsize=(12, 4.2))
    s = np.sqrt(0.5)
    for i, (t, a, b) in enumerate((("X gate: flips 0 to 1", (0, 0, 1), (0, 0, -1)), ("H gate: 0 to half and half", (0, 0, 1), (1, 0, 0)),
                                   ("Z gate: half turn around the axis", (s, s, 0), (-s, -s, 0)))):
        ax = fig.add_subplot(1, 3, i + 1, projection="3d")
        sphere(ax, t)
        ray(ax, a, "#aab4c2")
        ray(ax, b, BLUE)
    fig.text(0.5, 0.03, "grey: before     blue: after", ha="center", color=GREY)
    save(fig, "gates")


def entangle():
    """Outcomes of 1000 simulated runs: two separate coins against a Bell pair."""
    rng = np.random.default_rng(1)
    names = ["00", "01", "10", "11"]
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    for a, p, t, c in ((ax[0], [0.25] * 4, "Two separate half-and-half qubits", "#aab4c2"), (ax[1], [0.5, 0, 0, 0.5], "Two entangled qubits", BLUE)):
        n = rng.multinomial(1000, p)
        a.bar(names, n, color=c, width=0.6)
        for i, q in enumerate(n):
            a.text(i, q + 10, str(q), ha="center")
        a.set(title=t, xlabel="what came out")
    ax[0].set_ylabel("times, out of 1000 runs")
    fig.tight_layout()
    save(fig, "entangle")


def grover_steps(n=8, target=5):
    v = np.full(n, 1 / np.sqrt(n))
    out = [("start: all equal", v)]
    for k in (1, 2):
        v = v.copy(); v[target] *= -1
        out.append((f"round {k}: mark the answer", v))
        v = 2 * v.mean() - v
        out.append((f"round {k}: flip around the average", v))
    return out


def grover():
    fig, ax = plt.subplots(1, 5, figsize=(15, 3.6), sharey=True)
    for a, (t, v) in zip(ax, grover_steps()):
        a.bar(range(8), v, color=[ORANGE if i == 5 else BLUE for i in range(8)], width=0.75)
        a.axhline(0, color=GREY, lw=1)
        a.axhline(v.mean(), color=AQUA, lw=1.5, ls="--")
        a.set_title(t.replace(": ", ":\n"), fontsize=11.5)
        a.set_xticks([])
        a.set_xlabel(f"chance of the right box\n{100 * v[5]**2:.0f}%")
    ax[0].set_ylabel("amplitude")
    fig.text(0.5, -0.06, "orange: the box with the prize     dashed: the average", ha="center", color=GREY)
    fig.tight_layout()
    save(fig, "grover")


def errors():
    from math import comb
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.2))
    t = np.linspace(0, 300, 200)
    ax[0].plot(t, 100 * np.exp(-t / 100), color=BLUE)
    ax[0].plot([100], [100 / np.e], "o", color=BLUE, ms=9)
    ax[0].annotate("after one T1: 37% left", (100, 100 / np.e), (125, 52), arrowprops=dict(arrowstyle="-", color=GREY))
    ax[0].set(title="A qubit forgets (T1 = 100 microseconds)", xlabel="waiting time (microseconds)", ylabel="chance it is still 1 (%)", ylim=(0, 104))
    p = np.logspace(-3, np.log10(0.7), 200)
    for d, c in ((1, "#aab4c2"), (3, ORANGE), (7, BLUE)):
        y = sum(comb(d, k) * p**k * (1 - p) ** (d - k) for k in range((d + 1) // 2, d + 1))
        ax[1].loglog(100 * p, 100 * y, color=c, label=f"{d} cop{'y' if d == 1 else 'ies'}")
    ax[1].set(title="Copies and a majority vote", xlabel="chance that one copy flips (%)", ylabel="chance the vote is wrong (%)", ylim=(1e-7, 200))
    ax[1].legend(loc="lower right")
    for a in ax:
        a.grid(color=PALE)
    fig.tight_layout()
    save(fig, "errors")


# ---------------------------------------------------------------- part 2: one qubit

def lc():
    """Charge and current of an LC circuit next to a swing."""
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.9), gridspec_kw=dict(width_ratios=(1, 1, 1.4)))
    blank(ax[0], (-3, 3), (-3.6, 1.4)); blank(ax[1], (-3, 3), (-3, 2)); ax[0].set_title("A swing"); ax[1].set_title("An LC circuit")
    ax[0].plot([-2, 2], [1, 1], color=GREY, lw=4)
    rope, = ax[0].plot([], [], color=GREY, lw=2)
    ball, = ax[0].plot([], [], "o", color=BLUE, ms=24)
    for s in ([(-1.6, 0.25), (-1.6, 1.4), (1.6, 1.4), (1.6, 0.9)], [(-1.6, -0.25), (-1.6, -1.9), (1.6, -1.9), (1.6, -0.9)]):
        ax[1].plot(*zip(*s), color=INK, lw=2)
    for y in (0.25, -0.25):
        ax[1].plot([-2.3, -0.9], [y, y], color=INK, lw=4)
    th = np.linspace(0, 8 * np.pi, 200)
    ax[1].plot(1.6 + 0.35 * np.sin(th), np.linspace(0.9, -0.9, 200), color=INK, lw=2)
    plus, minus = label_t(ax[1], -1.6, 0.75, BLUE), label_t(ax[1], -1.6, -0.75, ORANGE)
    cur = ax[1].text(0, -2.6, "", ha="center", color=GREY)
    label(ax[1], -2.6, 0, "C", 14); label(ax[1], 2.4, 0, "L", 14)
    t = np.linspace(0, 2, 200)
    ax[2].plot(t, np.cos(2 * np.pi * t), color=BLUE, label="charge on C (position of the swing)")
    ax[2].plot(t, np.sin(2 * np.pi * t), color=ORANGE, label="current in L (speed of the swing)")
    dot, dot2 = ax[2].plot([], [], "o", color=BLUE, ms=10)[0], ax[2].plot([], [], "o", color=ORANGE, ms=10)[0]
    ax[2].set(xlabel="time (swings)", yticks=[], ylim=(-1.2, 1.9)); ax[2].legend(loc="upper center", fontsize=10)
    fig.tight_layout()

    def frame(k):
        x = k / 40
        a, i = np.cos(2 * np.pi * x), np.sin(2 * np.pi * x)
        th = 0.7 * a
        rope.set_data([0, 3.6 * np.sin(th)], [1, 1 - 3.6 * np.cos(th)])
        ball.set_data([3.6 * np.sin(th)], [1 - 3.6 * np.cos(th)])
        plus.set_text(("+" if a > 0 else "-") * int(round(4 * abs(a)))); minus.set_text(("-" if a > 0 else "+") * int(round(4 * abs(a))))
        cur.set_text("current " + ("clockwise" if i > 0.15 else "anticlockwise" if i < -0.15 else "zero"))
        dot.set_data([x], [a]); dot2.set_data([x], [i])
        return []
    FuncAnimation(fig, frame, frames=40).save(os.path.join(HERE, "images", "lc.gif"), writer=PillowWriter(fps=14), dpi=75)
    plt.close(fig)


def label_t(ax, x, y, c):
    return ax.text(x, y, "", ha="center", va="center", fontsize=17, color=c, weight="bold")


def ladder():
    """Energy landscape and levels of an LC circuit and of the transmon of this chip."""
    from lattice.hamiltonian import ej_for, transmon
    EC, f = 0.2357, 5.0
    EJ = ej_for(EC, f)
    w = transmon(EC, EJ, 5)[0]
    zero = 0.5 * np.sqrt(8 * EC * EJ) - EC / 4           # height of the lowest level above the bottom
    x = np.linspace(-np.pi, np.pi, 400)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)
    for a, U, E, t in ((ax[0], EJ * x**2 / 2, f * np.arange(4), "LC circuit: all steps equal"), (ax[1], EJ * (1 - np.cos(x)), w[:4], "Transmon: every step is smaller")):
        a.plot(x, U, color=GREY)
        for k, e in enumerate(E):
            y = e + zero
            r = np.abs(x)[np.argmin(np.abs(U - y))]
            a.plot([-r, r], [y, y], color=(BLUE, ORANGE, "#aab4c2", "#aab4c2")[k], lw=3)
            a.text(r + 0.12, y, str(k), va="center", fontsize=13, weight="bold")
            if k:
                a.annotate("", (0, y), (0, E[k - 1] + zero), arrowprops=dict(arrowstyle="<->", color=GREY))
                a.text(0.1, y - (E[k] - E[k - 1]) / 2, f"{E[k] - E[k - 1]:.2f} GHz", va="center")
        a.set(title=t, ylim=(0, 21), xlim=(-np.pi, np.pi), xlabel="phase across the junction or coil", xticks=[])
    ax[0].set_ylabel("energy (GHz)")
    fig.tight_layout()
    save(fig, "ladder")


def charge_noise():
    """Lowest levels against stray charge, solved in the charge basis."""
    n = np.arange(-15, 16)
    hop = 0.5 * (np.eye(31, k=1) + np.eye(31, k=-1))
    ng = np.linspace(-1, 1, 161)
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for a, r in zip(ax, (1, 5, 62)):
        E = np.array([np.linalg.eigvalsh(np.diag(4.0 * (n - g) ** 2) - r * hop)[:3] for g in ng])
        E = (E - E[:, 0].min()) / (E[:, 1] - E[:, 0]).min() if r == 1 else (E - E[:, 0].min()) / (E[:, 1] - E[:, 0]).mean()
        if r == 1:
            E = E / (E[:, 1] - E[:, 0]).mean()
        for k, c in enumerate((BLUE, ORANGE, "#aab4c2")):
            a.plot(ng, E[:, k], color=c, label=f"level {k}")
        a.set(title=f"EJ / EC = {r}" + ("  (this chip)" if r == 62 else ""), xlabel="stray charge nearby (electron pairs)", yticks=[])
    ax[0].set_ylabel("energy")
    ax[0].legend(loc="upper center", fontsize=9, ncol=3)
    ax[0].set_ylim(-0.1, 5)
    fig.tight_layout()
    save(fig, "charge-noise")


def rabi():
    t = np.linspace(0, 100, 400)
    d = np.linspace(-40, 40, 201)
    W = 0.020                                            # 20 MHz drive
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
    ax[0].plot(t, 100 * np.sin(np.pi * W * t) ** 2, color=BLUE)
    for x, s in ((12.5, "stop here:\n50 / 50"), (25, "stop here:\na full flip")):
        y = 100 * np.sin(np.pi * W * x) ** 2
        ax[0].plot([x], [y], "o", color=ORANGE, ms=9)
        ax[0].annotate(s, (x, y), (x + 5, y + (0 if x < 20 else 3)), va="center", fontsize=10.5)
    ax[0].set(xlabel="length of the microwave pulse (nanoseconds)", ylabel="chance of finding 1 (%)", title="Longer pulse, further round the sphere", ylim=(0, 112))
    D = d[:, None] / 1000
    P = W**2 / (W**2 + D**2) * np.sin(np.pi * np.sqrt(W**2 + D**2) * t[None]) ** 2
    m = ax[1].pcolormesh(t, d, 100 * P, cmap="Blues", shading="auto", rasterized=True)
    fig.colorbar(m, ax=ax[1], label="chance of finding 1 (%)")
    ax[1].set(xlabel="length of the pulse (nanoseconds)", ylabel="pulse off tune by (MHz)", title="Only the right note works")
    fig.tight_layout()
    save(fig, "rabi")


def rabi_gif():
    fig = plt.figure(figsize=(7.6, 3.6))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    b = fig.add_subplot(1, 2, 2)
    t = np.linspace(0, 1, 100)
    b.set(xlabel="pulse length", ylabel="chance of 1 (%)", xticks=[], ylim=(-3, 105))

    def frame(k):
        a = 2 * np.pi * k / 36
        ax.clear(); sphere(ax)
        p = np.linspace(0, a, 40)
        ax.plot(0 * p, np.sin(p), np.cos(p), color=ORANGE, lw=2)
        ray(ax, (0, np.sin(a), np.cos(a)), BLUE)
        for q in list(b.lines):
            q.remove()
        b.plot(t, 100 * np.sin(np.pi * t) ** 2, color=PALE)
        b.plot(t[t <= k / 36], 100 * np.sin(np.pi * t[t <= k / 36]) ** 2, color=ORANGE)
        b.plot([k / 36], [100 * np.sin(np.pi * k / 36) ** 2], "o", color=BLUE, ms=10)
        return []
    fig.subplots_adjust(left=0, bottom=0.15, right=0.97, wspace=0.12)
    FuncAnimation(fig, frame, frames=36).save(os.path.join(HERE, "images", "rabi.gif"), writer=PillowWriter(fps=12), dpi=80)
    plt.close(fig)


def readout():
    rng = np.random.default_rng(3)
    f = np.linspace(-6, 6, 400)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.1))
    for s, c, n in ((-1, ORANGE, "qubit is 1"), (1, BLUE, "qubit is 0")):
        S = 1 - 0.9 / (1 + 1j * (f - s) / 0.75)
        ax[0].plot(f, np.abs(S), color=c, label=n)
        p = rng.normal((1.6 * s, 0), 0.62, (400, 2))
        ax[1].scatter(*p.T, s=11, color=c, alpha=0.55, lw=0, label=n)
    ax[0].axvline(0, color=GREY, ls="--", lw=1.3)
    ax[0].text(0.12, 0.012, "listen here", color=GREY)
    ax[0].set(title="The resonator changes its note", xlabel="frequency (MHz from the middle)", ylabel="signal that comes through", ylim=(0, 1.25))
    ax[1].axvline(0, color=GREY, ls="--", lw=1.3)
    ax[1].set(title="400 simulated readings of each", xlabel="signal, part 1", ylabel="signal, part 2", xticks=[], yticks=[], ylim=(-2.4, 3))
    for a in ax:
        a.legend(loc="upper right" if a is ax[1] else "upper center", ncol=2, fontsize=10, markerscale=3)
    fig.tight_layout()
    save(fig, "readout")


def cold():
    from scipy.constants import h, k
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.1), gridspec_kw=dict(width_ratios=(1.25, 1)))
    rows = [("Your room", 295), ("Antarctica, coldest", 184), ("Liquid nitrogen", 77), ("Liquid helium", 4.2), ("Outer space", 2.7), ("Aluminium turns\nsuperconducting", 1.2), ("The chip", 0.01)]
    y = np.arange(len(rows))[::-1]
    ax[0].hlines(y, 0.004, [r[1] for r in rows], color=PALE, lw=3)
    ax[0].scatter([r[1] for r in rows], y, s=90, color=[BLUE if r[0] == "The chip" else ORANGE if "Alum" in r[0] else "#aab4c2" for r in rows], zorder=3)
    for r, q in zip(rows, y):
        ax[0].text(r[1] * 1.45, q, f"{r[1]:g} K", va="center")
    ax[0].set(xscale="log", yticks=y, yticklabels=[r[0] for r in rows], xlim=(0.004, 3000), title="How cold", xlabel="temperature (kelvin, each mark is 10 times more)")
    T = np.logspace(-2, 2.5, 300)
    ax[1].loglog(T, 1 / np.expm1(h * 5e9 / k / T), color=BLUE)
    ax[1].axhline(1, color=GREY, ls="--", lw=1.2)
    ax[1].text(0.012, 1.8, "one stray packet", color=GREY)
    ax[1].set(title="Heat noise at 5 GHz", xlabel="temperature (kelvin)", ylabel="average stray energy packets", ylim=(1e-10, 1e4))
    ax[1].grid(color=PALE)
    fig.tight_layout()
    save(fig, "cold")


# ---------------------------------------------------------------- part 3: the chip

def swap():
    """Two coupled qubits: same frequency against different frequencies."""
    t = np.linspace(0, 100, 500)
    g = 0.010
    fig, ax = plt.subplots(1, 2, figsize=(11, 3.7), sharey=True)
    for a, d, s in ((ax[0], 0, "Same frequency: the energy moves over"), (ax[1], 0.1, "100 MHz apart: it mostly stays home")):
        W = np.sqrt(d**2 + 4 * g**2)
        p = 4 * g**2 / W**2 * np.sin(np.pi * W * t) ** 2
        a.plot(t, 100 * (1 - p), color=BLUE, label="qubit A")
        a.plot(t, 100 * p, color=ORANGE, label="qubit B")
        a.set(title=s, xlabel="time (nanoseconds)", ylim=(-3, 125))
        a.legend(ncol=2, loc="upper center")
    ax[0].set_ylabel("where the energy is (%)")
    fig.tight_layout()
    save(fig, "swap")


def coupler():
    """Interaction against coupler frequency for the pair in the middle of this chip."""
    from lattice import cell
    from lattice.hamiltonian import Chip
    chip = Chip(cell.pair(cell.load()[0]), 4.95, 5.05, levels=(4, 5, 4))
    fc = np.linspace(5.9, 7.8, 60)
    zz = 1e6 * np.array([chip.zz(f) for f in fc])
    idle = chip.idle_point()
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ax.axhline(0, color=GREY, lw=1)
    ax.plot(fc, zz, color=BLUE)
    ax.plot([idle], [0], "o", color=ORANGE, ms=11, zorder=4)
    lo = zz.min()
    ax.annotate(f"switched off\ncoupler at {idle:.2f} GHz", (idle, 0), (idle + 0.12, 0.85 * lo), arrowprops=dict(arrowstyle="-", color=GREY))
    ax.set(xlabel="frequency the coupler is tuned to (GHz)", ylabel="unwanted push between qubits, ZZ (kHz)", title="One dial can switch the push off")
    ax.grid(color=PALE)
    save(fig, "coupler")


def _yield():
    return json.load(open(os.path.join(ROOT, "results", "yield.json")))


def factory_luck():
    """One plan and what two different factories make of it, judged by the rules of the chip."""
    from lattice.yields import rules, tile
    y = _yield()
    plan = tile(next(r["values"] for r in y["rows"] if r["tile"] == 4 and r["sigma"] == 0.005), 8)
    rule = rules(8, y["window"], y["diagonal"], y["straight"])
    a, b, lo, hi = rule
    rng = np.random.default_rng(5)
    fig, ax = plt.subplots(1, 3, figsize=(14, 5))
    for q, s, name in zip(ax, (0, 0.005, 0.020), ("The plan", "Precise factory (5 MHz)", "Rough factory (20 MHz)")):
        f = plan + s * rng.standard_normal(64)
        d = np.abs(f[a] - f[b])
        bad = (d < lo) | (d > hi)
        im = q.scatter(np.arange(64) % 8, -(np.arange(64) // 8), c=5000 + 1000 * f, s=240, cmap="Blues", vmin=4780, vmax=5190, edgecolor="#8899aa", zorder=3)
        for i, j in zip(a[bad], b[bad]):
            q.plot([i % 8, j % 8], [-(i // 8), -(j // 8)], color=RED, lw=5, zorder=2)
        q.set(title=f"{name}\n{bad.sum()} broken rule{'' if bad.sum() == 1 else 's'}", aspect="equal", xlim=(-0.6, 7.6), ylim=(-7.6, 0.6))
        q.axis("off")
    fig.colorbar(im, ax=ax, label="qubit frequency (MHz)", shrink=0.7, pad=0.02)
    fig.text(0.44, 0.13, "red line: two qubits that disturb each other", ha="center", color=GREY)
    save(fig, "factory-luck")


def layout_zoom():
    """One real corner of the chip, with names on the parts."""
    from lattice.layout import build
    qubits, bars, jj, etch = build()
    fig, ax = plt.subplots(figsize=(10.5, 7.4))
    ax.set_facecolor(METAL)
    for p in getattr(etch, "geoms", [etch]):
        ax.fill(*p.exterior.xy, color=CHIP, lw=0)
        for h in p.interiors:
            ax.fill(*h.xy, color=METAL, lw=0)
    for g, c in ((qubits, BLUE), (bars, ORANGE), (jj, RED)):
        for p in g:
            ax.fill(*p.exterior.xy, color=c, lw=0)
    ax.set(xlim=(-430, 430), ylim=(-300, 300), aspect="equal", xlabel="micrometres (1000 = 1 mm)")
    box = dict(boxstyle="round,pad=0.35", fc="white", ec="#aab4c2")
    line = dict(arrowstyle="-", color=INK)
    for x, y in ((0, 108), (0, -108)):
        ax.text(x, y, "coupler", ha="center", va="center", color="white", weight="bold", fontsize=14)
    ax.text(0, 0, "ground metal", ha="center", va="center", fontsize=13)
    ax.annotate("qubit: the whole metal cross", (200, -200), (300, -268), bbox=box, arrowprops=line, ha="center")
    ax.annotate("Josephson junction", (-250, 225), (-330, 268), bbox=box, arrowprops=line, ha="center")
    ax.annotate("dark: bare silicon, metal removed", (28, 225), (60, 275), bbox=box, arrowprops=line, ha="center")
    save(fig, "layout-zoom")


def field():
    """Side view of two metal strips on silicon: potential from a finite-difference solve."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import spsolve
    nx, ny = 240, 120
    eps = np.where(np.arange(ny) < 60, 11.45, 1.0)
    V = np.full((ny, nx), np.nan)
    V[[0, -1], :] = 0; V[:, [0, -1]] = 0
    V[60, :60] = 0; V[60, 180:] = 0                       # ground
    V[60, 84:112] = 1; V[60, 128:156] = 0                 # the two islands
    free = np.isnan(V); idx = -np.ones_like(V, int); idx[free] = np.arange(free.sum())
    r, c, v, rhs = [], [], [], np.zeros(free.sum())
    for y, x in zip(*np.nonzero(free)):
        total = 0
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            e = 0.5 * (eps[y] + eps[y + dy])
            total += e
            if free[y + dy, x + dx]:
                r.append(idx[y, x]); c.append(idx[y + dy, x + dx]); v.append(-e)
            else:
                rhs[idx[y, x]] += e * V[y + dy, x + dx]
        r.append(idx[y, x]); c.append(idx[y, x]); v.append(total)
    V[free] = spsolve(coo_matrix((v, (r, c))).tocsr(), rhs)
    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    m = ax.imshow(V, origin="lower", cmap="Blues", aspect="equal", extent=(0, nx, -60, 60))
    ax.contour(V, levels=np.arange(0.1, 1, 0.1), colors="#5a6b80", linewidths=0.8, extent=(0, nx, -60, 60))
    for a, b, col in ((0, 60, METAL), (180, 240, METAL), (84, 112, BLUE), (128, 156, ORANGE)):
        ax.add_patch(Rectangle((a, -1), b - a, 3, fc=col, ec=INK, lw=0.6, zorder=4))
    label(ax, 98, 12, "1 volt", weight="bold"); label(ax, 142, 12, "0 volt", weight="bold")
    label(ax, 25, 10, "ground"); label(ax, 215, 10, "ground"); label(ax, 25, -40, "silicon"); label(ax, 25, 45, "empty space")
    fig.colorbar(m, ax=ax, label="voltage", shrink=0.85)
    ax.axis("off")
    save(fig, "field")


def mesh():
    from lattice.cell import load
    C0, _, data = load()
    h = np.array([r["h"] for r in data["runs"]])
    y = np.array([r["C"] for r in data["runs"]])[:, 0, 0]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot([0, h.max()], [C0[0, 0], C0[0, 0] + (y[-1] - C0[0, 0]) / h[-1] * h.max()], color=PALE, ls="--")
    ax.plot(h, y, "o", color=BLUE, ms=10)
    ax.plot([0], [C0[0, 0]], "o", mfc="white", mec=ORANGE, mew=3, ms=11)
    ax.annotate("our answer: the value\nfor endlessly fine triangles", (0, C0[0, 0]), (2.2, C0[0, 0] + 0.7), va="center")
    ax.set(xlabel="triangle size at the metal edges (micrometres)", ylabel="qubit capacitance (fF)", title="Finer triangles, better answer", xlim=(-0.6, 15))
    ax.grid(color=PALE)
    save(fig, "mesh")


def fab():
    """Side view of the chip after every step."""
    fig, axes = plt.subplots(2, 4, figsize=(15, 6.4))
    names = ("1. Clean silicon", "2. Cover with metal", "3. Spin on resist", "4. Draw with light or electrons", "5. Wash away the drawn part", "6. Etch the bare metal", "7. Remove the resist", "8. Add the tiny junction")
    gaps = ((2.4, 3.4), (6.6, 7.6))
    solid = ((0, 2.4), (3.4, 6.6), (7.6, 10))
    for k, (ax, t) in enumerate(zip(axes.flat, names)):
        blank(ax, (0, 10), (0, 6))
        ax.set_title(t, fontsize=12.5)
        ax.add_patch(Rectangle((0, 0), 10, 2, fc=CHIP)); label(ax, 5, 1, "silicon", 11, "white")
        if k >= 1:
            for a, b in ((0, 10),) if k < 5 else solid:
                ax.add_patch(Rectangle((a, 2), b - a, 0.6, fc=METAL))
        if 2 <= k <= 5:
            for a, b in ((0, 10),) if k < 4 else solid:
                ax.add_patch(Rectangle((a, 2.6), b - a, 0.9, fc=RESIST))
        if k == 1:
            label(ax, 5, 3.1, "aluminium, about 0.1 micrometre thick", 10.5, GREY)
        if k == 2:
            label(ax, 5, 4.0, "resist: a light-sensitive paint", 10.5, GREY)
        if k == 3:
            for a, b in gaps:
                ax.add_patch(Rectangle((a, 2.6), b - a, 0.9, fc="#e79a63"))
                for q in np.linspace(a + 0.2, b - 0.2, 3):
                    arrow(ax, (q, 5.4), (q, 3.6), YELLOW)
        if k == 7:
            ax.add_patch(Rectangle((2.4, 2), 1.0, 0.2, fc=BLUE)); ax.add_patch(Rectangle((2.8, 2.1), 0.2, 0.2, fc=RED))
            ax.add_patch(Circle((2.9, 2.2), 0.55, fc="none", ec=RED, lw=2))
            ax.add_patch(FancyBboxPatch((4.6, 3.3), 4.6, 2.2, boxstyle="round,pad=0.1", fc="white", ec=RED, lw=1.6))
            arrow(ax, (3.4, 2.5), (4.5, 3.6), RED, 1.4)
            ax.add_patch(Rectangle((4.9, 3.7), 2.4, 0.45, fc=BLUE)); ax.add_patch(Rectangle((6.3, 4.3), 2.6, 0.45, fc=AQUA)); ax.add_patch(Rectangle((6.3, 4.15), 1.0, 0.15, fc=OXIDE))
            label(ax, 6.9, 5.15, "metal, skin, metal", 10, GREY)
    fig.tight_layout()
    save(fig, "fab")


def shadow():
    """Double-angle evaporation below a resist bridge."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.7))
    for k, (ax, t) in enumerate(zip(axes, ("1. Aluminium from the left", "2. Let in a little oxygen", "3. Aluminium from the right"))):
        blank(ax, (0, 12), (0, 8.4)); ax.set_title(t)
        ax.add_patch(Rectangle((0, 0), 12, 1, fc=CHIP)); label(ax, 6, 0.5, "silicon", 11, "white")
        ax.add_patch(Rectangle((4.9, 4), 2.2, 0.8, fc=RESIST)); label(ax, 6, 4.4, "bridge", 10.5)
        for a in (0, 11.0):
            ax.add_patch(Rectangle((a, 1), 1, 3.8, fc=RESIST))
        s = 0.42                                              # tan of the angle
        # a ray through (x, 4) lands s*3 further to the right (from the left) or to the left
        first = [(1.0 + 3.8 * s, 4.9 + 3 * s), (7.1 + 3.8 * s, 11.0)]
        second = [(1.0, 4.9 - 3 * s), (7.1 - 3.8 * s, 11.0 - 3.8 * s)]
        for a, b in first:
            ax.add_patch(Rectangle((a, 1), b - a, 0.45, fc=BLUE))
        if k >= 1:
            for a, b in first:
                ax.add_patch(Rectangle((a, 1.45), b - a, 0.13, fc=OXIDE))
        if k == 1:
            rng = np.random.default_rng(0)
            for x, y in zip(rng.uniform(1.6, 10.6, 26), rng.uniform(2.1, 7.6, 26)):
                if not (4.4 < x < 7.6 and 3.5 < y < 5.3):
                    ax.plot([x, x + 0.22], [y, y], "o", color=OXIDE, ms=5, alpha=0.6)
            label(ax, 6, 7.9, "oxygen makes a skin about 1 nanometre thick", 11, GREY)
        if k == 2:
            for a, b in second:
                on = [(max(a, p), min(b, q)) for p, q in first if min(b, q) > max(a, p)]
                ax.add_patch(Rectangle((a, 1.0), b - a, 0.45, fc=AQUA, zorder=1.5))
                for p, q in first:
                    ax.add_patch(Rectangle((p, 1), q - p, 0.45, fc=BLUE, zorder=1.6))
                for p, q in on:
                    ax.add_patch(Rectangle((p, 1.58), q - p, 0.45, fc=AQUA, zorder=2))
            p, q = max(second[1][0], first[0][0]), min(first[0][1], second[1][1])
            ax.add_patch(Ellipse(((p + q) / 2, 1.5), 1.5, 2.2, fc="none", ec=RED, lw=2.4, zorder=6))
            label(ax, (p + q) / 2, 3.05, "junction", 12, RED, weight="bold")
        if k != 1:
            d = 1 if k == 0 else -1
            for x in ((2.4, 4.2, 8.6, 10.2) if k == 0 else (1.8, 3.6, 7.9, 9.6)):
                arrow(ax, (x - d * s * 2.4, 7.9), (x, 5.5), BLUE if k == 0 else AQUA)
    fig.tight_layout()
    save(fig, "shadow")


def flipchip():
    fig, ax = plt.subplots(figsize=(12, 4.8))
    blank(ax, (0, 24), (0, 9.4))
    ax.add_patch(Rectangle((1, 1), 22, 2, fc=CHIP)); label(ax, 12, 2, "bottom chip: wires for control and readout", 12.5, "white")
    ax.add_patch(Rectangle((5, 5), 14, 2, fc=CHIP)); label(ax, 12, 6, "top chip, face down: 64 qubits and 112 couplers", 12.5, "white")
    for a, b in ((1.4, 3.6), (4.2, 7.4), (8.4, 11), (12.2, 15), (16.4, 19), (20, 22.6)):
        ax.add_patch(Rectangle((a, 3), b - a, 0.28, fc=YELLOW))
    for a, b, c in ((5.4, 7.6, METAL), (8.4, 10.6, BLUE), (11.6, 12.9, ORANGE), (13.8, 16, BLUE), (16.8, 18.7, METAL)):
        ax.add_patch(Rectangle((a, 4.72), b - a, 0.28, fc=c))
    for x in (6.1, 17.5):
        ax.add_patch(Rectangle((x - 0.35, 3.28), 0.7, 1.44, fc=AQUA))
    for x, c, t in ((1.5, BLUE, "qubit"), (5, ORANGE, "coupler"), (9, AQUA, "metal bump: joins and grounds"), (18.2, YELLOW, "wires")):
        ax.add_patch(Rectangle((x, 8.1), 0.6, 0.5, fc=c)); label(ax, x + 0.9, 8.35, t, 12, ha="left")
    for x, y in ((1.8, 0.2), (22.2, 0.2)):
        ax.plot([x, x + (-1.5 if x < 10 else 1.5)], [3.28, 1.6], color=YELLOW, lw=2)
    label(ax, 12, 0.3, "gap between the chips: about 0.01 mm. Drawing not to scale.", 11.5, GREY)
    save(fig, "flipchip")


ALL = dict(zoom=zoom, bit_qubit=bit_qubit, waves=waves, amplitudes=amplitudes, gates=gates, entangle=entangle, grover=grover, errors=errors, lc=lc,
           ladder=ladder, charge_noise=charge_noise, rabi=rabi, rabi_gif=rabi_gif, readout=readout, cold=cold, swap=swap, coupler=coupler,
           factory_luck=factory_luck, layout_zoom=layout_zoom, field=field, mesh=mesh, fab=fab, shadow=shadow, flipchip=flipchip)


def run(name):
    ALL[name]()
    return name


if __name__ == "__main__":
    names = sys.argv[1:] or list(ALL)
    with ProcessPoolExecutor(4) as pool:
        for n in pool.map(run, names):
            print(n)
