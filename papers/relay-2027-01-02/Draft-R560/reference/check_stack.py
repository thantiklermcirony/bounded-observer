"""Checks for PAST_THE_NEXT_BLOCK.md. numpy only, under a minute. The runs with free doors are in stack_holds_it.py.

Section 4 holds for dear rings. Then the doors commute, each record has one angle for each door, and every pair of records has a price V that hangs on the difference of their angles. Told walk by walk,
V has one share for each tally of steps out and back. Many records spread evenly exactly if no share is below nought (even_spread_is_best in StackOfBlocks.lean). With q records a walk folds the room if
q times its share is below -1."""
import itertools
import math

import numpy as np

import hold_the_room as H
import spin_holds_it as S
import stack_holds_it as K
from other_doors import doors
from spin_holds_it import tables

good = bad = 0
rng = np.random.default_rng(25)


def check(what, ok):
    global good, bad
    good, bad = good + bool(ok), bad + (not ok)
    print('   ' + ('PASS ' if ok else 'FAIL ') + what)


def dag(a):
    return np.conj(np.swapaxes(a, -1, -2))


def layer(th, D, r, m):
    """one layer for a wave with angles th: B keeps the hand, C changes it. Blocks A and B, and the spin of one hand at each"""
    G = tables(D)
    s, e = G.shape[1], np.exp(1j * th)
    M, K, p = np.einsum('...i,iab->...ab', e, G), np.einsum('...i,iab->...ab', e, dag(G)), e.sum(-1)[..., None, None] / D * np.eye(s)
    B = np.zeros(th.shape[:-1] + (2 * s, 2 * s), complex)
    C = np.zeros_like(B)
    B[..., range(2 * s), range(2 * s)] = 1 + r - m
    B[..., :s, s:], B[..., s:, :s] = -r * p, -r * p.conj()
    C[..., :s, s:], C[..., s:, :s] = M, -dag(K)
    return B, C


def count(th, D, r, m, L, sort='whole'):
    B, C = layer(th, D, r, m)
    n = B.shape[-1]
    Bi, E = np.linalg.inv(B), np.concatenate([np.broadcast_to(np.eye(n), B.shape), -C], -1)
    T = dag(E) @ Bi @ E
    T[..., n:, n:] += B
    w, V = np.linalg.eigh(T)
    x, g, out = L * np.log(w), np.repeat([1., -1.], n), 0.
    if sort != 'ring':
        out = out + np.log(abs(np.linalg.det((np.eye(2 * n) - g[:, None] * ((V * np.tanh(x / 2)[..., None, :]) @ dag(V))) / 2)))
    if sort != 'ends':
        out = out + L * np.log(abs(np.linalg.det(B))) + np.logaddexp(0, x).sum(-1)
    return out


print('1. Leaving out the middle')
th = rng.uniform(0, 2 * np.pi, 5)
B, C = layer(th, 5, 5., .5)
L, n = 6, 4
up = np.eye(L, k=-1)
one = np.eye(L)
W = np.block([[np.kron(one, B) - np.kron(up, np.eye(n)), np.kron(one, C)], [-np.kron(one, dag(C)), np.kron(one, B) - np.kron(up.T, np.eye(n))]])
# at the first layer one hand is light, at the last the other. What goes out of a hand sits at the other end than what comes in, so rows and columns are kept apart
first, last = list(range(n)), [L * n + (L - 1) * n + a for a in range(n)]
rows, cols = first + last, [L * n + a for a in range(n)] + [(L - 1) * n + a for a in range(n)]
mr, mc = [a for a in range(2 * L * n) if a not in rows], [a for a in range(2 * L * n) if a not in cols]


def leave_out(W):
    return W[np.ix_(rows, cols)] - W[np.ix_(rows, mc)] @ np.linalg.solve(W[np.ix_(mr, mc)], W[np.ix_(mr, cols)])


