"""Which balls should be compared?  python check_two_rulers.py

Send light out, let it come back, and draw a ball, for example everything whose echo is back within the time 2 l. How large is the edge of a
small ball, and how does that depend on what small loops leave, the table K? The statements are proved in formal/InsideKernel/Balls.lean.
Here they are held against numbers that were found in another way. Needs numpy.

Part 1 takes tables K at random and adds up the edge and the room over all directions, to first order in K.
Part 2 holds the ladder of small loops, and what it adds up to, against worlds that can be worked out exactly.
Part 3 asks whether the way a ball was drawn matters.
Part 4 charges each ball a price for its room, and asks at which price nothing depends on the drawing, and at which an account can be kept.
Part 5 starts from steps alone: how they differ from place to place, at random. Everything else has to follow."""
import numpy as np

rng = np.random.default_rng(20261216)
G = np.diag([-1.0, 1, 1, 1])


def loops():
    """A table of what small loops leave, with its symmetries: K[a,b,c,d], a loop with the sides a and b turns d towards c."""
    K = rng.normal(size=(4,) * 4)
    K = K - K.transpose(1, 0, 2, 3); K = K - K.transpose(0, 1, 3, 2); K = K + K.transpose(2, 3, 0, 1)
    return K - (K + K.transpose(0, 2, 3, 1) + K.transpose(0, 3, 1, 2)) / 3


def traces(K):
    """Ricci's table, the one number, and Einstein's table."""
    ric = np.einsum("abcd,ac->bd", K, G); s = np.einsum("bd,bd->", ric, G)      # G is its own inverse
    return ric, s, ric - s * G / 2


def frame(v):
    """The own directions of someone who moves with the velocity v: first the motion, then three directions at rest with it."""
    v = np.asarray(v, float); g = 1 / np.sqrt(1 - v @ v); n = v / (np.sqrt(v @ v) or 1)
    L = np.eye(4); L[0, 0] = g; L[0, 1:] = L[1:, 0] = g * v; L[1:, 1:] += (g - 1) * np.outer(n, n)
    return L


# every direction: Gauss points in height, equal steps round. Exact for what is needed here
h, w = np.polynomial.legendre.leggauss(8); turn = np.arange(16) * 2 * np.pi / 16
N = np.array([[np.sqrt(1 - z * z) * np.cos(p), np.sqrt(1 - z * z) * np.sin(p), z] for z in h for p in turn]); W = np.repeat(w, 16) * 2 * np.pi / 16


def ball(K, v, helpers=False):
    """Edge and room of a ball for l = 1, to first order in K, as the mover sees it: (change of edge, change of room).
    Drawn by one long echo, or by helpers along the rays, who send short echoes to one another."""
    L = frame(v); k = np.einsum("abcd,ai,bj,ck,dl->ijkl", K, L, L, L, L)
    tide = np.einsum("ni,nj,ij->n", N, N, k[1:, 0, 1:, 0]) * (not helpers)        # rungs between two moments of one's own clock
    bend = np.einsum("ni,nj,kikj->n", N, N, k[1:, 1:, 1:, 1:])                    # rungs between neighbouring rays
    return W @ (tide / 3 - bend / 6), W @ (tide / 6 - bend / 30)


print("1. Tables at random, movers at random")
worst = [0, 0, 0]
for _ in range(300):
    K = loops(); ric, s, ein = traces(K); v = rng.normal(size=3); v *= rng.uniform(0, .9) / np.sqrt(v @ v); u = frame(v)[:, 0]
    edge, room = ball(K, v); rest, _ = ball(K, (0, 0, 0)); same_room = edge - 2 * room        # an edge grows by 2 for each unit of room, if l = 1
    worst = [max(a, abs(b)) for a, b in zip(worst, (edge + 2 * np.pi / 9 * s, edge - rest, same_room + 4 * np.pi / 15 * u @ ein @ u))]
print("   same echo time: the edge changes by -2 pi/9 times one number, off by at most %.0e. The same for every mover: off by %.0e" % tuple(worst[:2]))
print("   same room     : by -4 pi/15 times Einstein's table, as the mover sees it: off by at most %.0e" % worst[2])
assert max(worst) < 1e-10

