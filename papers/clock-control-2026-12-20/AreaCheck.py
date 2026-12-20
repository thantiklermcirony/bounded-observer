"""Checks for AreaReview.md. Run python AreaCheck.py [part ...]

No part named means all of them. Needs numpy. Entropies are in bits unless a line says nats.
The numbers in the note are the numbers printed here. The checks test examples. They prove nothing in general.
Where a part draws at random it has a seed of its own, so every part prints the same alone as in a full run.

The published note is AREA_WITH_ECHOES.md. Its premise L speaks of weights, the squares of the
amplitudes. Its two proofs split the amplitude. The parts here show, with our own code:

  small     two links, the same four weights, one sign: nothing shared, or one whole bit
  chains    two chains of n links at one common observer: n bits, with nobody else on the edge
  turns     the signed amplitude does not change when any observer turns its private frame
  relay     GPT's matrices for the six relays multiply as the group, and their echo sees one bit
  closed    closed loops: under L the edge is a floor, under the mended premise it is the count
  many      the same for webs drawn at random, with doubled links and links along the edge
  noteweb   the hole in the published note's own web, with its own weights
  most      the note's own web with phases: as much as the smaller side can hold
  purity    GPT's identity for the lack of purity, and its two limits on the extra entropy
  split     turns and velocities: what the second term of the published formula has to mean
  apart     a region in two pieces shares less than its edge label holds
  pieces    both sides in pieces: what is shared is at most what the pieces of one side can read of the label
  extra     further factors across the edge: how much each can add to the edge
  twolink   a positive factor on two links through an edge observer breaks the rule without any sign
  open      the published bound for open loops fails under L, in GPT's triangle
  noteopen  the same in the published note's own web for open loops
  mended    the bound holds when the amplitude is a product of local factors, counted piece by piece
  start     what happens if a loop's factor hangs on where the loop is started
  count     the number N in the bound is the number of values of a piece, and not of a link
  ring      the edge of the theorem on sharing and the edge of a web are two things
"""
import itertools
import sys
from fractions import Fraction

import numpy as np

SEED = 20261221
G = list(itertools.permutations(range(3)))
NUM = {g: i for i, g in enumerate(G)}
ONE = NUM[(0, 1, 2)]
MUL = [[NUM[tuple(a[b[i]] for i in range(3))] for b in G] for a in G]      # MUL[a][b] is a after b
INV = [next(j for j in range(6) if MUL[i][j] == ONE) for i in range(6)]
K = [ONE, NUM[(1, 0, 2)]]                                                   # the turns
SWAP = K[1]
X = [0 if g in K else 1 for g in range(6)]                                  # what an echo sees: at rest, or moving
W = [Fraction(1, 2) ** X[g] for g in range(6)]                              # the weight of one link, sum 4
CHI = [sum(g[i] == i for i in range(3)) for g in G]                         # 3 when a loop closes, as in check_edge.py
LOG6 = float(np.log2(6))


def say(name, ok, text):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}", flush=True)
    assert ok, name


def bits(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 1e-15]
    return abs(float(-(p * np.log2(p)).sum()))


def shared(M):
    """Entropy, in bits, of one side of the pure state whose table of amplitudes is M."""
    s = np.linalg.svd(np.asarray(M, dtype=complex), compute_uv=False) ** 2
    return bits(s / s.sum())


def rank(M):
    s = np.linalg.svd(np.asarray(M, dtype=complex), compute_uv=False)
    return int((s > 1e-9 * s[0]).sum())


def read_off(M):
    """What the two sides have in common if every link is read as it is: the records, in bits."""
    P = np.abs(np.asarray(M)) ** 2
    P = P / P.sum()
    return bits(P.sum(1)) + bits(P.sum(0)) - bits(P.ravel())


def weight(w):
    return [1.0 if g in K else w for g in range(6)]


# ---------------------------------------------------------------- the smallest case

def small():
    half = Fraction(1, 2)
    plus = [[half, half], [half, half]]
    minus = [[half, half], [half, -half]]
    same = all(plus[i][j] ** 2 == minus[i][j] ** 2 == Fraction(1, 4) for i in range(2) for j in range(2))
    det_plus = plus[0][0] * plus[1][1] - plus[0][1] * plus[1][0]
    det_minus = minus[0][0] * minus[1][1] - minus[0][1] * minus[1][0]
    mmt = [[sum(minus[i][k] * minus[j][k] for k in range(2)) for j in range(2)] for i in range(2)]
    P, M = np.array(plus, float), np.array(minus, float)
    say("small, the weights", same, "both tables give each of the four arrangements the weight 1/4")
    say("small, the minors", det_plus == 0 and det_minus == Fraction(-1, 2),
        f"all plus: minor {det_plus}, a product. One minus: minor {det_minus}, no product")
    say("small, what is shared", mmt == [[half, 0], [0, half]] and shared(P) < 1e-12 and abs(shared(M) - 1) < 1e-12,
        f"all plus: {shared(P):.6f} bits. One minus: {shared(M):.6f} bits, and M M^T is half the unit table exactly")
    turned = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2)      # the turned question: rest plus moving, or rest less moving
    a0, a1, b0, b1 = read_off(P), read_off(M), read_off(turned @ P), read_off(turned @ M)
    say("small, how it shows", max(a0, a1, b0) < 1e-12 and abs(b1 - 1) < 1e-12,
        f"both links read as they are: the answers have {a0:.6f} bits in common with all plus and {a1:.6f} with one minus. "
        f"One link asked the turned question: {b0:.6f} and {b1:.6f}")