far = leave_out(W)
a, b = np.linalg.slogdet(W)[1], np.linalg.slogdet(W[np.ix_(mr, mc)])[1] + np.linalg.slogdet(far)[1]
print(f'   the whole counts e^{a:.10f}, the middle times what is left e^{b:.10f}, by the formula with T e^{count(th, 5, 5., .5, L):.10f}')
check('the whole is the middle times what is left at the two ends, and so is the formula', abs(a - b) < 1e-9 and abs(a - count(th, 5, 5., .5, L)) < 1e-9)
ring = W.copy()
ring[np.ix_(range(n), range((L - 1) * n, L * n))] += np.eye(n)
ring[np.ix_(range(2 * L * n - n, 2 * L * n), range(L * n, (L + 1) * n))] += np.eye(n)
c = np.linalg.slogdet(ring)[1] + count(th, 5, 5., .5, L, 'ends')
check('the middle may also be told as the same stack closed to a ring, with one sign turned at the cut', abs(a - c) < 1e-9)
# what is left then, (1 + g e) / 2, as steps through one door: a grid of waves, turned into steps
N = 64
x = 2 * np.pi * np.arange(N) / N
grid = np.stack([x, 0 * x, 0 * x, 0 * x, 0 * x], -1)


def left(th, L):
    B, C = layer(th, 5, 5., .5)
    Bi, E = np.linalg.inv(B), np.concatenate([np.broadcast_to(np.eye(4), B.shape), -C], -1)
    T = dag(E) @ Bi @ E
    T[..., 4:, 4:] += B
    w, V = np.linalg.eigh(T)
    return (np.eye(8) - np.repeat([1., -1.], 4)[:, None] * ((V * np.tanh(L * np.log(w) / 2)[..., None, :]) @ dag(V))) / 2


one_layer = [np.concatenate([np.concatenate([b, c], -1), np.concatenate([-dag(c), b], -1)], -2) for b, c in zip(*layer(grid, 5, 5., .5))]
step = [np.linalg.norm(np.fft.fft(np.array(M), axis=0) / N, axis=(1, 2)) for M in (one_layer, left(grid, 8), left(grid, 32))]
for name, v in zip(('in a layer', 'left at the ends, 8 layers', 'left at the ends, 32 layers'), step):
    print(f'   steps 1 to 6 blocks far through one door, {name}: ' + ', '.join(f'{abs(x):.4f}' for x in v[1:7]))
check('in a layer there are only steps to the next block. At the ends there are steps of every length, and they fall off fast', max(step[0][2:N - 1]) < 1e-12 and all(v[k] > 1.3 * v[k + 1] > 0 for v in step[1:] for k in range(1, 9)))
print('2. Is the middle heavy?')
g = np.repeat([1., -1.], 4)


def rest(th, r, m):
    B, C = layer(th, 5, r, m)
    b = B - np.eye(4)
    return abs(np.linalg.eigvalsh(np.concatenate([np.concatenate([b, C], -1), np.concatenate([dag(C), -b], -1)], -2))).min(-1)


th = np.concatenate([rng.uniform(0, 2 * np.pi, (60000, 5)), .3 * rng.normal(size=(20000, 5)) + rng.uniform(0, 2 * np.pi, (20000, 1))])
low = {(r, m): rest(th, r, m).min() for r in (2., 5., 8.) for m in (.1, .5, .9)}
print('   smallest cost of 80,000 waves: ' + ', '.join(f'price {r:g}, rest {m:g}: {v:.3f}' for (r, m), v in low.items()))
check('with commuting doors every wave in the middle costs about the rest m or more, over a whole range', all(v > .98 * m for (r, m), v in low.items()))

doors(5)
S.KIND.update(G=tables(5), pairs=True)
rough = {}
for shake in (0, .03, .1, .2):
    rough[shake] = 9.
    for _ in range(6):
        U = H.turn(H.draw(rng, 5), np.array([np.diag(np.exp(1j * rng.uniform(0, 2 * np.pi, 5))) for _ in range(5)]), shake)
        B, C = K.parts(U)[2:4]
        b = B - np.eye(len(B))
        rough[shake] = min(rough[shake], abs(np.linalg.eigvalsh(np.block([[b, C], [dag(C), -b]]))).min())
print('   doors shaken by hand, 5 records, price 5, rest .5, smallest cost: ' + ', '.join(f'shake {k:g}: {v:.2f}' for k, v in rough.items()))
check('if doors are shaken by hand so that they do not commute, a wave in the middle can become light. So the runs have to be watched for it', rough[0] > .49 and min(rough.values()) < .15)

print('3. What is light at the ends')
rows = []
for D0 in (1., .8, .6, .5):
    rows.append([np.linalg.svd(.5 * np.eye(k) - D0 * np.eye(k, k=-1) - (1 - D0) * np.eye(k, k=1))[1].min() for k in (4, 8, 16, 32)])
    print(f'   one hand steps up with {D0:g} and down with {1 - D0:g}: smallest cost in 4, 8, 16, 32 layers ' + ', '.join(f'{x:.1e}' for x in rows[-1]))
