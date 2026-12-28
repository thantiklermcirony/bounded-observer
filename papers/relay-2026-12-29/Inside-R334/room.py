"""R334. Compressed simulation of a clocked reversible device, standard library.

The first five wires have definite basis labels on the tested trajectories.
The last two are a nine-component joint amplitude vector, never sampled.
"""
from dataclasses import dataclass, replace
from itertools import product
from math import atan, atan2, pi, sqrt

LETTERS = "ABC"
MOD = 31
DIMS = (16, 4, 2, MOD, MOD, 3, 3)
DELTA = ((1, 0), (0, 1), (-1, -1))
ZERO = (1.0,) + (0.0,) * 8


def bits(s):
    return divmod(s, 2)


def offsets(s):
    return tuple(6*t - 3 for t in bits(s))


def encode(s):
    x, y = offsets(s)
    k = (9 - x - y) // 3
    return k+x, k+y, k


def command(t, s, q):
    if t < 9:
        a, b, _ = encode(s)
        return 0 if t < a else 1 if t < a+b else 2
    if t < 12:
        return q
    if t < 15:
        return 2
    return None


def signed(r):
    return (r + 15) % MOD - 15


def angular(x, y):
    a, b, c = 8.0**x, 8.0**y, 1.0
    den = sqrt(a*b + b*c + c*a)
    return tuple((2/pi)*atan(z/den) for z in (a,b,c))


def radii_reference(s, q):
    # Independent check using the intended counts and radii, not the registers.
    ns = list(encode(s))
    ns[q] += 3
    ns[2] += 3
    r = [8.0**(15-k) for k in ns]
    return tuple((2/pi)*atan2(sqrt(r[i-1]*r[i-2]), sqrt(r[i]*sum(r)))
                 for i in range(3))


def reflect(psi, p):
    # e0 + sqrt(p) avoids a small denominator. Acts on the first qutrit.
    v = [sqrt(a) for a in p]
    v[0] += 1
    w = [sum(v[i]*psi[3*i+j] for i in range(3))/v[0] for j in range(3)]
    return tuple(v[i]*w[j] - psi[3*i+j] for i,j in product(range(3), repeat=2))


def copy_label(psi, inverse=False):
    sign = -1 if inverse else 1
    return tuple(psi[3*i + (j-sign*i) % 3] for i,j in product(range(3), repeat=2))


def marginal(psi):
    return tuple(sum(abs(psi[3*i+j])**2 for i in range(3)) for j in range(3))


@dataclass(frozen=True)
class Room:
    t: int
    s: int
    q: int
    a: int = 0
    b: int = 0
    psi: tuple = ZERO


def programmed(r):
    # Deliberate fault. The hidden source is consulted again at readout.
    x, y = offsets(r.s)
    return angular(x-3*r.q, y-3*(1-r.q))


def terminal(r, a, b, z, mode, inverse):
    if inverse:
        z = copy_label(z, inverse=True)
    if mode == "truth":
        # The queried count difference is unchanged by the six suffix commands.
        winner = r.q if signed((a,b)[r.q]) > 0 else 2
        k = -winner if inverse else winner
        z = tuple(z[3*((i-k) % 3)+j] for i,j in product(range(3), repeat=2))
    else:
        assert mode in ("angular","bypass")
        p = programmed(r) if mode == "bypass" else angular(signed(a), signed(b))
        z = reflect(z,p)
    return z if inverse else copy_label(z)


def tick(r, mode="angular", inverse=False):
    t = (r.t-int(inverse)) % 16
    a, b, z = r.a, r.b, r.psi
    if t == 14 and inverse:
        z = terminal(r,a,b,z,mode,True)
    k = command(t, r.s, r.q)
    if k is not None:
        dx, dy = DELTA[k]
        sign = -1 if inverse else 1
        a, b = (a+sign*dx) % MOD, (b+sign*dy) % MOD
    if t == 14 and not inverse:
        z = terminal(r,a,b,z,mode,False)
    return Room((t + int(not inverse)) % 16, r.s, r.q, a, b, z)


def evolve(r, count, mode="angular", inverse=False):
    for _ in range(count):
        r = tick(r, mode, inverse)
    return r


def err(v, w):
    return max(abs(a-b) for a,b in zip(v,w))


def swap_cut(r, a, b):
    # Swap two supported register labels, independent of the actual source.
    assert r.t == 9
    x = tuple(t % MOD for t in offsets(a))
    y = tuple(t % MOD for t in offsets(b))
    u = (r.a,r.b)
    i,j = y if u == x else x if u == y else u
    return replace(r,a=i,b=j)


def score(p, s, q):
    return p[q] if bits(s)[q] else 1-p[q]