def chain_table(n, signed):
    """Two chains of n links at one common observer. Rows: the links of R. Columns: the links of C."""
    cfg = list(itertools.product(range(6), repeat=n))
    root = [np.sqrt(float(np.prod([W[g] / 4 for g in c]))) for c in cfg]
    xs = [tuple(X[g] for g in c) for c in cfg]
    M = np.outer(root, root)
    if signed:
        S = np.array([[(-1) ** sum(a * b for a, b in zip(x, y)) for y in xs] for x in xs])
        M = M * S
    return M


def chains():
    out = []
    for n in (1, 2, 3, 4):
        plus, minus = chain_table(n, False), chain_table(n, True)
        assert np.allclose(plus ** 2, minus ** 2) and abs((minus ** 2).sum() - 1) < 1e-12
        out.append((n, shared(plus), shared(minus), read_off(minus)))
    say("chains, by the whole table", all(a < 1e-9 and abs(b - n) < 1e-9 and c < 1e-9 for n, a, b, c in out),
        "; ".join(f"{n} links: {a:.6f} and {b:.6f} bits" for n, a, b, c in out)
        + " (all plus, and signed). Both have the same weights, one observer is on the edge, and the links read as they are have nothing in common")
    exact = []
    for n in range(1, 9):
        strings = list(itertools.product((0, 1), repeat=n))
        T = np.array([[(-1) ** sum(a * b for a, b in zip(x, y)) for y in strings] for x in strings], dtype=np.int64)
        exact.append(bool((T @ T.T == (2 ** n) * np.eye(2 ** n, dtype=np.int64)).all()))
    say("chains, in whole numbers", all(exact),
        "for 1 to 8 links the table of signs times its transpose is 2^n times the unit table, so n bits are shared")
    other = []
    for w in (1.0, 0.3, 0.02):                                  # one signed pair with the published note's own weights
        root = np.sqrt(np.array(weight(w)) / sum(weight(w)))
        M = np.outer(root, root) * np.array([[(-1) ** (X[g] * X[h]) for h in range(6)] for g in range(6)])
        other.append((w, shared(M)))
    say("chains, other weights", all(s > 0.04 for _, s in other),
        "one signed pair shares " + ", ".join(f"{s:.6f} bits at weight of motion {w:g}" for w, s in other)
        + ". It is one whole bit only where rest and motion are equally likely")
    U = np.array([[np.exp(2j * np.pi * j * k / 6) for k in range(6)] for j in range(6)]) / 6
    say("chains, six phases", abs(shared(U) - LOG6) < 1e-9 and np.allclose(np.abs(U) ** 2, 1 / 36),
        f"two links with all 36 weights alike and the phases of a sixth turn: {shared(U):.6f} bits = log2 6, with one observer on the edge")


def turns():
    """One link in R (observer 1 to 0), one in C (observer 2 to 0). Each of the three observers turns its frame."""
    amp = lambda g, h: float(np.sqrt(float(W[g] * W[h] / 16))) * (-1) ** (X[g] * X[h])
    worst = 0.0
    for g, h in itertools.product(range(6), repeat=2):
        for k0, k1, k2 in itertools.product(K, repeat=3):
            g2, h2 = MUL[MUL[k1][g]][INV[k0]], MUL[MUL[k2][h]][INV[k0]]
            worst = max(worst, abs(amp(g, h) - amp(g2, h2)))
    say("turns", worst == 0.0, f"over all 36 arrangements and all 8 choices of turns the signed amplitude changes by {worst}")