check('the wave alike everywhere falls with each layer, also if the hands do not go strictly one way', all(r[3] < 1e-3 * r[0] + 1e-2 * (r is rows[2]) and r[3] < .02 for r in rows[:3]) and rows[0][3] < 1e-8)
check('but not if nothing tells the hands apart', max(rows[3][1:]) > .02)
# how many light waves: cost at the ends over all short waves
short = th[:20000][25 - abs(np.exp(1j * th[:20000]).sum(-1)) ** 2 > 8]
e = np.exp(count(short, 5, 5., .5, 32, 'ends') / 8)
v = abs(np.linalg.det(np.einsum('...i,iab->...ab', np.exp(1j * short), tables(5))))
print(f'   short waves at the ends of 32 layers cost at least {e.min():.2f} (mean of eight states). The step to the next block alone: {100 * (v < .1).mean():.2f} in 100 of them cost less than .1, and the least {v.min():.3f}')
check('the short waves that were light are heavy now', e.min() > .3 and (v < .1).any())
k = np.array([.002, -.004, .003, -.001, 0.])
pw = [(count(2 * k, 5, 5., m, 32, 'ends') - count(k, 5, 5., m, 32, 'ends')) / math.log(4) for m in (.4, .5, .6, .7)]
print('   at long waves the ends count K to the power ' + ', '.join(f'{x:.3f}' for x in pw) + ' for the rests .4, .5, .6, .7')
check('light with nothing tuned, and as strong as the spin of the last note (K^2 each way)', max(abs(x - 2) for x in pw) < .01)

print('4. Which walks fold the room?')


def light(th):
    D = th.shape[-1]
    M = np.zeros(th.shape[:-1] + (D, D), complex)
    for i, j, k in itertools.combinations(range(D), 3):
        c, x = np.zeros(th.shape, complex), np.zeros(th.shape[:-1])
        for d, s in ((i, 1), (j, -1), (k, 1), (i, -1), (j, 1), (k, -1)):
            if s > 0:
                c[..., d] += np.exp(1j * x)
                x = x + th[..., d]
            else:
                x = x - th[..., d]
                c[..., d] -= np.exp(1j * x)
        M += c.conj()[..., :, None] * c[..., None, :]
    return np.log(np.linalg.eigvalsh(M)[..., 2:]).sum(-1) - np.log(D * D - abs(np.exp(1j * th).sum(-1)) ** 2)


def next_block(th):
    return 4 * np.log(abs(np.linalg.det(np.einsum('...i,iab->...ab', np.exp(1j * th), tables(5)))))


def further(th, reach=3., depth=1.):
    M = np.einsum('...i,iab->...ab', np.exp(1j * th), tables(5))
    w = (reach * (1 - abs(np.exp(1j * th).sum(-1)) ** 2 / 25) - depth)[..., None, None] * np.eye(2)
    e, v = np.linalg.eigh(np.concatenate([np.concatenate([w + 0j, M], -1), np.concatenate([dag(M), -w], -1)], -2))
    return 2 * np.log(abs(np.linalg.det((np.eye(4) + np.array([1, 1, -1, -1.])[:, None] * ((v * np.sign(e)[..., None, :]) @ dag(v))) / 2)))