print("2. Worlds that can be worked out exactly, with l = 0.01")
l = .01; flat = 4 * np.pi * l ** 2
closed = 4 * np.pi * np.sin(l) ** 2                                              # a round space of radius 1 that stands still: the number is 6
steady = 4 * np.pi * np.tanh(l) ** 2                                             # steady stretching at the rate 1: the number is 12
print("   ladder between two rays, round and still       : gap changed by %.5f l^3, foretold %.5f" % ((np.sin(l) - l) / l ** 3, -1 / 6))
print("   ladder between two moments, steady stretching  : light gets %.5f l^3 further, foretold %.5f" % ((np.arcsin(np.tanh(l)) - l) / l ** 3, -1 / 6))
for name, exact, s in (("round and still", closed, 6), ("steady stretching", steady, 12)):
    print("   same echo time, %-18s: edge changed by %.5f l^4, foretold %.5f" % (name, (exact - flat) / l ** 4, -2 * np.pi / 9 * s))
    assert abs((exact - flat) / l ** 4 + 2 * np.pi / 9 * s) < 1e-2
room = np.pi * (2 * l - np.sin(2 * l)); r = (3 * room / (4 * np.pi)) ** (1 / 3)   # the ball with as much room where loops leave nothing
print("   same room,      %-18s: edge changed by %.5f l^4, foretold %.5f" % ("round and still", (closed - 4 * np.pi * r ** 2) / l ** 4, -4 * np.pi / 15 * 3))
assert abs((closed - 4 * np.pi * r ** 2) / l ** 4 + 4 * np.pi / 15 * 3) < 1e-2

print("3. Does it matter how a ball was drawn? Push its edge in and out a little, at random, and compare at the same room")
pull, pairs = rng.normal(size=3), rng.normal(size=(3, 3)); pairs = pairs + pairs.T
def bump(q): q = q / np.linalg.norm(q, axis=1)[:, None]; return q @ pull + np.einsum("ni,nj,ij->n", q, q, pairs)
t1 = np.cross(N, [0, 0, 1.]); t1 /= np.linalg.norm(t1, axis=1)[:, None]; t2 = np.cross(N, t1); d = 1e-5
slope2 = ((bump(N + d * t1) - bump(N - d * t1)) / (2 * d)) ** 2 + ((bump(N + d * t2) - bump(N - d * t2)) / (2 * d)) ** 2
off = []
for e in (1e-2, 1e-3):
    R = 1 + e * bump(N); V = W @ R ** 3 / 3; A = W @ (R * np.sqrt(R ** 2 + e ** 2 * slope2)); off.append(A - 4 * np.pi * (3 * V / (4 * np.pi)) ** (2 / 3))
    print("   bumps of size %-5g change the edge by %.1e" % (e, off[-1]))
assert 80 < off[0] / off[1] < 120
print("   Ten times smaller bumps count a hundred times less. To first order the drawing does not matter")

print("4. Charge each ball c for each unit of its room")
H, acc = 2 / 3, -2 / 9                                                           # a world that stretches as time^(2/3): rate, and second rate, at time 1
ric00, ricp = -3 * acc, acc + 2 * H ** 2; s = 6 * (acc + H ** 2)                 # its two tables: along one's own time, and across
for c in (0, 1, 2, 3, 4):
    row, pres = 3 * c * ric00 + (5 - c) * s, 3 * c * ricp - (5 - c) * s           # what the priced table says is inside, and how it presses
    leak = -2 * row + 3 * H * (row + pres)                                       # everything in this world falls off as time^-2
    print("   c = %d: a different drawing counts %+d, and in this world %+6.2f leaks away in each unit of time" % (c, 2 - c, leak))
    assert (abs(leak) < 1e-12) == (c == 2)
print("   Both are nothing at the same price, c = 2, and that says: compare balls with the same room. Then the table is Einstein's")
P = G / 2; P[0, 0] += 1; GP, GG = np.multiply.outer(G, P), np.multiply.outer(G, G)  # a cloud of dust at rest, which holds 1: Ricci's table, and from it K
dust = (GP.transpose(0, 2, 1, 3) - GP.transpose(0, 2, 3, 1) - GP.transpose(2, 0, 1, 3) + GP.transpose(2, 0, 3, 1)) / 2 - (GG.transpose(0, 2, 1, 3) - GG.transpose(0, 2, 3, 1)) / 6
assert np.allclose(traces(dust)[0], P) and np.allclose(traces(dust)[2], np.diag([1, 0, 0, 0]))
pay = lambda c, v=0, **q: (lambda e, r: (c * r - e) * 15 / (4 * np.pi))(*ball(dust, (v, 0, 0), **q))      # how much smaller the edge is, if the same room gives 1
print("   In a cloud of dust, for someone at rest in it, a ball costs this much edge (same room = 1):")
for c in (0, 1, 2, 3, 4):
    print("   c = %d: drawn by one long echo %.4f, by helpers with short echoes %.4f" % (c, pay(c), pay(c, helpers=True)))
    assert abs(pay(c) - (10 + c) / 12) < 1e-12 and abs(pay(c, helpers=True) - (20 - 4 * c) / 12) < 1e-12