def main():
    dim = 1
    for d in DIMS:
        dim *= d
    print("clock, source, query, counters, pointer and copy", DIMS)
    print("room dimension", dim, "counter dimension", MOD**2,
          "supported counter states at cut", len(set(map(offsets,range(4)))))
    print("bits query  counts     p(A)           p(B)           p(C)           correct")
    maximum = dict(readout=0.0, reverse=0.0, controls=0.0,
                   copy=0.0, reflection=0.0, arbitrary=0.0)

    def check(name, e):
        assert e < 5e-13, (name, e)
        maximum[name] = max(maximum[name], e)

    successes = []
    source_fault = []
    source_clean = []
    memory_fault = []
    memory_clean = []
    truth = []
    for s,q in product(range(4), range(2)):
        assert min(encode(s)) >= 0 and sum(encode(s)) == 9
        r = Room(0,s,q)
        cut = evolve(r,9)
        assert (signed(cut.a), signed(cut.b)) == offsets(s) and cut.psi == ZERO
        assert replace(cut, q=1-q) == evolve(replace(r,q=1-q),9)
        out = evolve(cut,6)
        assert out.t == 15
        p = marginal(out.psi)
        ref = radii_reference(s,q)
        check("readout", err(p,ref))
        check("copy", sum(abs(out.psi[3*i+j])**2
                          for i,j in product(range(3), repeat=2) if i != j))
        check("copy", abs(1-sum(p)))
        successes.append(score(p,s,q))
        ns = list(encode(s))
        ns[q] += 3
        ns[2] += 3
        print(f"{s:02b}    {LETTERS[q]}   {str(tuple(ns)):10s}",
              " ".join(f"{t:.12f}" for t in (*p,successes[-1])))

        # Reversible truth control on identical wires.
        classical_out = evolve(cut,6,"truth")
        truth.append(score(marginal(classical_out.psi),s,q))
        assert evolve(classical_out,15,"truth",True) == r
        for k in range(4):
            assert evolve(replace(cut,s=k),6,"truth").psi == classical_out.psi

        for mode in ("angular","bypass"):
            bypass = mode == "bypass"
            xout = evolve(cut,6,mode)
            check("controls", err(marginal(xout.psi), ref))
            recovered = evolve(xout,15,mode,True)
            assert replace(recovered,psi=ZERO) == r
            check("reverse", err(recovered.psi,ZERO))

            # Flip the isolated query after encoding. The launch is unchanged.
            flip = evolve(replace(cut,q=1-q),6,mode)
            check("controls", err(marginal(flip.psi), radii_reference(s,1-q)))
            # Intervene independently on the inaccessible source and memory.
            for k in range(4):
                sx = evolve(replace(cut,s=k),6,mode)
                mx = evolve(swap_cut(cut,s,k),6,mode)
                check("controls", err(marginal(sx.psi),
                                      radii_reference(k if bypass else s,q)))
                check("controls", err(marginal(mx.psi),
                                      radii_reference(s if bypass else k,q)))
                if k == (s ^ 3):
                    # For these rows use the same physical intervention for
                    # every preparation: complement S, or negate both counters.
                    sx = evolve(replace(cut,s=cut.s ^ 3),6,mode)
                    mx = evolve(replace(cut,a=(-cut.a)%MOD,b=(-cut.b)%MOD),6,mode)
                    (source_fault if bypass else source_clean).append(
                        score(marginal(sx.psi),s,q))
                    (memory_fault if bypass else memory_clean).append(
                        score(marginal(mx.psi),s,q))
        # An intervention *during* writing changes commands, not history.
        # The swap is bitwise XOR by a fixed mask and is its own inverse.
        new_s = s ^ 3
        after_three = evolve(r,3)
        hybrid = evolve(replace(after_three,s=new_s),12)
        word = [command(t,s if t < 3 else new_s,q) for t in range(15)]
        a,b,c = [word.count(i) for i in range(3)]
        check("controls", err(marginal(hybrid.psi), angular(a-c,b-c)))
        after_back = evolve(hybrid,12,inverse=True)
        undo = evolve(replace(after_back,s=after_back.s ^ 3),3,inverse=True)
        assert replace(undo,psi=ZERO)==r
        check("reverse",err(undo.psi,ZERO))
    assert sum(truth)==len(truth)
    print("angular mean",f"{sum(successes)/8:.12f}", "worst",f"{min(successes):.12f}")
    limit = (5+sqrt(5))/8
    assert min(successes) > limit
    print("best mean with dimension <= 3", f"{limit:.12f}",
          "mean gap", f"{sum(successes)/8-limit:.12f}")
    print("classical truth mean",sum(truth)/8)
    print("matched bypass, undisturbed mean", f"{sum(successes)/8:.12f}")
    print("both source bits inverted at cut, genuine mean",
          f"{sum(source_clean)/8:.12f}", "bypass mean", f"{sum(source_fault)/8:.12f}")
    print("both memory signs inverted at cut, genuine mean",
          f"{sum(memory_clean)/8:.12f}", "bypass mean", f"{sum(memory_fault)/8:.12f}")

    # Check all register settings on real basis columns and a complex input.
    for a,b in product(range(MOD),repeat=2):
        p = angular(signed(a),signed(b))
        check("reflection", abs(1-sum(p)))
        for i in range(3):
            basis = tuple(float(j == 3*i) for j in range(9))
            check("reflection",err(reflect(reflect(basis,p),p),basis))
    vec = tuple(complex(i-4,8-i) for i in range(9))
    norm = sqrt(sum(abs(z)**2 for z in vec))
    vec = tuple(z/norm for z in vec)
    for t in range(16):
        for s,q in product(range(4), range(2)):
            r = Room(t,s,q,(13*t+7*s)%MOD,(3*t+19*q)%MOD,vec)
            for mode in ("angular","bypass","truth"):
                for inv in (False,True):
                    z = tick(tick(r,mode,inv),mode,not inv)
                    assert replace(z,psi=vec)==r
                    check("arbitrary",err(z.psi,vec))
    print("all eight preparations, cut interventions and inverse checks passed")
    for k,v in maximum.items():
        print(k, "max absolute residual", format(v, ".2e"))


if __name__ == "__main__":
    main()
