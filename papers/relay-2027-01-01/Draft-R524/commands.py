"""Synthetic tests of fresh-command overwriting. Requires Python 3 and NumPy."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log, prod
import numpy as np


def words(k, t):
    return product(range(k), repeat=t)


def step(x, a, k):
    """Rotate left and add the command to the incoming slot, charging the last."""
    return ((x[1] + a) % k, *x[2:], (x[0] - a) % k)


def theta(x):
    return (x[0], *x[:0:-1])


def play(x, commands, k):
    errors, labels = [], []
    for a in commands:
        x = step(x, a, k)
        labels.append(x[0])
        errors.append((x[0] - a) % k)
    return tuple(errors), tuple(labels), x


def close(x, y):
    assert np.max(np.abs(np.asarray(x) - y)) < 1e-9


def entropy(p):
    return -sum(float(q) * log(float(q)) for q in p if q)


def binary_kl(p, q):
    return sum(float(x) * log(float(x/y)) for x, y in [(p, q), (1-p, 1-q)] if x)


def exact(k, t, count):
    d = k**t
    zero = (0,)*t
    state = {e: ((-sum(e)) % k, *e) for e in words(k, t)}
    assert len(set(state.values())) == d
    for a in range(k):
        for x in state.values():
            assert sum(x) % k == 0 and theta(theta(x)) == x and x[0] == theta(x)[0]
            assert theta(step(theta(step(x, a, k)), a, k)) == x
    reference = Counter()
    for e, x in state.items():
        assert theta(x) == state[e[::-1]]
        for c in words(k, t):
            err, _, xf = play(x, c, k)
            assert err == e and sum(xf) % k == 0
            reference[err] += 1
    assert set(reference.values()) == {d}
    assert len(reference) == d
    count["paths"] += d*d
    # Exact even launches saturating the all-correct bound and two other laws.
    for p in [F(0), F(1, d), F(1, 2), F(19, 20), F(1)]:
        law = {e: p if e == zero else (1-p)/(d-1) for e in state}
        assert sum(law.values()) == 1
        assert all(law[e] == law[e[::-1]] for e in law)
        close(log(d) - entropy(law.values()), binary_kl(p, F(1, d)))
        count["sharp"] += 1
    weights = {e: prod(i+1 for i in e) for e in state}
    law = {e: F(w, sum(weights.values())) for e, w in weights.items()}
    assert all(law[e] == law[e[::-1]] for e in state)
    assert log(d) - entropy(law.values()) + 1e-10 >= binary_kl(law[zero], F(1, d))
    # Non-palindromic error laws are possible when preparation may select direction.
    if t > 1:
        e = (1,) + (0,)*(t-1)
        assert play(state[e], zero, k)[0] != play(theta(state[e]), zero, k)[0]
    # At saturation all phases are equally likely, then every future error is uniform.
    final = Counter(play(state[zero], c, k)[2] for c in words(k, t))
    assert final == Counter(state.values())
    extra = Counter(play(x, c, k)[0] for x in final for c in words(k, 2))
    assert len(extra) == k*k and set(extra.values()) == {d}
    assert F(extra[(0, 0)], d*k*k) == F(d, k**(t+2))
    count["exhaustion"] += 1
    # Same passive movie from an indefinitely sustainable relative-label response.
    for y0 in range(k):
        relative, absolute = Counter(), Counter()
        for c in words(k, t):
            y = y0
            movie = []
            for a in c:
                x = (a - y) % k
                assert (a - x) % k == y and (x+y) % k == a
                y = x
                movie.append(y)
            relative[tuple(movie)] += 1
            err, movie, _ = play((y0, *zero), c, k)  # no sum constraint for random y0
            assert err == zero
            absolute[movie] += 1
        assert relative == absolute and len(relative) == d
        count["movie"] += 1


def adj(x):
    return x.conj().T


def trace(x):
    v = np.trace(x)
    assert abs(v.imag) < 1e-9
    return float(v.real)


def quantum(k, t, rng, count, direct):
    # Two invariant blocks, common nonuniform reference, reversal by conjugation.
    b = 2*k
    d = 2*b
    eye = np.eye(d)
    pi = np.diag(np.repeat([0.25/b, 0.75/b], b))
    mixed = eye/d
    P = [np.diag((np.arange(d) % k == i).astype(float)) for i in range(k)]
    U = []
    for _ in range(k):
        u = np.zeros((d, d), dtype=complex)
        for start in [0, b]:
            sl = slice(start, start+b)
            q, _ = np.linalg.qr(rng.normal(size=(b, b)))
            u[sl, sl] = (q * np.exp(2j*np.pi*rng.random(b))) @ q.T
        close(u @ adj(u), eye)
        close(u.conj(), adj(u))
        close(u @ pi @ adj(u), pi)
        U.append(u)
    assert np.linalg.norm(U[0] @ U[1] - U[1] @ U[0]) > 1e-6
    assert np.linalg.norm(U[0] @ P[0] - P[0] @ U[0]) > 1e-6
    ops = [[P[(a+e) % k] @ U[a] for a in range(k)] for e in range(k)]

    def output(e, x):
        return sum(v @ x @ adj(v) for v in ops[e])/k

    for ref in [pi, mixed]:
        for e in range(k):
            close(output(e, ref), ref/k)
    # Focus one pure preparation on successful paths via the adjoint success map.
    effect = eye
    for j in range(t):
        effect = sum(adj(v) @ effect @ v for v in ops[0])/k
        if j == 0:
            first = sum(p @ effect @ p for p in P)
    effect = sum(p @ effect @ p for p in P)
    assert np.linalg.norm(first @ effect - effect @ first) > 1e-10
    ev, basis = np.linalg.eigh(effect)
    close(trace(effect @ pi), k**(-t))
    assert ev[-1] <= d/k**t + 1e-9
    x = rng.normal(size=(d, d))
    even = x @ x.T
    even /= trace(even)
    opt = np.outer(basis[:, -1], basis[:, -1].conj())
    for rho in [pi, even, opt]:
        start = sum(p @ rho @ p for p in P)
        branches = {(): start}
        for _ in range(t):
            branches = {w+(e,): output(e, z) for w, z in branches.items() for e in range(k)}
        law = {w: trace(z) for w, z in branches.items()}
        close(sum(law.values()), 1)
        assert min(law.values()) > -1e-11 and max(law.values()) < d/k**t + 1e-9
        p = law[(0,)*t]
        close(p, trace(effect @ rho))
        if rho is pi:
            for z in branches.values():
                close(z, pi/k**t)
        if rho is opt:
            close(p, float(ev[-1]))
            assert p > k**(-t) + 1e-9
        eig = np.linalg.eigvalsh(rho)
        D = -entropy(eig[eig > 1e-14]) - trace(rho @ np.diag(np.log(pi.diagonal())))
        cost = t*log(k) - entropy(law.values())
        assert D + 1e-9 >= cost >= binary_kl(p, k**(-t)) - 1e-9
        for z in branches.values():
            assert np.linalg.eigvalsh(d*mixed/k**t-z).min() > -1e-9
        success = branches[(0,)*t]
        assert trace(output(0, success))/p <= d/(p*k**(t+1)) + 1e-9
        count["laws"] += 1
        count["qwords"] += len(law)
        if direct and rho is opt:
            # Independent expansion over commands and actual labels.
            raw = Counter()
            for c in words(k, t):
                for y in words(k, t):
                    z = start
                    for a, j in zip(c, y):
                        v = P[j] @ U[a]
                        z = v @ z @ adj(v)
                    raw[tuple((j-a) % k for j, a in zip(y, c))] += trace(z)/k**t
                    count["raw"] += 1
            for e, p_e in law.items():
                close(p_e, raw[e])
    count["devices"] += 1


def split_tests():
    tests = 0
    for l,m,T in [(1,2,4),(2,1,3),(2,2,3),(3,2,2),(2,3,2),(3,3,2)]:
        k=l*m
        observations=Counter()
        for init in product(range(l),range(m)):
            for c in product(list(product(range(l),range(m))), repeat=T):
                # Reflect first coordinate and overwrite the second.
                u,v=init
                x=(v,)+(0,)*T
                obs=[(u,v)]
                # Absolute first coordinate, fresh outgoing second register.
                z=(u,)+(0,)*T
                tape=[]
                for j,(a,b) in enumerate(c):
                    u=(a-u)%l
                    x=step(x,b,m)
                    assert ((u+obs[-1][0])%l,x[0])==(a,b)
                    obs.append((u,x[0]))
                    z=step(z,a,l)
                    v,out=b,(b-v)%m
                    tape.append((b-out)%m)
                    assert (z[0],v)==(a,b)
                assert tape==[init[1]]+[j[1] for j in c[:-1]]
                observations[tuple(obs)]+=1
                tests+=1
        assert len(observations)==k**(T+1) and max(observations.values())==1
        assert l*m**(T+1)==k*m**T
        assert m*l**(T+1)*m**T==k**(T+1)
    print("Matched product movies and exported-record paths",tests)


def sharp_irregular():
    count=0
    for k in (2,3,4):
        for f in words(k,k):
            m=max(Counter(f).values())
            labels=[f[:y].count(f[y]) for y in range(k)]
            T=2
            states=list(product(range(k),range(m),range(m)))
            commands=[]
            for a in range(k):
                partial={(y,i,j):((a-f[y])%k,j,labels[y]) for y,i,j in states if i==0}
                missing=sorted(set(states)-set(partial.values()))
                assert len(missing)==len(states)-len(partial)
                partial.update(zip(sorted(set(states)-set(partial)),missing))
                assert set(partial.values())==set(states)
                commands.append(partial)
            for y in range(k):
                for w in words(k,T):
                    s=(y,0,0)
                    for a in w:
                        u=commands[a][s]
                        assert u[0]==(a-f[s[0]])%k
                        s=u
            assert len(states)==k*m**T
            count+=1
    print("Exact permutation extensions across all functions on 2, 3 or 4 labels",count)


def marked_returns():
    for T in range(1,5):
        states=list(product(words(2,T+1), range(2)))
        index={v:i for i,v in enumerate(states)}
        n=len(states)
        eye=np.eye(n)
        launch=np.diag([float(x==(y,)+(0,)*T) for x,y in states])
        U=[eye[:,[index[(step(x,a,2), (a-y)%2)] for x,y in states]] for a in (0,1)]
        P=np.diag([x[0] for x,y in states])
        Q=np.diag([y for x,y in states])
        for mark,target in [(P,0),(Q,.5)]:
            K=mark@U[0]@mark@launch
            close(np.trace(K@K.T)/np.trace(launch),target)
        success=[(eye-P)@U[0],P@U[1]]
        for branches in (success,[eye-launch,launch]):
            B=[L@L.T for L in branches]
            delta=sum(np.trace(a@b) for a in B for b in B)-2*sum(np.trace(a) for a in B)+n
            close(delta,0)
            close(sum(B),eye)
        X=launch.copy()
        for i in range(1,T+2):
            X=sum(L@X@L.T for L in success)
            assert np.trace(X)<=n
            if i<=T: close(np.trace(X),2**(i+1))
    print("Two marked readings in the same apparatus, horizons 1 to 4")


def controls():
    k, t = 2, 4
    # Open erasure resets the entire pointer to the incoming command.
    reset = [np.tile(np.eye(k)[:, a, None], (1, k)) for a in range(k)]
    for M in reset:
        close(M.sum(axis=0), np.ones(k))
        assert np.linalg.matrix_rank(M) == 1 and not np.allclose(M.sum(axis=1), np.ones(k))
    for c in words(k, t):
        p = np.ones(k)/k
        for a in c:
            p = reset[a] @ p
            close(p[a], 1)
    assert 1 > F(k, k**t)
    # The first command is fair but simply repeated. A frozen fair pointer wins half.
    repeated = F(sum(int((y,)*t == (a,)*t) for y in range(k) for a in range(k)), k*k)
    assert repeated == F(1, 2) > F(k, k**t)
    # Marginally iid commands read from the hidden register, hence dependent on launch.
    starts = list(words(k, t))
    commands = Counter()
    for x in starts:
        c = x[1:] + x[:1]
        commands[c] += 1
        z = x
        for a in c:
            z = z[1:] + z[:1]  # ignores the input
            assert z[0] == a
    assert len(commands) == k**t and set(commands.values()) == {1}
    close(log(len(starts))-entropy([1/len(starts)]*len(starts)), 0)
    assert binary_kl(1, k**(-t)) > 0
    # If the output is allowed to be relabelled depending on the command,
    # a single stationary hidden state can always be printed as the chosen command.
    # In two dimensions, even mere swaps of the two labels suffice.
    unchanged = np.array([1., 0.])
    names = [np.eye(k), np.eye(k)[::-1]]
    assert all(np.argmax(names[a] @ unchanged) == a for a in range(k))
    assert len({int(np.argmax(unchanged)) for a in range(k)}) == 1
    assert 1 > F(k, k**t)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    census = Counter()
    for k, tmax in [(2, 6), (3, 4), (4, 3), (5, 2)]:
        for t in range(1, tmax+1):
            exact(k, t, census)
    rng = np.random.default_rng(524)
    for k, t in [(2, 4), (3, 3), (4, 3)]:
        for i in range(10):
            quantum(k, t, rng, census, direct=(i == 0))
    controls()
    split_tests()
    sharp_irregular()
    marked_returns()
    print("Synthetic active-command checks. No hardware data.")
    print("Exact command/error paths", census["paths"], "sharp binary launches", census["sharp"])
    print("Register exhaustion cases", census["exhaustion"], "matched conditional movie laws", census["movie"])
    print("Noncommuting devices", census["devices"], "quantum laws", census["laws"], "error words", census["qwords"])
    print("Separate expansions over command and label histories", census["raw"])
    print("Negative controls: open reset, repeated command, correlated launch, changing labels.")
    print("All checks passed.")
