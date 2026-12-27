"""R291. Sharp equal-prior success with seven turns and one known reader.

Use blank bits, computational measurements, reversible permutations,
classical coins and finite feedback. The fixed schedule has seven
ordinary forward calls, I or [[c,s],[-s,c]], and one known coherent
XOR of the projector onto (c,s). Here chi=pi/15, c=cos chi, s=sin chi.
No postselection, supplied superposition or extra quantum gate.

Write p=c^2, b=s^2, d=cs, C=cos(7 chi), S=sin(7 chi), and

    A = (C p - S b)^2 + 2 C^2 d^2.

The minimum equal-prior error is (b^2 + A)/2. A three-bit circuit
with the reader FIRST attains it. A reader at any other fixed
position gives strictly worse performance.

Construction
------------
Use the reader on two zeros. In the first four words the amplitudes
are phi=(b,p,-d,d). At every unknown call pair p with b, directing
the positive sine contribution from p into b. Pair the two d words
with separate blanks and pair the remaining blanks together. Each
oriented matching is a permutation to ordered consecutive pairs,
an ordinary call on the low bit and the inverse permutation. Guess I
on the p and both d words only. I is missed with probability b^2,
and rotation is missed with probability A. There is no preparation
failure or coherent bypass.

Why arbitrary width cannot help
-------------------------------
Fix the classical coins. Store every measurement result coherently
in a new blank and retain discarded wires. Basis feedback becomes
controlled permutations. Conditional choices of gate wires are routed
by permutations. Grant a separate final decision at each full basis
coordinate, which only helps. Identity ends at a column phi of the
known reader up to permutations. Its four nonzero entries have the
form (b,p,-d,d) up to the order of the two signed entries. Denote
the corresponding coordinates by B, P, D1, D2. For every column the
other column with positive p at B has entries (p,b,d,-d) in that order.

Move all known gates to the input by conjugating each rotation by
the subsequent known circuit. Thus psi under rotation is obtained
from phi by U_i=cI+sJ_i in chronological order i=1,...,7. Each J_i
is real skew orthogonal and J_i^2=-I. Put v_i=J_i phi. In the frame
just after the known reader, up to a common final permutation,

* after-reader J_i are arbitrary oriented basis matchings,
* before-reader J_i are those matchings conjugated by the XOR reader.
  Thus before-reader v_i is a signed column of that reader.

In particular (v_i)_B is at most d unless it is exactly p. If it is
p, a before-reader v_i is the unique column (p,b,d,-d). An after-reader
J_i then has J_i e_P=e_B, J_i e_B=-e_P whenever its own (v_i)_B=p.
These statements hold for every initial signal and answer bit.

For a competitor no worse than the construction, all three P,D1,D2
coordinates must be assigned to I, since even d^2>b^2+A. Assigning B
also to I would cost at least C^2>b^2+A in summed errors. Indeed
alpha=<phi,psi> is at least C by the real-angle triangle inequality
since each U_i turns every unit vector by chi. Therefore B is assigned
to rotation, and the psi weight on P,D1,D2 is at most A. This gives

    C <= alpha <= sqrt(A)+b < .108,
    psi_B >= (C-sqrt(A))/b > .92.

The last six turns imply <U_1 phi,psi> >= cos(6 chi), hence

    <v_1,psi> >= (cos(6 chi)-.108 c)/s > .97.

Thus ||v_1-psi||<sqrt(.06)<.25. We must have (v_1)_B=p.

For every consecutive pair put g=<v_i,v_(i+1)>. The angle between
phi and U_(i+1) U_i phi has cosine c^2-s^2 g. All remaining five
turns cost at most 5 chi together, by applying the triangle inequality
to the product with this two-turn block kept intact. If g<=1-d^2,
the final overlap is at least

    cos(5 chi + arccos(c^2-s^2(1-d^2))) > .108.

Contradiction. Since (p-d)^2>2d^2, the consecutive vectors cannot
drop from p to at most d at B. So every (v_i)_B=p. A transition
from a before-reader to an after-reader slot is now impossible.
Indeed on P,B the overlap of their two v vectors is p^2-b^2. The
remaining overlap vanishes since the first vector there is minus
the d part of phi, and the second is orthogonal to that part by
skew symmetry and invariance of the P,B plane. Hence g=p^2-b^2,
strictly below 1-d^2.

If all seven calls precede the reader, all v_i equal the same column
v. The common plane gives psi=C phi+S v, supported on the original
four words. Its P amplitude is C p + S b, alone too large.
If all seven follow the reader, the common P,B plane gives P amplitude
C p - S b. In the orthogonal complement, the original d part of norm
sqrt(2)d turns through at most 7 chi. Its projection back onto the d
words has squared norm at least 2 C^2 d^2. This proves the bound.

The proof uses the actual computational decision and the restrictions
on gates. A free arbitrary final measurement is a different problem.
The checks below certify strict numerical margins with rationals,
exhaust all three-bit matching directions at the reader, and replay
both labels using the actual computational ordering.
"""

from fractions import Fraction as F
from math import cos, factorial, pi, sin


