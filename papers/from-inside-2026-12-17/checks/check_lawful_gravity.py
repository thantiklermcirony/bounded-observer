"""A lawful world of finite rooms, told only by what round trips leave (traces of 2x2 and 3x3 tables).

It does not use the Lean file. It builds the ways from the steps, walks small loops, lets two alike travellers tell the
interval, works out Einstein's table from that, and asks how far it is from the one that the steps were made for.
Needs numpy only."""
import itertools, math
import numpy as np

sg = np.array([-1.0, 1, 1, 1]); g = np.diag(sg); R = range(4)
P = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]

def pair(W1, W2, W12):                      # what two alike travellers leave, from three round trips
    return (-(W1 * W2 - W12) / 2).real

def told(c, X):                             # direction c held against the way X
    return pair(np.trace(P[c]), np.trace(X), np.trace(P[c] @ X))

def expm2(M):                               # 2x2 without trace
    m = np.sqrt(-np.linalg.det(M) + 0j)
    return np.eye(2) * np.cosh(m) + M * (np.sinh(m) / m if abs(m) > 1e-12 else 1)

def nx(x, a):
    y = list(x); y[a] += 1; return tuple(y)

def turns(h):
    def q(x, a, b, c): return h(x)[a][c] + h(nx(x, a))[b][c] - h(nx(x, b))[a][c] - h(x)[b][c]
    def u(x, a):
        return np.array([[-(q(x, a, d, c) - q(x, a, c, d) + q(x, c, d, a)) / 2 for d in R] for c in R])
    return u

def little(u):
    s = [P[1], P[2], P[3]]
    return (u[1, 0] * s[0] + u[2, 0] * s[1] + u[3, 0] * s[2]) / 2 + 0.5j * (u[1, 2] * s[2] + u[2, 3] * s[0] - u[1, 3] * s[1])

def leaves(h, x, e):                        # walk every small loop at x; e says how far from rest
    u = turns(h)
    def back(x, a): return expm2(e * little(u(x, a)))      # over the link from x + a back to x
    K = np.zeros((4, 4, 4, 4))
    for a, b in itertools.product(R, R):
        loop = back(x, a) @ back(nx(x, a), b) @ np.linalg.inv(back(nx(x, b), a)) @ np.linalg.inv(back(x, b))
        for c, d in itertools.product(R, R):
            K[a, b, c, d] = (told(c, loop @ P[d] @ loop.conj().T) - g[c, d]) / e
    return K

def ein(K):
    ric = np.einsum('a,abad->bd', sg, K); return ric - np.einsum('b,bb->', sg, ric) / 2 * g

print('1. Matter at rest, spread evenly. Einstein\'s table should be 12 at rest and nothing else.')
deep = lambda x: -(x[1] ** 2 + x[2] ** 2 + x[3] ** 2) * np.eye(4)
want = np.diag([12.0, 0, 0, 0])
for e in (1e-2, 1e-3, 1e-4):
    print(f'   distance from rest {e:g}: largest miss {abs(ein(leaves(deep, (0, 1, 0, 2), e)) - want).max():.2g}')

print('2. Any steps at all: what goes into a small box comes out.')
rng = np.random.default_rng(1); store = {}
def wild(x):
    if x not in store: store[x] = rng.normal(size=(4, 4))
    return store[x]
x0 = (3, 1, 4, 1)
for e in (1e-3, 1e-4, 1e-5):
    E0 = ein(leaves(wild, x0, e)); E = [ein(leaves(wild, nx(x0, a), e)) for a in R]
    spill = [sum(sg[a] * (E[a][a, d] - E0[a, d]) for a in R) for d in R]
    print(f'   distance from rest {e:g}: largest entry {abs(E0).max():.2f}, largest spill {max(map(abs, spill)):.2g}, '
          f'largest skew part {abs(E0 - E0.T).max():.2g}')

print('3. Something is done in a ball, and everything is read from round trips. A room for 60, five things whose edges have room for 1, 4, 10, 15, 30.')
ways = np.array([1, 4, 10, 15, 30]); N = ways.sum(); start = np.concatenate([[0], np.cumsum(ways)])
out = [np.eye(N)[start[i]:start[i + 1]] for i in range(5)]
def ball(b):                                # chance of each thing after b, clock reading, doubt the edge has room for
    p = np.array([np.trace(b.conj().T @ o.T @ o @ b).real for o in out]) / np.trace(b.conj().T @ b).real
    return p, -(p * np.log(ways / N)).sum(), (p * np.log(ways)).sum()
worst_sum = worst_full = 0
for _ in range(300):
    b = np.eye(N) * rng.uniform(0, 3) + rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    b = b * np.exp(rng.normal(size=(N, 1)) * 3)
    p, reads, doubt = ball(b)
    worst_sum = max(worst_sum, abs(reads + doubt - math.log(N)))
    worst_full = max(worst_full, -(p * np.log(p)).sum() + doubt - math.log(N))
print(f'   300 wild things done: reading + doubt misses log 60 by at most {worst_sum:.1g}; inside + edge exceeds the empty ball by at most {worst_full:.2g}')

print('4. The same little step away from rest for loops and for content. Ball of one width, rate 1. How well do the two rulers agree?')
eta = 1.0; x1 = (0, 1, 0, 2)
movers = [np.array(u, float) for u in ([1, 0, 0, 0], [1.25, .75, 0, 0], [3, 2, 2, 0])]
for e in (1e-1, 1e-2, 1e-3):
    row = []
    for u in movers:
        edge = -(4 * math.pi / 15) * u @ want @ u                       # how the edge by echoes changes, at the same room
        s = 9 / 4 * eta * edge / math.log(2)                            # what is done in the ball: two of three states made stronger
        r = math.exp(2 * e * s); doubt = math.log(2) * 2 * r / (1 + 2 * r)
        row.append((doubt - math.log(2) * 2 / 3) / e / (eta * edge))
    print(f'   distance from rest {e:g}: edge by room / edge by echoes = ' + ', '.join(f'{q:.4f}' for q in row) + '   (at rest, at 0.6 and at 0.94 of light speed)')
print('   Fast movers need to be nearer to rest: no one distance will do for all. That is why each mover is taken alone.')

print('5. Ten who move tell a table, also if what they see errs.')
ten = np.array([[1, 0, 0, 0]] + [[1.25, *(s * 0.75 * np.eye(3)[i])] for i in range(3) for s in (1, -1)] + [[3, 2, 2, 0], [3, 2, 0, 2], [3, 0, 2, 2]])
idx = [(i, j) for i in R for j in R if i <= j]
M = np.array([[v[i] * v[j] * (1 if i == j else 2) for i, j in idx] for v in ten])
print(f'   worst entry for errors of one unit: {abs(np.linalg.inv(M)).sum(1).max():.3f} (the theorem allows 8)')