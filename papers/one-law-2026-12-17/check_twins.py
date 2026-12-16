"""Checks for ONE_LOOP_OR_TWO.md. Run: python check_twins.py (needs numpy; takes a few minutes)."""
import numpy as np

rng = np.random.default_rng(8)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


def unitary():
    q, r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    return q * (np.diag(r) / abs(np.diag(r)))


twin = np.eye(2).ravel() / np.sqrt(2); T = np.outer(twin, twin)
chi = lambda U: abs(np.trace(U)) ** 2 - 1                                 # 1 + 2 cos(turn), from -1 to 3

# 1. Twins: both may travel, yet the check sees only the one loop they close together.
err = 0
for _ in range(200):
    A, B = unitary(), unitary(); v = np.kron(A, B.conj()) @ twin
    err = max(err, abs(abs(twin @ v) ** 2 - (1 + chi(B.conj().T @ A)) / 4))
report("twins close a single loop", err < 1e-12, "chance of finding the twins matched = (1 + chi)/4 for the loop out by one path and back by the other")

# 2. Averages: one uncertain loop gives quality a; two records known through separate loops give a1 a2.
turn = lambda p: unitary() if rng.random() > p else np.eye(2)            # agreement p on average
p, q, n = 0.6, 0.5, 40000
one = np.mean([chi(turn(p)) / 3 for _ in range(n)]); both = np.mean([chi(turn(p) @ turn(q).conj().T) / 3 for _ in range(n)])
report("one loop is linear, two loops multiply", abs(one - p) < .01 and abs(both - p * q) < .01, f"one loop {one:.3f} (expected {p}); two separate loops {both:.3f} (expected {p * q})")

# 3. N checks of quality c: exact solutions of a = A_N(c).
th = (np.arange(4000) + .5) / 4000 * np.pi; X = 1 + 2 * np.cos(th); haar = (1 - np.cos(th)) / len(th)


def A(N, c):
    w = haar * (1 + c * X) ** N; return (w * X).sum() / w.sum() / 3


def settle(N, start, loops=1):
    a = start
    for _ in range(6000): a = A(N, a ** loops)
    return a


slope = [A(N, 1e-5) / 1e-5 for N in (1, 2, 3, 6)]
report("gain per round is N/3", np.allclose(slope, np.array([1, 2, 3, 6]) / 3, atol=1e-4), f"N=1,2,3,6: {np.round(slope, 3).tolist()}")
s2, s3, s4, s10 = settle(2, .9), settle(3, 1e-2), settle(4, 1e-3), settle(10, 1e-3)
r4 = max(r.real for r in np.roots([9, 6, 6, -6, -1]) if abs(r.imag) < 1e-12)        # exact N=4 balance
report("three records are enough", s2 < 1e-6 and abs(s3 - (np.sqrt(2) - 1)) < 1e-3 and abs(s4 - r4) < 1e-5 and s10 > s4,
       f"N=2 from 0.9 falls to {s2:.0e}; from a trace N=3 rises to {s3:.4f} (sqrt 2 - 1), N=4 to {s4:.3f}, N=10 to {s10:.3f}")
lo, hi = settle(10, 1e-2, 2), settle(10, .9, 2)
report("if two loops were needed, scrambling would last", lo < 1e-6 and hi > .7, f"N=10 settles at {lo:.0e} or {hi:.3f}, depending on the start")


# 4. A four-dimensional web where each place feels only the agreement around it.
def mul(a, b):
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0); b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
                     a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0], -1)


con = lambda a: a * np.array([1, -1, -1, -1]); roll = np.roll
unit = lambda q: q / np.linalg.norm(q, axis=-1)[..., None]


def plaq(U, a, b):
    P = mul(mul(U[a], roll(U[b], -1, a)), mul(con(roll(U[a], -1, b)), con(U[b])))[..., 0]
    return 4 * P ** 2 - 1


def field(U):
    return np.mean([plaq(U, a, b) for a in range(4) for b in range(a)], 0) / 3


def sweep(U, N, loops, size):
    f = field(U); near = (f + sum(roll(f, s, d) for d in range(4) for s in (1, -1))) / 9   # local average only
    c = np.maximum(near, 0) ** loops; L = U.shape[1]; par = np.indices((L,) * 4).sum(0) % 2
    for m in range(4):
        for p in (0, 1):
            st, cs = [], []
            for n in range(4):
                if n != m:
                    st.append(mul(mul(roll(U[n], -1, m), con(roll(U[m], -1, n))), con(U[n]))); cs.append(c)
                    d = roll(U[n], 1, n); st.append(mul(mul(con(roll(d, -1, m)), con(roll(U[m], 1, n))), d)); cs.append(roll(c, 1, n))
            st, cs = np.array(st), np.array(cs)
            logw = lambda V: N * np.log(np.maximum(1 + cs * (4 * mul(np.broadcast_to(V, st.shape), st)[..., 0] ** 2 - 1), 1e-300)).sum(0)
            old = logw(U[m])
            for _ in range(4):
                step = unit(np.concatenate([np.ones(U[m].shape[:-1] + (1,)), size * rng.normal(size=U[m].shape[:-1] + (3,))], -1))
                big = rng.random(U[m].shape[:-1]) < .25; step[big] = unit(rng.normal(size=(int(big.sum()), 4)))
                V = mul(step, U[m]); new = logw(V)
                ok = (par == p) & (np.log(rng.random(new.shape)) < new - old)
                U[m][ok] = V[ok]; old = np.where(ok, new, old)


def web(L, hot):
    if hot: return unit(rng.normal(size=(4,) + (L,) * 4 + (4,)))
    U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1; return U


def go(U, N, loops, steps):
    for _ in range(steps): sweep(U, N, loops, .3)
    return float(field(U).mean())


melt = go(web(4, False), 1.5, 1, 150)
U = web(4, True); start = float(field(U).mean()); grown = go(U, 8, 1, 400)
hit = rng.random(U.shape[:-1]) < .4; U[hit] = unit(rng.normal(size=(int(hit.sum()), 4))); hurt = float(field(U).mean()); healed = go(U, 8, 1, 400)
stuck = go(web(4, True), 8, 2, 400); kept = go(web(4, False), 8, 2, 150)
print(f"      measured: melt {melt:.3f}, start {start:.3f}, grown {grown:.3f}, hurt {hurt:.3f}, healed {healed:.3f}, two-loop scrambled {stuck:.3f}, two-loop smooth {kept:.3f}")
report("local feedback, one loop: forms and heals", melt < .05 and grown > .5 and hurt < .3 and healed > .5, f"N=1.5 melts to {melt:.2f}; N=8 grows from {start:.2f} to {grown:.2f}, damaged to {hurt:.2f}, heals to {healed:.2f}")
report("local feedback, two loops: remembers its start", stuck < .05 and kept > .5, f"N=8 from scrambled stays {stuck:.2f}, from smooth stays {kept:.2f}")