def margins():
    # Machin's identity and alternating bounds for 0 < x < 1.
    def atan_inv(q, terms):
        return sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(terms))

    lo = 16*atan_inv(5, 8)-4*atan_inv(239, 5)
    hi = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    assert F("3.14159265") < lo < hi < F("3.14159266")

    def series(x, offset, terms):
        return sum((-1)**i*x**(2*i+offset)/factorial(2*i+offset)
                   for i in range(terms))

    def trig(n, offset, lower, upper):
        x, y = n*lo/15, n*hi/15
        if not offset:
            x, y = y, x
        a, b = F(lower), F(upper)
        assert a < series(x, offset, 8) < series(y, offset, 9) < b
        return a, b

    c, ch = trig(1, 0, ".978147", ".978148")
    s, sh = trig(1, 1, ".207911", ".207912")
    C, Ch = trig(7, 0, ".104528", ".104529")
    S, Sh = trig(7, 1, ".994521", ".994522")
    c6, _ = trig(6, 0, ".309016", ".309017")
    p, ph, b, bh, d, dh = c*c, ch*ch, s*s, sh*sh, c*s, ch*sh
    a, cap = F(".0645"), F(".108")
    assert C*p-Sh*bh > 0
    assert (Ch*ph-S*b)**2 + 2*Ch**2*dh**2 < a*a
    assert bh*bh+a*a < min(C*C, d*d)
    assert a+bh < cap and C-a > F(".92")*bh
    assert c6-cap*ch > F(".97")*sh
    assert F(".92")-F(".25") > dh
    assert (p-dh)**2 > 2*dh**2 and ph*ph-b*b < 1-dh**2
    assert C*p+S*b > a
    # cos(5 chi)=1/2. Square after checking the positive sign.
    z = p-bh*(1-d*d)
    assert z > 2*cap and (z-2*cap)**2 > 3*(1-z*z)


def matchings(indices):
    if not indices:
        yield ()
        return
    a, rest = indices[0], indices[1:]
    for i, b in enumerate(rest):
        for pairs in matchings(rest[:i]+rest[i+1:]):
            for pair in [(a, b), (b, a)]:
                yield (pair,)+pairs


def turn(v, pairs, c, s):
    order = [i for pair in pairs for i in pair]
    assert sorted(order) == list(range(len(v)))
    tmp = [v[i] for i in order]
    w = v.copy()
    for i in range(0, len(v), 2):
        a, b = tmp[i:i+2]
        w[order[i]], w[order[i+1]] = c*a+s*b, c*b-s*a
    return w


def reader(v, c, s):
    # Canonical XOR on the low two bits, signal before answer.
    w = v.copy()
    for i in (0, 4):
        delta = c*(v[i+1]-v[i])+s*(v[i+3]-v[i+2])
        for j, scale in enumerate((c, -c, s, -s)):
            w[i+j] += scale*delta
    return w


def directions(c, s):
    p, b, d = c*c, s*s, c*s
    count = 0
    for start in range(4):
        e = [float(i == start) for i in range(8)]
        phi = reader(e, c, s)
        B = next(i for i, x in enumerate(phi) if abs(x-b) < 1e-14)
        P = next(i for i, x in enumerate(phi) if abs(x-p) < 1e-14)
        v = [-x for x in phi]
        v[B], v[P] = p, b
        seen = [0, 0]
        for pairs in matchings(list(range(8))):
            count += 1
            pre = reader(turn(e, pairs, 0., 1.), c, s)
            post = turn(phi, pairs, 0., 1.)
            for j, u in enumerate((pre, post)):
                if u[B] <= d+1e-14:
                    continue
                seen[j] += 1
                assert abs(u[B]-p) < 1e-14
                if j == 0:
                    assert max(abs(x-y) for x, y in zip(u, v)) < 1e-14
                else:
                    assert (B, P) in pairs
                    assert abs(sum(x*y for x, y in zip(u, v))-(p*p-b*b)) < 1e-14
        assert seen == [120, 120]
    assert count == 4*1680
    return count


def circuit():
    chi = pi/15
    c, s, C, S = cos(chi), sin(chi), cos(7*chi), sin(7*chi)
    p, b, d = c*c, s*s, c*s
    A = (C*p-S*b)**2+2*C*C*d*d
    pairs = ((0, 1), (2, 4), (3, 5), (6, 7))
    errors = []
    for rotate in (False, True):
        v = reader([1.]+[0.]*7, c, s)
        for _ in range(7):
            v = turn(v, pairs, c if rotate else 1., s if rotate else 0.)
        assert abs(sum(x*x for x in v)-1) < 1e-14
        errors.append(sum(x*x for i, x in enumerate(v)
                          if (i in (1, 2, 3)) == rotate))
    assert abs(errors[0]-b*b) < 1e-14 and abs(errors[1]-A) < 1e-14
    print("Rational margins certified. Matching and input cases", directions(c, s))
    print("Seven turns, one reader first, three bits, no herald.")
    print("Identity error %.12f  rotation error %.12f" % tuple(errors))
    print("Optimal equal-prior success %.12f" % (1-sum(errors)/2))


if __name__ == "__main__":
    margins()
    circuit()