def relay():
    """GPT's matrices T_g = sgn(g) D P_g D^-1 with D = diag(1, 1, 2), in fractions."""
    D = [Fraction(1), Fraction(1), Fraction(2)]
    sgn = lambda g: (-1) ** sum(g[i] > g[j] for i in range(3) for j in range(i + 1, 3))
    T = [[[sgn(g) * D[r] / D[c] if g[c] == r else Fraction(0) for c in range(3)] for r in range(3)] for g in G]
    mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    det = lambda A: (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
                     + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
    group = all(mm(T[a], T[b]) == T[MUL[a][b]] for a in range(6) for b in range(6))
    dets = all(det(T[a]) == 1 for a in range(6))
    trace = [sum(T[a][i][j] ** 2 for i in range(3) for j in range(3)) for a in range(6)]
    echo = all(trace[a] == (3 if a in K else Fraction(21, 4)) for a in range(6))
    say("relay", group and dets and echo,
        "the six matrices multiply as the six permutations, each has determinant 1, and the echo of one link is 3 for a turn and 21/4 for the four others")


# ---------------------------------------------------------------- closed loops

WEB = dict(R=[(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)], C=[(1, 4), (2, 4), (3, 4)], V=5, edge=(1, 2, 3))   # as in check_edge.py
WEB2 = dict(R=[(0, 1), (0, 2), (1, 2)], C=[(1, 3), (2, 3)], V=4, edge=(1, 2))
WEB1 = dict(R=[(0, 1), (1, 2), (0, 2)], C=[(0, 3), (3, 4), (0, 4)], V=5, edge=(0,))
TORN = dict(R=[(0, 1), (2, 3)], C=[(1, 4), (2, 4)], V=5, edge=(1, 2))        # the region is two links that do not touch


def closed_web(web, amp_of):
    """All loops closed. amp_of(h, rel) gives the amplitude of the web with frames h."""
    R, C, V, edge = web["R"], web["C"], web["V"], web["edge"]
    rid, cid, rows = {}, {}, []
    for h in itertools.product(range(6), repeat=V - 1):
        h = (ONE,) + h
        rel = lambda i, j, h=h: MUL[h[i]][INV[h[j]]]
        e = tuple(rel(i, edge[0]) for i in edge[1:])
        r = rid.setdefault(tuple(rel(*l) for l in R), len(rid))
        c = cid.setdefault(tuple(rel(*l) for l in C), len(cid))
        rows.append((r, c, e, amp_of(h, rel)))
    M = np.zeros((len(rid), len(cid)), dtype=complex)
    for r, c, e, a in rows:
        M[r, c] = a
    norm = float((abs(M) ** 2).sum())
    pe, sect = {}, {}
    for r, c, e, a in rows:
        pe[e] = pe.get(e, 0.0) + abs(a) ** 2 / norm
        sect.setdefault(e, []).append((r, c, a))
    extra = 0.0
    for e, lst in sect.items():
        rr = {r: i for i, r in enumerate(sorted({r for r, _, _ in lst}))}
        cc = {c: i for i, c in enumerate(sorted({c for _, c, _ in lst}))}
        Me = np.zeros((len(rr), len(cc)), dtype=complex)
        for r, c, a in lst:
            Me[rr[r], cc[c]] = a
        if pe[e] > 1e-15:
            extra += pe[e] * shared(Me)
    He = bits(list(pe.values()))
    P = abs(M) ** 2 / norm
    return dict(S=shared(M), He=He, total=He + extra, pe=pe, records=read_off(M), own=min(bits(P.sum(1)), bits(P.sum(0))))


def roots(web, w):
    Wt, links = weight(w), web["R"] + web["C"]
    return lambda h, rel: float(np.sqrt(np.prod([Wt[rel(i, j)] for i, j in links])))


def exact_sectors(web, f):
    """Whole numbers only. f[link][value] is a pair (a, b) for a + b i, never nothing. Is every sector a full product of rank one?"""
    gm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    R, C, V, edge = web["R"], web["C"], web["V"], web["edge"]
    sect = {}
    for h in itertools.product(range(6), repeat=V - 1):
        h = (ONE,) + h
        rel = lambda i, j, h=h: MUL[h[i]][INV[h[j]]]
        amp = (1, 0)
        for l in R + C:
            amp = gm(amp, f[l][rel(*l)])
        e = tuple(rel(i, edge[0]) for i in edge[1:])
        sect.setdefault(e, {})[(tuple(rel(*l) for l in R), tuple(rel(*l) for l in C))] = amp
    ok = True
    for d in sect.values():
        rs, cs = sorted({r for r, _ in d}), sorted({c for _, c in d})
        ok &= len(d) == len(rs) * len(cs)
        r0, c0 = rs[0], cs[0]
        ok &= all(gm(d[(r, c)], d[(r0, c0)]) == gm(d[(r, c0)], d[(r0, c)]) for r in rs for c in cs)
    return len(sect), ok


def closed():
    rng = np.random.default_rng(SEED + 1)
    lines, ok = [], True
    for name, web in (("three on the edge", WEB), ("two on the edge", WEB2), ("one on the edge", WEB1)):
        links = web["R"] + web["C"]
        plain = roots(web, 0.3)
        a = closed_web(web, plain)
        sign = {}
        b = closed_web(web, lambda h, rel: plain(h, rel) * sign.setdefault(h, rng.choice((-1.0, 1.0))))
        f = {l: rng.normal(size=6) + 1j * rng.normal(size=6) for l in links}
        c = closed_web(web, lambda h, rel: complex(np.prod([f[l][rel(*l)] for l in links])))
        ok &= (abs(a["S"] - a["He"]) < 1e-9 and abs(b["He"] - a["He"]) < 1e-9 and b["S"] > b["He"] + 0.1
               and abs(b["S"] - b["total"]) < 1e-9 and abs(c["S"] - c["He"]) < 1e-9
               and abs(b["records"] - b["He"]) < 1e-9 and abs(a["records"] - a["He"]) < 1e-9)
        lines.append(f"{name}: edge {a['He']:.4f}. Positive roots {a['S']:.4f}. The same weights with signs at random {b['S']:.4f}, "
                     f"and the links read as they are have {b['records']:.4f} in common. "
                     f"Complex factors, one for each link: shared {c['S']:.4f}, edge {c['He']:.4f}")
    say("closed", ok, " | ".join(lines))
    say("closed, the sum over sectors", ok, "in every case what is shared is the doubt of the edge label plus the mean of what each sector adds")
    whole = {l: [(int(rng.integers(1, 4)) * int(rng.choice((-1, 1))), int(rng.integers(-3, 4))) for _ in range(6)] for l in WEB["R"] + WEB["C"]}
    n, good = exact_sectors(WEB, whole)
    say("closed, in whole numbers", good and n == 36,
        f"factors a + b i in whole numbers, one for each link value: each of the {n} sectors is a full product, and every rectangle through one entry closes exactly")


def joined(links):
    """Do these links hang together in one piece?"""
    left, seen = list(links), set(links[0])
    grown = True
    while grown:
        near = [l for l in left if seen & set(l)]
        grown = bool(near)
        for l in near:
            seen |= set(l)
            left.remove(l)
    return not left


def many():
    """Webs at random with 3 or 4 observers. Both sides hang together. Links may be doubled, or join two edge observers."""
    rng = np.random.default_rng(SEED + 8)
    n, tries, worst, over, own, kinds = 0, 0, [0.0, 0.0, 0.0], 0.0, 9.0, {"doubled": 0, "along the edge": 0}
    while n < 120:
        tries += 1
        V = int(rng.integers(3, 5))
        links = [tuple(int(v) for v in rng.choice(V, size=2, replace=False)) for _ in range(int(rng.integers(V - 1, V + 4)))]
        side = rng.random(len(links)) < 0.5
        R, C = [l for l, s in zip(links, side) if s], [l for l, s in zip(links, side) if not s]
        if not R or not C or not joined(R) or not joined(C):
            continue
        on = lambda part: {v for l in part for v in l}
        edge = tuple(sorted(on(R) & on(C)))
        if not edge or len(on(links)) < V:
            continue
        web = dict(R=R, C=C, V=V, edge=edge)
        f = [rng.normal(size=6) + 1j * rng.normal(size=6) for _ in links]
        a = closed_web(web, lambda h, rel: complex(np.prod([f[i][rel(*l)] for i, l in enumerate(R + C)])))
        g, u = [rng.random(6) + 0.05 for _ in links], {}
        b = closed_web(web, lambda h, rel: np.sqrt(np.prod([g[i][rel(*l)] for i, l in enumerate(R + C)]))
                       * u.setdefault(h, np.exp(2j * np.pi * rng.random())))
        worst = [max(worst[0], abs(a["S"] - a["He"])), max(worst[1], abs(b["S"] - b["total"])), max(worst[2], abs(b["records"] - b["He"]))]
        over, own = max(over, b["S"] - b["He"]), min(own, b["own"] - b["S"])
        kinds["doubled"] += len({tuple(sorted(l)) for l in links}) < len(links)
        kinds["along the edge"] += any(i in edge and j in edge for i, j in links)
        n += 1
    say("many", max(worst) < 1e-9 and over > 1 and own > -1e-9,
        f"{n} webs at random, {kinds['doubled']} with doubled links and {kinds['along the edge']} with links along the edge. One complex factor for each link: "
        f"shared and edge differ by at most {worst[0]:.0e}. Local weights with phases at random: the sum over sectors holds to {worst[1]:.0e}, "
        f"the records have the edge in common to {worst[2]:.0e}, and up to {over:.2f} bits more than the edge are shared, "
        "and never more than the doubt of one side's own records")


def noteweb():
    """The web and the weights of test 2 of check_edge.py, with one sign added."""
    lines, ok = [], True
    for w in (1.0, 0.3, 0.02):
        plain = roots(WEB, w)
        a = closed_web(WEB, plain)
        b = closed_web(WEB, lambda h, rel: plain(h, rel) * (-1) ** (X[rel(0, 1)] * X[rel(1, 4)]))
        c = closed_web(WEB, lambda h, rel: plain(h, rel) * (-1) ** ((rel(0, 1) == SWAP) * (rel(1, 4) == SWAP)))
        d = closed_web(WEB, lambda h, rel: plain(h, rel) * (-1) ** (X[rel(1, 2)] * X[rel(1, 4)]))
        ok &= (abs(a["S"] - a["He"]) < 1e-9 and b["S"] > b["He"] and c["S"] > c["He"] + 0.1 and abs(d["S"] - d["He"]) < 1e-9
               and all(abs(v["He"] - a["He"]) < 1e-9 and abs(v["records"] - a["He"]) < 1e-9 for v in (b, c, d)))
        lines.append(f"weight of motion {w:g}: edge {a['He']:.6f}, positive roots {a['S']:.6f}, a sign on the echoes of links 01 and 14: {b['S']:.6f} "
                     f"(more by {b['S'] - b['He']:.2e}), a sign that sees the turn itself: {c['S']:.6f}, a sign on links 12 and 14: {d['S']:.6f}")
    say("noteweb", ok, "; ".join(lines) + ". No weight changes, and the links read as they are have just the edge in common each time")
    plain, nat = roots(WEB, 0.005), float(np.log(2))
    a = closed_web(WEB, plain)
    b = closed_web(WEB, lambda h, rel: plain(h, rel) * (-1) ** (X[rel(0, 1)] * X[rel(1, 4)]))
    s0, s1 = abs(a["S"] - a["He"]) * nat, (b["S"] - b["He"]) * nat
    say("noteweb, the tolerance", s0 < 1e-11 and 1e-10 < s1 < 1e-9,
        f"at weight of motion 0.005 the web with the sign on echoes shares more than its edge by {s1:.1e} nats, and the plain web by {s0:.0e}. "
        "The published check passes whatever is under 1e-9 nats")


def most():
    """Equal weights in the web of test 2, and phases of a sixth turn between observer 0 (inside) and observer 4 (outside)."""
    a = closed_web(WEB, lambda h, rel: 1.0)
    c = closed_web(WEB, lambda h, rel: np.exp(2j * np.pi * rel(0, 1) * rel(4, 1) / 6))
    say("most", abs(a["S"] - a["He"]) < 1e-9 and abs(c["S"] - np.log2(216)) < 1e-9 and abs(c["records"] - c["He"]) < 1e-9,
        f"all weights alike: edge {a['He']:.6f}, all plus {a['S']:.6f}, with phases of a sixth turn {c['S']:.6f} = log2 216, all that the smaller side can hold. "
        f"The links read as they are have {c['records']:.6f} in common")


def purity():
    """A block with weights a(r) b(c) and phases u(r, c): GPT's section 3."""
    rng = np.random.default_rng(SEED + 7)
    worst, low, high, n = 0.0, 1.0, 1.0, 0
    for _ in range(60):
        nr, nc = int(rng.integers(2, 6)), int(rng.integers(2, 6))
        a, b = rng.random(nr) + 0.05, rng.random(nc) + 0.05
        a, b = a / a.sum(), b / b.sum()
        u = np.exp(1j * rng.random() * 2 * np.pi * rng.random((nr, nc)))
        M = np.sqrt(np.outer(a, b)) * u
        rho = M @ M.conj().T
        eps = 1 - float(np.trace(rho @ rho).real)
        mean = 0.0
        for r, s in itertools.product(range(nr), repeat=2):
            for c, d in itertools.product(range(nc), repeat=2):
                mean += a[r] * a[s] * b[c] * b[d] * abs(u[r, c] * u[s, d] - u[r, d] * u[s, c]) ** 2
        worst = max(worst, abs(eps - mean / 2))
        k, S = min(nr, nc), shared(M)
        h2 = bits([eps, 1 - eps])
        low = min(low, S + np.log2(1 - eps))
        high = min(high, h2 + eps * np.log2(k - 1) - S)
        n += 1
    say("purity", worst < 1e-12 and low > -1e-9 and high > -1e-9,
        f"in {n} blocks with weights and phases at random the identity holds to {worst:.0e}, and the extra entropy lies between the two limits each time")


def split():
    lines, ok = [], True
    for name, web in (("two on the edge", WEB2), ("three on the edge", WEB)):
        for w in (1.0, 0.3, 0.02):
            a = closed_web(web, roots(web, w))
            ke, ek, echo = {}, {}, {}
            for e, q in a["pe"].items():
                k1 = tuple(min(MUL[k][x] for k in K) for x in e)        # the set K e: speed and direction
                k2 = tuple(min(MUL[x][k] for k in K) for x in e)        # the set e K
                k3 = tuple(X[x] for x in e)                             # what an echo tells: at rest, or moving
                ke[k1] = ke.get(k1, 0) + q
                ek[k2] = ek.get(k2, 0) + q
                echo[k3] = echo.get(k3, 0) + q
            b = len(web["edge"])
            t1, t2, t3 = (b - 1 + bits(list(d.values())) for d in (ke, ek, echo))
            ok &= abs(t1 - a["He"]) < 1e-9 and t3 < a["He"] - 1e-7 and t2 > a["He"] - 1e-9
            lines.append(f"{name}, weight of motion {w:g}: edge {a['He']:.6f}, with the sets K e {t1:.6f}, with the sets e K {t2:.6f}, with bare speeds {t3:.6f}")
    say("split", ok, "; ".join(lines))


def apart():
    rng = np.random.default_rng(SEED + 2)
    a = closed_web(TORN, lambda h, rel: 1.0)
    f = {l: rng.normal(size=6) + 1j * rng.normal(size=6) for l in TORN["R"] + TORN["C"]}
    b = closed_web(TORN, lambda h, rel: complex(np.prod([f[l][rel(*l)] for l in TORN["R"] + TORN["C"]])))
    say("apart", a["S"] < 1e-9 and abs(a["He"] - LOG6) < 1e-9 and b["S"] < 1e-9 and b["He"] > 1,
        f"a region of two links that do not touch, with two observers on the edge. Equal weights: shared {a['S']:.6f}, edge label {a['He']:.6f}. "
        f"Complex factors, one for each link: shared {b['S']:.6f}, edge label {b['He']:.6f}")


def pieces():
    """Both sides in pieces, the whole web in one. The label t is what each piece of R can read of e by itself."""
    rng = np.random.default_rng(SEED + 9)
    webs = (("a ring of four", dict(R=[(0, 1), (2, 3)], C=[(1, 2), (3, 0)], V=4, edge=(0, 1, 2, 3)), [(0, 1), (2, 3)]),
            ("a ring of five", dict(R=[(0, 1), (1, 2), (3, 4)], C=[(2, 3), (4, 0)], V=5, edge=(0, 2, 3, 4)), [(0, 2), (3, 4)]))
    lines, ok = [], True
    for name, web, reads in webs:
        f = {l: rng.normal(size=6) + 1j * rng.normal(size=6) for l in web["R"] + web["C"]}
        pt = {}

        def amp(h, rel):
            z = complex(np.prod([f[l][rel(*l)] for l in web["R"] + web["C"]]))
            t = tuple(rel(*l) for l in reads)
            pt[t] = pt.get(t, 0.0) + abs(z) ** 2
            return z

        a = closed_web(web, amp)
        Ht = bits(np.array(list(pt.values())) / sum(pt.values()))
        ok &= a["S"] <= Ht + 1e-9 and Ht <= a["He"] + 1e-9 and a["S"] < a["He"] - 0.1
        lines.append(f"{name}: shared {a['S']:.4f}, what the pieces of R can read {Ht:.4f}, edge label {a['He']:.4f}")
    say("pieces", ok, "complex factors, one for each link. " + "; ".join(lines))


def extra():
    """Closed loops, one complex factor for each link, and further factors that read a record of R and the links of C."""
    rng = np.random.default_rng(SEED + 10)
    draw = lambda m: rng.normal(size=(m, 6)) + 1j * rng.normal(size=(m, 6))
    lines, ok = [], True
    cases = (("one that reads the echo of link 01", [((0, 1), X, 2, (1, 4))]),
             ("two that read the echoes of links 01 and 03", [((0, 1), X, 2, (1, 4)), ((0, 3), X, 2, (3, 4))]),
             ("one that reads the whole value of link 01", [((0, 1), list(range(6)), 6, (1, 4))]))
    for name, facs in cases:
        f = {l: rng.normal(size=6) + 1j * rng.normal(size=6) for l in WEB["R"] + WEB["C"]}
        T = [draw(m) for _, _, m, _ in facs]

        def amp(h, rel):
            z = complex(np.prod([f[l][rel(*l)] for l in WEB["R"] + WEB["C"]]))
            for (inside, key, _, outside), Q in zip(facs, T):
                z *= Q[key[rel(*inside)], rel(*outside)]
            return z

        a = closed_web(WEB, amp)
        room = sum(np.log2(m) for _, _, m, _ in facs)
        ok &= a["S"] > a["He"] + 1e-3 and a["S"] <= a["He"] + room + 1e-9 and abs(a["S"] - a["total"]) < 1e-9
        lines.append(f"{name}: edge {a['He']:.4f}, shared {a['S']:.4f}, limit {a['He'] + room:.4f}")
    say("extra", ok, "further factors in the web of test 2. " + "; ".join(lines))
    # What the limit does not say. One sign that reads whole values adds more than a bit, and a factor that is no sign moves the edge itself.
    same = shared(np.ones((6, 6)) - 2 * np.eye(6))
    amp = np.sqrt(np.array(weight(0.001)))                       # two links between the same two observers, closed: one value for both
    before = np.diag(amp * amp)
    after = before * np.array([[1000.0 if X[g] and X[h] else 1.0 for h in range(6)] for g in range(6)])
    s0, s1, e1 = shared(before), shared(after), bits(np.diag(after) ** 2 / (np.diag(after) ** 2).sum())
    say("extra, two cautions", 1 < same < LOG6 and s1 > s0 + 1.5 and abs(s1 - e1) < 1e-9,
        f"one sign that is minus where two links at one observer carry the same value, all 36 weights alike: {same:.6f} bits. "
        f"Two links between the same two observers, closed, weight of motion 0.001: {s0:.6f} bits. One positive factor that reads the two echoes and evens out "
        f"the weights: {s1:.6f} bits, and the edge label then holds {e1:.6f}")


def twolink():
    """Observer 0 is inside, observer 4 outside. Their relative value is link 01 after link 14: two links through edge observer 1."""
    lines, ok = [], True
    for t in (0.1, 0.5):
        a = closed_web(WEB, lambda h, rel: float(np.sqrt(1.0 if X[rel(0, 4)] == 0 else t)))
        ok &= a["S"] > a["He"] + 0.05 and a["records"] > a["He"] + 0.05
        lines.append(f"weight {t:g} where the two are in motion: shared {a['S']:.6f}, edge {a['He']:.6f}, the links read as they are have {a['records']:.6f} in common")
    say("twolink", ok, "all amplitudes positive, all links free, one factor on the echo between observer 0 and observer 4. " + "; ".join(lines))


# ---------------------------------------------------------------- open loops

def triangle(t):
    """GPT's triangle at the common observer: link a in R, links b and c in C, weighed by t where c b a closes."""
    M = np.array([[t if MUL[MUL[c][b]][a] == ONE else 1.0 for b in range(6) for c in range(6)] for a in range(6)])
    return M / np.linalg.norm(M)


def open_():
    lines, ok = [], True
    for t in (2.0, 10.0, 100.0):
        M = triangle(t)
        ev = np.sort(np.linalg.eigvalsh(M @ M.T))[::-1]
        want = [(t + 5) ** 2 / (6 * (t * t + 5))] + [(t - 1) ** 2 / (6 * (t * t + 5))] * 5
        total = shared(np.kron(M, chain_table(3, True)))
        one = shared(np.kron(M, chain_table(1, True)))
        ok &= np.allclose(ev, want) and abs(total - (shared(M) + 3)) < 1e-9 and total > LOG6 and shared(M) < LOG6
        lines.append(f"stiffness {t:g}: closes with chance {t * t / (t * t + 5):.6f}, the triangle alone shares {shared(M):.4f}, "
                     f"with one signed link on each tail {one:.4f}, with three {total:.4f}")
    say("open", ok, "; ".join(lines) + f". The published bound for one loop across the edge is log2 6 = {LOG6:.4f}")
    say("open, no loop across", abs(shared(chain_table(2, True)) - 2) < 1e-9,
        "with no loop across the edge the published bound is 0, and two signed links on each side share 2.0000 bits")


def note_open(beta, w):
    """Test 3 of check_edge.py. R: a (1 to 0), b (0 to 2), c (1 to 2). C: d (2 to 3), e (3 to 1). Loops c^-1 b a and e d c."""
    Wr, f, M = np.sqrt(weight(w)), np.exp(beta * np.array(CHI) / 2), np.zeros((216, 36))
    for a, b, c in itertools.product(range(6), repeat=3):
        inside = f[MUL[MUL[INV[c]][b]][a]] * Wr[a] * Wr[b] * Wr[c]
        for d, e in itertools.product(range(6), repeat=2):
            M[a * 36 + b * 6 + c, d * 6 + e] = inside * f[MUL[MUL[e][d]][c]] * Wr[d] * Wr[e]
    return M


def noteopen():
    rng = np.random.default_rng(SEED + 3)
    nat = float(np.log(2))
    xr = np.array([(X[a], X[b], X[c]) for a, b, c in itertools.product(range(6), repeat=3)])
    xc = np.array([(X[d], X[e]) for d, e in itertools.product(range(6), repeat=2)])
    forms = [np.array(q).reshape(3, 2) for q in itertools.product((0, 1), repeat=6)]
    signs = [(-1.0) ** (xr @ Q @ xc.T) for Q in forms]
    plain = [shared(note_open(beta, 0.3)) * nat for beta in (0.0, 1.0, 3.0, 12.0)]
    say("noteopen, as published", np.allclose(plain, [0.0, 0.803, 1.259, 1.267], atol=1e-3),
        "positive roots, weight of motion 0.3, stiffness 0, 1, 3, 12: " + ", ".join(f"{s:.3f}" for s in plain)
        + f" nats, under log 6 = {LOG6 * nat:.3f} nats. These are the published numbers")
    lines, ok = [], True
    for beta in (0.0, 1.0, 3.0, 12.0):
        M = note_open(beta, 0.3)
        rand = [shared(M * rng.choice((-1.0, 1.0), size=M.shape)) for _ in range(5)]
        best = max(range(64), key=lambda i: shared(M * signs[i]))
        M1 = note_open(beta, 1.0)
        best1 = max(range(64), key=lambda i: shared(M1 * signs[i]))
        s03, r03, s1, r1 = shared(M * signs[best]), rank(M * signs[best]), shared(M1 * signs[best1]), rank(M1 * signs[best1])
        ok &= min(rand) > LOG6 and (beta == 0.0 or (s1 > LOG6 and r03 > 6))
        lines.append(f"stiffness {beta:g}: signs at random {min(rand):.4f} to {max(rand):.4f}; the best of 64 signs on echoes: {s03:.4f} with rank {r03}; "
                     f"the same where motion costs nothing: {s1:.4f} with rank {r1}")
    say("noteopen, with signs", ok, "; ".join(lines) + f". The published limit is {LOG6:.4f} bits and rank 6. No weight changes")


def mended():
    rng = np.random.default_rng(SEED + 4)
    lines, ok = [], True
    f = {l: rng.normal(size=6) + 1j * rng.normal(size=6) for l in range(7)}
    F1, F2, F3 = (rng.normal(size=6) + 1j * rng.normal(size=6) for _ in range(3))
    # One loop across. R: links a (1 to 0), b (0 to 2), c (1 to 2). C: d (2 to 3), e (3 to 1). Loops c^-1 b a and e d c.
    M = np.zeros((216, 36), dtype=complex)
    for a, b, c in itertools.product(range(6), repeat=3):
        for d, e in itertools.product(range(6), repeat=2):
            M[a * 36 + b * 6 + c, d * 6 + e] = (F1[MUL[MUL[INV[c]][b]][a]] * F2[MUL[MUL[e][d]][c]]
                                               * f[0][a] * f[1][b] * f[2][c] * f[3][d] * f[4][e])
    s1 = shared(M)
    ok &= s1 <= LOG6 + 1e-9 and rank(M) <= 6
    lines.append(f"one loop across: {s1:.4f} bits, limit {LOG6:.4f}")
    # Two loops across. R: a, b. C: c, d, e. Loops (d c a) and (e c b): each has one piece in R.
    M = np.zeros((36, 216), dtype=complex)
    for a, b in itertools.product(range(6), repeat=2):
        for c, d, e in itertools.product(range(6), repeat=3):
            M[a * 6 + b, c * 36 + d * 6 + e] = (F1[MUL[MUL[d][c]][a]] * F2[MUL[MUL[e][c]][b]]
                                               * f[0][a] * f[1][b] * f[2][c] * f[3][d] * f[4][e])
    s2 = shared(M)
    ok &= s2 <= 2 * LOG6 + 1e-9
    lines.append(f"two loops across: {s2:.4f} bits, limit {2 * LOG6:.4f}")
    # One loop that crosses four times: a (R), c (C), b (R), d (C), value d b c a. It has two pieces in R.
    M = np.zeros((36, 36), dtype=complex)
    for a, b in itertools.product(range(6), repeat=2):
        for c, d in itertools.product(range(6), repeat=2):
            M[a * 6 + b, c * 6 + d] = F3[MUL[MUL[MUL[d][b]][c]][a]] * f[0][a] * f[1][b] * f[2][c] * f[3][d]
    s3 = shared(M)
    ok &= s3 <= 2 * LOG6 + 1e-9
    lines.append(f"one loop that crosses four times, so with two pieces: {s3:.4f} bits, limit {2 * LOG6:.4f}")
    say("mended", ok, "complex factors, one for each link and each loop. " + "; ".join(lines))
    own = []
    for beta in (1.0, 3.0, 12.0):                                # the published note's own weight for a loop, exp(beta chi)
        fl = np.exp(beta * np.array(CHI) / 2)
        M = np.array([[fl[MUL[MUL[MUL[d][b]][c]][a]] for c in range(6) for d in range(6)] for a in range(6) for b in range(6)])
        joined = np.kron(M, np.ones((6, 6)))                     # one free link more on each side, to join its two pieces
        own.append((beta, shared(M), rank(M), abs(shared(joined) - shared(M)) < 1e-9 and rank(joined) == rank(M)))
    say("mended, pieces and not loops", own[1][1] > LOG6 and own[2][1] > LOG6 and all(s <= 2 * LOG6 and j for _, s, _, j in own),
        "one loop that crosses four times, all amplitudes positive, the published weight for a loop: "
        + ", ".join(f"stiffness {b:g}: {s:.6f} bits, rank {r}" for b, s, r, _ in own)
        + f". One loop would allow {LOG6:.6f}, two pieces allow {2 * LOG6:.6f}. A free link on each side that joins its two pieces changes neither number")


def start():
    """R: p (u to m), q (m to v). C: c1 (v to u), c2 (v to w), c3 (w to u). Two loops run through p and q. The piece of R has 6 values."""
    rng = np.random.default_rng(SEED + 5)
    orbit = {}
    for g in range(6):                                           # classes under the turns of the observer where the loop starts
        orbit[g] = min(MUL[MUL[k][g]][INV[k]] for k in K)
    klass = {g: min(MUL[MUL[k][g]][INV[k]] for k in range(6)) for g in range(6)}
    cols = list(itertools.product(range(6), repeat=3))
    rowsl = list(itertools.product(range(6), repeat=2))

    def table(F1, F2, base):
        M = np.zeros((36, 216), dtype=complex)
        for i, (p, q) in enumerate(rowsl):
            for j, (c1, c2, c3) in enumerate(cols):
                if base == "m":                                  # started inside the piece of R
                    v1, v2 = MUL[MUL[p][c1]][q], MUL[MUL[MUL[p][c3]][c2]][q]
                else:                                            # started at u, where the loop goes from C to R
                    v1, v2 = MUL[MUL[c1][q]][p], MUL[MUL[MUL[c3][c2]][q]][p]
                M[i, j] = F1[v1] * F2[v2]
        return M

    out, ok = [], True
    for name, key in (("factors that are alike on like loops", klass), ("factors that only the turns leave alone", orbit), ("any factors", None)):
        if key is None:
            F1, F2 = (rng.normal(size=6) + 1j * rng.normal(size=6) for _ in range(2))
        else:
            v1 = {k: rng.normal() + 1j * rng.normal() for k in set(key.values())}
            v2 = {k: rng.normal() + 1j * rng.normal() for k in set(key.values())}
            F1, F2 = [v1[key[g]] for g in range(6)], [v2[key[g]] for g in range(6)]
        Mm, Mu = table(F1, F2, "m"), table(F1, F2, "u")
        out.append((name, rank(Mm), shared(Mm), rank(Mu), shared(Mu)))
        ok &= rank(Mu) <= 6 and shared(Mm) <= 2 * LOG6 + 1e-9
    Fa, Fb = (rng.normal(size=6) + 1j * rng.normal(size=6) for _ in range(2))
    against = np.array([[Fa[MUL[c1][MUL[q][p]]] * Fb[MUL[MUL[INV[p]][INV[q]]][MUL[c3][c2]]] for c1, c2, c3 in cols] for p, q in rowsl])
    ok &= rank(against) <= 6
    ok &= out[0][1] <= 6 and out[1][1] > 6 and out[2][1] > 6 and len(set(orbit.values())) == 4 and len(set(klass.values())) == 3
    say("start", ok, "; ".join(f"{n}: started inside the piece rank {a} and {b:.4f} bits, started at a crossing rank {c} and {d:.4f} bits" for n, a, b, c, d in out)
        + f". The piece of R takes 6 values, so counted once it allows rank 6 and {LOG6:.4f} bits. Counted loop by loop it allows rank 36 and {2 * LOG6:.4f}. "
        f"Two loops that go through it in opposite directions, with any factors, started at a crossing: rank {rank(against)}")


def count():
    rng = np.random.default_rng(SEED + 6)
    lines, ok = [], True
    sets = (("the swaps (0 1) and (1 2)", [NUM[(1, 0, 2)], NUM[(0, 2, 1)]]), ("the four values in motion", [g for g in range(6) if g not in K]))
    for name, vals in sets:
        # R: two links a, b in a row (one piece, value b a). C: two links c, d. One loop across, value d c b a.
        pairs = list(itertools.product(vals, repeat=2))
        pieces = len({MUL[b][a] for a, b in pairs})
        shut = np.array([[1.0 if MUL[MUL[MUL[d][c]][b]][a] == ONE else 0.0 for c, d in pairs] for a, b in pairs])
        F = rng.normal(size=6) + 1j * rng.normal(size=6)
        free = np.array([[F[MUL[MUL[MUL[d][c]][b]][a]] for c, d in pairs] for a, b in pairs])
        s, s2, n = shared(shut), shared(free), len(vals)
        ok &= s > np.log2(n) + 1e-6 and s <= np.log2(pieces) + 1e-9 and s2 <= np.log2(pieces) + 1e-9
        lines.append(f"{name}: {n} values for a link, {pieces} for a piece of two links. One loop across that closes: {s:.6f} bits, above log2 {n} = {np.log2(n):.4f} "
                     f"and within log2 {pieces} = {np.log2(pieces):.4f}. With a complex factor: {s2:.4f}")
    say("count", ok, "; ".join(lines))


# ---------------------------------------------------------------- two edges

def part_entropy(psi, sites, A):
    """psi: amplitudes over bit strings of the given number of sites. Entropy of the sites in A."""
    T = np.asarray(psi, dtype=complex).reshape([2] * sites)
    rest = [i for i in range(sites) if i not in A]
    if not A or not rest:
        return 0.0
    return shared(np.transpose(T, list(A) + rest).reshape(2 ** len(A), 2 ** len(rest)))


def ring():
    def study(psi, sites):
        S = {A: part_entropy(psi, sites, A) for n in range(sites + 1) for A in itertools.combinations(range(sites), n)}
        sh = lambda A, B: S[tuple(sorted(A))] + S[tuple(sorted(B))] - S[tuple(sorted(set(A) | set(B)))]
        worst = 0.0
        for lab in itertools.product(range(4), repeat=sites):     # every site goes to A, B, C or to none
            A, B, Cc = ([i for i in range(sites) if lab[i] == k] for k in (0, 1, 2))
            worst = max(worst, abs(sh(A, B + Cc) - sh(A, B) - sh(A, Cc)))
        return S, sh, worst
    # Four observers in a ring, links with two values, all loops closed, equal weights: the four links are the places.
    psi = np.array([1.0 if sum(s) % 2 == 0 else 0.0 for s in itertools.product((0, 1), repeat=4)])
    S, sh, worst = study(psi / np.linalg.norm(psi), 4)
    say("ring, the closed web", abs(sh([1], [2, 3]) - 1) < 1e-9 and abs(sh([1], [2]) + sh([1], [3]) - 2) < 1e-9 and worst > 0.9,
        f"four links in a ring with two values each, all plus: one link shares {sh([1], [2, 3]):.4f} bits with two others together, "
        f"and {sh([1], [2]):.4f} + {sh([1], [3]):.4f} with each of them. Sharing does not add (worst miss {worst:.4f})")
    # Two signed links on each side of one observer, each link one place: x1, x2 in R and y1, y2 in C.
    psi = np.array([(-1.0) ** (s[0] * s[2] + s[1] * s[3]) for s in itertools.product((0, 1), repeat=4)]) / 4
    S, sh, worst = study(psi, 4)
    cut = sum(sh([a], [b]) / 2 for a in (0, 1) for b in (2, 3))
    say("ring, the signed chains", worst < 1e-9 and abs(cut - 2) < 1e-9 and abs(S[(0, 1)] - 2) < 1e-9,
        f"two signed links on each side of one observer, each link one place: sharing adds (worst miss {worst:.1e}), "
        f"and the count over the cut is {cut:.4f} bits, where the web has one observer on its edge")


PARTS = {"small": small, "chains": chains, "turns": turns, "relay": relay, "closed": closed, "many": many, "noteweb": noteweb, "most": most, "purity": purity,
         "split": split, "apart": apart, "pieces": pieces, "extra": extra, "twolink": twolink, "open": open_, "noteopen": noteopen, "mended": mended,
         "start": start, "count": count, "ring": ring}

if __name__ == "__main__":
    names = sys.argv[1:] or list(PARTS)
    for n in names:
        PARTS[n]()
    print("all parts passed:", ", ".join(names))