print("   And for someone who moves through it:")
for v in (0, .3, .6, .9):
    print("   at %.1f of light's speed: same echo time %.4f, same room %.4f, found inside %.4f" % (v, pay(0, v), pay(2, v), 1 / (1 - v * v)))
    assert abs(pay(0, v) - 5 / 6) < 1e-12 and abs(pay(2, v) - 1 / (1 - v * v)) < 1e-12 and abs(pay(2, v, helpers=True) - pay(2, v)) < 1e-12

print("5. From steps alone")
from itertools import product
R4 = range(4); sg = np.diag(G)


def turns(h, up):
    """h[a][c]: by how much a step in the direction a is more than a plain one, told along c. up(f, a): the same, one step further along a.
    The one way to carry directions that keeps every interval and leaves no gap."""
    q = {(a, b, c): h[a][c] + up(h[b][c], a) - up(h[a][c], b) - h[b][c] for a, b, c in product(R4, repeat=3)}
    return {(a, c, b): -(q[a, b, c] - q[a, c, b] + q[c, b, a]) / 2 for a, b, c in product(R4, repeat=3)}


def faces(u, up):
    """What small loops leave."""
    return {(a, b, c, d): u[a, c, d] + up(u[b, c, d], a) - up(u[a, c, d], b) - u[b, c, d] for a, b, c, d in product(R4, repeat=4)}


up = lambda f, a: np.roll(f, -1, axis=a)
h = [[rng.normal(size=(5,) * 4) for _ in R4] for _ in R4]; u = turns(h, up); K = faces(u, up)
gap = max(abs(h[a][c] + up(h[b][c], a) + u[a, c, b] - up(h[a][c], b) - u[b, c, a] - h[b][c]).max() for a, b, c in product(R4, repeat=3))
alike = max(abs(K[a, b, c, d] - K[c, d, a, b]).max() for a, b, c, d in product(R4, repeat=4))
ric = {(b, d): sum(sg[a] * K[a, b, a, d] for a in R4) for b, d in product(R4, repeat=2)}; one = sum(sg[b] * ric[b, b] for b in R4)
ein = {(b, d): ric[b, d] - one / 2 * G[b, d] for b, d in ric}
leak = max(abs(sum(sg[a] * (up(ein[a, d], a) - ein[a, d]) for a in R4)).max() for d in R4); size = max(abs(v).max() for v in ein.values())
print("   steps at random at 625 places: no small loop leaves a gap (%.0e), the two pairs are alike (%.0e)," % (gap, alike))
print("   and what goes into a small box comes out (%.0e, where the table is as large as %.0f)" % (leak, size))
assert max(gap, alike, leak) < 1e-11
at = np.indices((6,) * 4).astype(float)
Q = rng.normal(size=(4,) * 4); Q = Q + Q.transpose(0, 1, 3, 2); H = Q + Q.transpose(1, 0, 2, 3)          # steps that bend, at random
K = faces(turns([[.5 * np.einsum("ij,i...,j...->...", Q[a, c], at, at) for c in R4] for a in R4], up), up)
book = lambda a, b, c, d: (H[a, d, b, c] + H[b, c, a, d] - H[b, d, a, c] - H[a, c, b, d]) / 2
miss = max(abs(K[k][1, 1, 1, 1] - book(*k)) for k in K); print("   against the textbook's formula for a slightly bent space: off by at most %.0e" % miss); assert miss < 1e-11
y = at - 2; r2 = (y[1:] ** 2).sum(0); zero = np.zeros((6,) * 4)
K = faces(turns([[-(r2 * (a == c) - y[a] * y[c]) / 6 if a and c else zero for c in R4] for a in R4], up), up)
print("   steps as they are near one place of a round space: neighbours draw together by %.3f, foretold 1" % K[1, 2, 1, 2][2, 2, 2, 2]); assert abs(K[1, 2, 1, 2][2, 2, 2, 2] - 1) < 1e-9