def shares(D, N, kinds):
    x = 2 * np.pi * (np.arange(N) + .5) / N
    th = np.stack(list(np.meshgrid(*[x] * (D - 1), indexing='ij')) + [np.zeros((N,) * (D - 1))], -1).reshape(-1, D)
    bits = np.array_split(th, max(1, len(th) // 8000))
    f = np.fft.fftfreq(N, 1 / N).astype(int)
    n = np.stack(np.meshgrid(*[f] * (D - 1), indexing='ij'), -1)
    size = (abs(n).sum(-1) + abs(n.sum(-1))) / 2
    ok = (size > 0) & (size <= N / 2 - 1.5)
    base, out = np.concatenate([light(t) for t in bits]), {}
    for name, k in kinds.items():
        V = base - (np.concatenate([k(t) for t in bits]) if k else 0)
        F = (np.fft.fftn(V.reshape((N,) * (D - 1))) / len(th) * np.exp(-1j * np.pi * n.sum(-1) / N)).real
        out[name] = (F[(1, -1) + (0,) * (D - 3)], F[(2, -2) + (0,) * (D - 3)], F[ok].min(), (F[ok] < -1e-9).sum(), ok.sum(), size[ok & (F < -1e-9)].min() if (F[ok] < -1e-9).any() else 0)
        a = out[name]
        print(f'   {name:42s} {a[0]:+.4f}  {a[1]:+.4f}  {a[2]:+.5f}   {a[3]:5d} of {a[4]}   {a[5]:g}')
    return base, th, out


def stack(r, m, L, sort='whole', D=5):
    return lambda th: 2 * count(th, D, r, m, L, sort)


print('   matter, five doors                           near     twice     worst      walks below nought, shortest')
base, th, o = shares(5, 16, {
    'none': None, 'spin to the next block': next_block, 'that spin, stepping further': further,
    'two kinds of plain waves, turned sign': lambda t: 4 * np.log(25 - abs(np.exp(1j * t).sum(-1)) ** 2),
    'one layer, short waves cheap (1), rest .5': stack(1., .5, 1), 'one layer, price 8, rest .5': stack(8., .5, 1), 'one layer, price 8, rest tuned to .9999': stack(8., .9999, 1),
    '8 layers, price 2, rest .5': stack(2., .5, 8), '8 layers, price 4, rest .5': stack(4., .5, 8), '8 layers, price 5, rest .3': stack(5., .3, 8), '8 layers, price 5, rest .5': stack(5., .5, 8),
    '8 layers, price 5, rest .7': stack(5., .7, 8), '8 layers, price 5, rest .9': stack(5., .9, 8), '8 layers, price 8, rest .5': stack(8., .5, 8), '16 layers, price 5, rest .5': stack(5., .5, 16),
    '8 layers closed to a ring, price 5, rest .5': stack(5., .5, 8, 'ring'), '8 layers, ends only, price 5, rest .5': stack(5., .5, 8, 'ends')})
q = base - 2 * np.log(25 - abs(np.exp(1j * th).sum(-1)) ** 2)
check('light alone is exactly two times the log of K, so every walk folds, and two kinds of plain waves turn every share round', q.max() - q.min() < 1e-8 and o['none'][3] == o['none'][4] and o['two kinds of plain waves, turned sign'][3] == 0)
check('the spin to the next block: the walk twice is the worst, as the runs said', o['spin to the next block'][1] < -.2)
check('steps to the next block only, in a stack with its middle counted: no walk folds the room, for price 5 and rests .3, .5 and .7, price 8, and 16 layers',
      all(o[k][3] == 0 for k in ('8 layers, price 5, rest .3', '8 layers, price 5, rest .5', '8 layers, price 5, rest .7', '8 layers, price 8, rest .5', '16 layers, price 5, rest .5')))
check('if short waves are cheap it does fold', o['8 layers, price 2, rest .5'][1] < -.1 and o['one layer, short waves cheap (1), rest .5'][1] < -.01)
loop = o['8 layers closed to a ring, price 5, rest .5']
check('without ends the short walks are good and long ones are bad', loop[3] > 1000 and loop[5] >= 5 and loop[2] > -.01)
check('one layer does it too if its rest is tuned, and has bad long walks if not', o['one layer, price 8, rest tuned to .9999'][3] == 0 and o['one layer, price 8, rest .5'][3] > 1000)
check('with the middle counted out the ends alone do not hold the room', o['8 layers, ends only, price 5, rest .5'][0] < -.01)
print('   the same for walks of up to ten steps')
far = shares(5, 24, {'8 layers, price 5, rest .5': stack(5., .5, 8), '8 layers closed to a ring, price 5, rest .5': stack(5., .5, 8, 'ring')})[2]
a, b = far['8 layers, price 5, rest .5'], far['8 layers closed to a ring, price 5, rest .5']
print(f'   so without ends it takes about {-1 / b[2]:,.0f} records before a walk of this length folds the room')
check('up to ten steps too: with ends no bad walk, without ends nearly all long walks are bad', a[3] == 0 and b[3] > .9 * b[4])
print('   other numbers of doors, 8 layers, rest .5, plain step as strong as the spin step and 1.6 times as strong')
t = {D: shares(D, N, {f'{D} doors, price {r:g}': stack(r, .5, 8, 'whole', D) for r in (float(D), 1.6 * D)})[2] for D, N in ((3, 32), (4, 20), (6, 10))}
check('three and four doors do as well, and six if short waves are dear enough, so five is not singled out', all(v[3] == 0 for D in (3, 4) for v in t[D].values()) and [v[3] > 0 for v in t[6].values()] == [True, False])

print('5. What unmarked doors allow once both hands sit at each block')
G = tables(5)
gens = [(1, 2, 3, 4, 0), (1, 2, 0, 3, 4), (0, 1, 3, 4, 2)]
turns = []
for p in gens:
    s = np.linalg.svd(np.vstack([np.hstack([np.kron(np.eye(2), G[i].T), -np.kron(G[p[i]], np.eye(2))]) for i in range(5)]))
    v = s[2][-1].conj()
    Lh, Rh = v[:4].reshape(2, 2), v[4:].reshape(2, 2)
    c = np.sqrt(np.linalg.det(Lh))
    turns.append(np.block([[Lh / c, np.zeros((2, 2))], [np.zeros((2, 2)), Rh / c]]))
A = []
for g4, p in zip(turns, gens):
    for i in range(5):
        row = np.zeros((16, 80), complex)
        row[:, 16 * i:16 * i + 16] += np.kron(g4, g4.conj())
        row[:, 16 * p[i]:16 * p[i] + 16] -= np.eye(16)
        A.append(row)
doors4 = (np.linalg.svd(np.vstack(A))[1] < 1e-9).sum()
stay = (np.linalg.svd(np.vstack([np.kron(g4, g4.conj()) - np.eye(16) for g4 in turns]))[1] < 1e-9).sum()
print(f'   free numbers: {doors4} for a step through a door, {stay} for staying')
check('a plain step for each hand, a spin step each way, and a rest for each hand: so in one layer nothing keeps the matter light', doors4 == 4 and stay == 2)
S4 = np.array([np.block([[np.zeros((2, 2)), a], [a.conj().T, np.zeros((2, 2))]]) for a in G])
check('if the plain step is as strong as the spin step, a door passes just half of the states', all(np.allclose(s @ s, np.eye(4)) and np.allclose(np.linalg.eigvalsh((np.eye(4) + s) / 2), [0, 0, 1, 1]) for s in S4))

odd = (1, 0, 2, 3, 4)
v = np.linalg.svd(np.vstack([np.hstack([np.kron(G[i].T, np.eye(2)), -np.kron(np.eye(2), G[odd[i]].conj().T)]) for i in range(5)]))[2][-1].conj()
X, Y = v[:4].reshape(2, 2).T, v[4:].reshape(2, 2).T
X, Y = X / np.linalg.norm(X) * 2 ** .5, Y / np.linalg.norm(Y) * 2 ** .5      # X G_i = G_odd(i)^+ Y


def whole(th, L):
    B, C = layer(th, 5, 5., .5)
    up, one = np.eye(L, k=-1), np.eye(L)
    return np.block([[np.kron(one, B) - np.kron(up, np.eye(4)), np.kron(one, C)], [-np.kron(one, dag(C)), np.kron(one, B) - np.kron(up.T, np.eye(4))]])


L, th = 5, rng.uniform(0, 2 * np.pi, 5)
over, z = np.eye(L)[::-1], np.zeros((4 * L, 4 * L))
plain = np.block([[z, np.kron(np.eye(L), np.kron(np.eye(2), Y))], [np.kron(np.eye(L), np.kron(np.eye(2), X)), z]])
turned = np.block([[z, np.kron(over, np.kron(np.eye(2), Y))], [np.kron(over, np.kron(np.eye(2), X)), z]])
a, b = (abs(whole(th[list(odd)], L) - Z @ whole(th, L) @ dag(Z)).max() for Z in (turned, plain))
check('an odd swap of doors shows nowhere if the stack is turned over, and it shows if it is not', a < 1e-9 and b > .1)
g4, q4 = turns[2], [gens[2].index(i) for i in range(5)]
Z = np.block([[np.kron(np.eye(2 * L), g4[:2, :2]), z], [z, np.kron(np.eye(2 * L), g4[2:, 2:])]])
check('an even swap shows nowhere as it is', abs(whole(th[q4], L) - Z @ whole(th, L) @ dag(Z)).max() < 1e-9)

print('6. How many layers?')
need = math.log(1.220890e22 / .51099895)
print(f'   the electron is e^-{need:.1f} of Planck\'s weight. If a layer takes a factor .5 that is {need / math.log(2):.0f} layers. In 7 layers each would have to take a factor {math.exp(-need / 7):.5f}')
check('a stack of about 7 layers keeps nothing as light as the electron unless its rest is tuned to one part in a thousand', math.exp(-need / 7) < 1e-3)
print(f'{good} PASS, {bad} FAIL')
