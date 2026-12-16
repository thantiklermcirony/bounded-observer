"""Every road on one map.

Take any step that mixes two things and loses nothing, and take it again and again. One number, N = tr^2 / det, decides the whole
trajectory (`every_road`). Write it as N = 4 cosh^2((E + iT)/2). Then E is how much the step favours one thing over the other,
the arrow, and T is how far it turns, the turn. A step and its reverse have the same N, so it is enough to draw E >= 0 and
0 <= T <= 180 degrees: one half-strip holds every road there is.

  the left wall (E = 0)     it only turns; it comes home after m steps exactly if T = 360 k/m degrees (`closes_after_iff`)
  the floor     (T = 0)     it only settles
  the corner    (0, 0)      it walks on at a steady pace: a step
  the ceiling   (T = 180)   it hops from side to side
  inside                    it does both: a spiral

This script puts real and exact examples on the map, and checks each of them by taking the steps.

Run:  python every_road.py
"""
import cmath
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def place(N):
    "from the number to the place on the map"
    w = cmath.acosh(cmath.sqrt(N) / 2)
    E, T = abs(2 * w.real), abs(2 * w.imag) % (2 * math.pi)
    T = min(T, 2 * math.pi - T)
    return E, T


def number(E, T):
    return 4 * cmath.cosh(complex(E, T) / 2) ** 2


def of(M):
    M = np.array(M, complex)
    return complex(np.trace(M) ** 2 / np.linalg.det(M))


def four(a, b, c, d):
    "the number from four equally spaced readings"
    return (a - c) * (b - d) / ((a - b) * (c - d))


rows = []


def put(name, N, kind, note, err=None):
    E, T = place(N)
    assert abs(number(E, T) - N) < 1e-6 * max(1, abs(N)) or abs(number(E, -T) - N) < 1e-6 * max(1, abs(N)), name
    rows.append(dict(name=name, N=[N.real, N.imag] if isinstance(N, complex) and abs(N.imag) > 1e-9 else float(complex(N).real),
                     E=E, T=math.degrees(T), kind=kind, note=note, err=err))


# ---------------------------------------------------------------- measured
w = math.radians(360 / 23.4)                                        # patterns/shadows.py: one turn of the sky in 23.4 +- 0.4 hours
put("A sundial, one hour", 4 * math.cos(w) ** 2, "measured", "read off a photo of unknown place, tilt and camera", err=2 * 360 * 0.4 / 23.4 ** 2)
for dil, (N, e) in json.load(open(os.path.join(HERE, "yeast_why.json")))["N"].items():      # with a shift allowed for each day
    put("Yeast, one day, diluted 1:%s" % dil, N, "measured", "N = %.2f +- %.2f, data of Dai and others 2012" % (N, e), err=e)
put("Yeast in a bottle, three hours", 6.49, "measured", "Carlson 1913, hours 0, 3, 6 and 9")
put("A round of chords in rock", 8.4 + 2 + 1 / 8.4, "measured", "I-VI-IV-I is 8.4 times likelier than the same loop backwards")

# ---------------------------------------------------------------- exact
phi = (1 + math.sqrt(5)) / 2
put("The Fibonacci numbers", of([[1, 1], [1, 0]]).real, "exact", "each is the sum of the two before; the ratio hops round the golden ratio and settles")
put("Something that halves", 2 + 2 + 1 / 2, "exact", "one half-life of anything")
put("Doomsday growth", four(*[1 / (9 - t) for t in range(4)]), "exact", "A/(D - t), and anything at a steady pace")
put("Trade two places", 0.0, "exact", "back after two steps")
for m, name in ((3, "One third of a turn"), (4, "A quarter turn"), (5, "One fifth of a turn"), (6, "One sixth of a turn")):
    put(name, 4 * math.cos(math.pi / m) ** 2, "exact", {3: "share 1: an ordinary alike traveller", 4: "Ising anyons: share 2", 5: "Fibonacci anyons: share 2.618", 6: "share 3"}[m])
L = math.log(256)                                                   # de Smit and Lenstra 2003: straightened, the print repeats 256 times smaller
z = cmath.exp(L * 2j * math.pi / (2j * math.pi + L))
put("Escher's Print Gallery", z + 2 + 1 / z, "exact", "turned by %.1f degrees and %.2f times smaller, it is the same print" % (math.degrees(cmath.phase(z)), abs(z)))

if __name__ == "__main__":
    print(__doc__.split("\n")[0], "\n")
    print("%-34s %-10s %18s %8s %8s  %s" % ("road", "", "N", "arrow E", "turn T", ""))
    for r in rows:
        n = "%.3f" % r["N"] if not isinstance(r["N"], list) else "%.2f%+.2fi" % tuple(r["N"])
        print("%-34s %-10s %18s %8.3f %7.1f   %s" % (r["name"], r["kind"], n, r["E"], r["T"], r["note"]))

    print("\nchecks")
    rng = np.random.default_rng(1)
    bad = 0
    for _ in range(20000):                                           # any real step: N is real, and the five cases of `every_road` are all there are
        M = rng.normal(size=(2, 2))
        N = of(M).real
        E, T = place(N)
        a, b = np.linalg.eigvals(M)
        r = a / b
        want = (abs(math.log(abs(r))), abs(cmath.phase(r)))
        bad += abs(E - want[0]) > 1e-5 or abs(T - want[1]) > 1e-5
        wall = E < 1e-9 or T < 1e-9 or abs(T - math.pi) < 1e-9
        bad += not wall
    print("  20,000 random real steps: arrow and turn are the size and the angle of the ratio of the two eigenvalues, and every one lies on the edge of the map. wrong: %d" % bad)
    home = 0
    for m in range(2, 60):
        for k in range(1, m):
            if math.gcd(k, m) == 1:
                t = math.pi * k / m
                M = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
                P = np.linalg.matrix_power(M, m)
                home += abs(P[0, 1]) > 1e-9 or abs(P[0, 0] - P[1, 1]) > 1e-9
                home += any(abs(np.linalg.matrix_power(M, j)[0, 1]) < 1e-9 for j in range(1, m))
    print("  turns by 360 k/m degrees on the map come home after m steps and not before, for all m below 60. wrong: %d" % home)
    vals = sorted({round(4 * math.cos(math.pi * k / m) ** 2, 12) for m in range(2, 200) for k in range(1, m)})
    print("  roads that come home within 200 steps lie at most %.4f apart in N, so no reading with an error can say 'exactly home'" % max(b - a for a, b in zip(vals, vals[1:])))

    print("\nhow rest can end: what is at rest comes back after a push. It stops doing so when the arrow E of its return shrinks to nothing,")
    print("that is, when its road reaches the left wall. There are three places to hit the wall.")
    rest = [("the corner, T = 0", "it slips away and does not come back", 4.0, "yeast, diluted too far: N sinks from 36 to 3.97 +- 0.05"),
            ("between, 0 < T < 180", "it starts to go round", None, "flour beetles: steady numbers turn into cycles that never quite repeat"),
            ("the top, T = 180", "it starts to alternate", 0.0, "heart muscle, paced too fast: long and short beats take turns")]
    for a, b, N, c in rest:
        print("  %-22s %-38s %-8s %s" % (a, b, "N = %g" % N if N is not None else "0<N<4", c))
    json.dump(rows, open(sys.argv[1], "w"), indent=1) if len(sys.argv) > 1 else None
