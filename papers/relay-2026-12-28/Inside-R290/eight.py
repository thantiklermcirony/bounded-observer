"""R290. Eight calls, exactly, at every primitive angle k pi/15.

Model
-----
The ordinary unknown forward call is I or R(-chi), fixed throughout,
with R(x)=[[cos x,-sin x],[sin x,cos x]]. The known coherent reader
is (I-Q) tensor I + Q tensor X, Q the projector on (cos chi,sin chi).
P is the zero projector |0><0|, so its canonical reader is a basis
permutation. Allow zero wires, reversible basis permutations, basis
measurements, classical coins and finite feedback, with a positive
preparation herald before any call. Every branch after a call must
give a decision. There is no controlled bypass of the unknown gate.

The same finite program works at all eight residues k=1,2,4,7,8,11,13,14
in 0<chi<pi. It does not load chi as an analog rotation. These are all
positive projective angles mod pi in the conjugacy class. Identifying
opposite orientations gives the four acute representatives 1,2,4,7.

Why seven cannot work
---------------------
For k=1 the angular separation per call is at most pi/15. Indeed the
real overlap between a state and its rotated version, including any
untouched memory, is cos(pi/15). Purify the strategy and compare
successive replacements, one call at a time. Common isometries preserve
angles and the triangle inequality bounds the total angle by n pi/15.
Classically stopped branches can be padded by identity on both sides.
Disjoint decisions would require orthogonal final states, impossible
for n<=7. A successful pre-call preparation is the same on both sides.

To transfer an exact protocol from any primitive k to this small angle,
freeze a classical seed with positive herald probability. On a fixed
refined measurement path all unnormalized amplitudes are polynomials
with integer coefficients in cos chi and sin chi. Vanishing probabilities
force every contributing path amplitude to vanish. Signs of the entire
unknown gate are immaterial since each path uses a definite number of
calls. Replace even k by k+15 if necessary. Now k is coprime to 60.
With z=exp(2 pi i/60) and l inverse to k modulo 60, the cyclotomic
automorphism z -> z^l maps cos chi to cos(pi/15) and sin chi to
(-1)^((l-1)/2) sin(pi/15) since i=z^15. Both resulting real rotations
have the same angular bound. All zero amplitudes remain zero, and any
nonzero preparation path stays nonzero. Thus seven calls fail throughout
the class. This is a restriction on the alphabet. Arbitrary continuous
controls would invalidate the polynomial step.

The eight-call circuit
----------------------
Start a zero signal and zero answer, use the known Q reader, and herald
signal one. The answer is proportional to (-cs,cs) for c=cos chi,
s=sin chi. Success probability 2 c^2 s^2 is positive. Keep this minus
register for the entire circuit and reset the known signal by X. It
returns unchanged up to an irrelevant phase. The circuit uses six
two-level wires, three label bits, a payload, a scratch and the minus.
They may all be encoded in degenerate charge levels.

Prepare the three label bits by the real rotations below, from zero.
The first two both use R(2 chi). The last uses R(2 r chi) conditioned
on the first two bits. In each row j0 and j1 denote a query index
selected by the third bit.

    prefix    r    a=rotation multiple mod 15     j0    j1
      00     -4                7                    1     4
      01      1                2                    4     0
      10      2                4                    2     4
      11     -5                5                    3     1

Only the squared amplitudes are reduced mod 15. Invert the actual
preparation circuit when decoding. All these rotations are compiled
from (I-2Q)(I-2P)=R(2 chi). The minus answer turns the canonical XOR
into a sign reflection. A conditionally enabled Q sign is implemented
by computing the answer into scratch, flipping the minus wire on the
joint condition, then using the Q reader again to clear the scratch.
Conditional P signs are basis permutations against the same minus.
Conjugation by X reverses a rotation. In five layers for the third bit
one rotation is always enabled and the other four sometimes are.
There are 11 known Q uses to prepare and 11 to unprepare, in addition
to the one successful herald attempt. Failed herald attempts are extra.

With the label unchanged, use all eight forward calls on a fresh zero
payload. In branch j, conjugate the first 4-j of them by X. Under the
rotation alternative the net action is R(-2j chi). Under I it is I.
Invert the label preparation and guess I exactly when the three label
bits AND payload are all zero. Identity returns there with certainty.
For the rotation the amplitude is E cos(2 j chi) with the expectation
over the prepared label weights. There is no intermediate measurement
of these labels, and no postselection after the herald.

Integer certificate of the cancellation
----------------------------------------
Put x=2 cos(2 chi), T_i=2 cos(2i chi), with T_0=2, T_1=x and
T_(i+1)=x T_i-T_(i-1). An R(a chi) choice has probabilities
(2+T_a)/4 and (2-T_a)/4. Write C_a(b,c)=(2+T_a)b+(2-T_a)c.
The return amplitude multiplied by 128 is the following polynomial.

    C_2( C_2(C_7(T_1,T_4), C_2(T_4,T_0)),
         C_2(C_4(T_2,T_4), C_5(T_3,T_1)) )

It is divisible over the integers by f=x^4-x^3-4x^2+4x+1. Indeed the
quotient in ascending order is

    [0,-64,-64,64,68,-20,-31,-6,9,6,-1,-1].

For a primitive fifteenth root u=exp(2 i chi), u^4 f(u+1/u)=Phi_15(u).
The factorization is checked below by ordinary polynomial multiplication.
Hence the amplitude vanishes identically on all these angles. The
floating-point replay exercises the actual programmed gates separately.
No robustness or optimal known-reader gate count is claimed.
"""

from math import cos, gcd, pi, sin, sqrt


POWERS = (-4, 1, 2, -5)
INDEX = (1, 4, 4, 0, 2, 4, 3, 1)


def add(a, b):
    p = [0]*max(len(a), len(b))
    for v in (a, b):
        for j, x in enumerate(v):
            p[j] += x
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def mul(a, b):
    p = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            p[i+j] += x*y
    return p


def certificate():
    t = [[2], [0, 1]]
    for _ in range(2, 8):
        t.append(add([0]+t[-1], [-x for x in t[-2]]))
    def mix(a, b, c):
        return add(mul(add([2], t[a]), b), mul(add([2], [-x for x in t[a]]), c))
    third = []
    for row, r in enumerate(POWERS):
        a = min(2*r % 15, -2*r % 15)
        third.append(mix(a, t[INDEX[2*row]], t[INDEX[2*row+1]]))
    numerator = mix(2, mix(2, *third[:2]), mix(2, *third[2:]))
    f = [1, 4, -4, -1, 1]
    quotient = [0, -64, -64, 64, 68, -20, -31, -6, 9, 6, -1, -1]
    assert numerator == mul(f, quotient)
    phi = [0]
    power = [1]
    for i, coeff in enumerate(f):
        phi = add(phi, [0]*(4-i)+[coeff*x for x in power])
        power = mul(power, [1, 0, 1])
    def unity(n):
        return [-1]+[0]*(n-1)+[1]
    assert mul(mul(phi, unity(3)), unity(5)) == mul(unity(15), unity(1))
    # The eight real embeddings represented by units mod 60 up to sign.
    angles = [(((-1)**((l-1)//2))*l) % 30 for l in range(1, 30) if gcd(l, 60) == 1]
    residues = sorted(a % 15 for a in angles)
    assert residues == [k for k in range(1, 15) if gcd(k, 15) == 1]
    return sorted(angles), residues


# Bit masks, ordered as the three labels followed by payload, scratch,
# minus. Gates are basis permutations, canonical Q readers or the call.
A, B, C, DATA, TEMP, MINUS = 32, 16, 8, 4, 2, 1


def flip(mask, predicate):
    perm = tuple(x ^ mask if predicate(x) else x for x in range(64))
    assert all(perm[perm[i]] == i for i in range(64))
    return ("perm", perm)


def prepare():
    gates = []
    for bit in (A, B):
        gates.append(flip(MINUS, lambda x: not x & bit))
        gates.append(("Q", bit, MINUS))
    for layer in range(1, 6):
        def active(x):
            return abs(POWERS[x >> 4]) >= layer
        reverse = flip(C, lambda x: active(x) and POWERS[x >> 4] < 0)
        gates.append(reverse)
        gates.append(flip(MINUS, lambda x: active(x) and not x & C))
        if layer == 1:
            gates.append(("Q", C, MINUS))
        else:
            gates.extend([("Q", C, TEMP),
                          flip(MINUS, lambda x: active(x) and x & TEMP),
                          ("Q", C, TEMP)])
        gates.append(reverse)
    assert sum(g[0] == "Q" for g in gates) == 11
    return gates


def apply(v, gate, c, s):
    if gate[0] == "perm":
        return [v[i] for i in gate[1]]
    if gate[0] == "query":
        w = v.copy()
        for x in range(64):
            if not x & DATA:
                a, b = v[x], v[x+DATA]
                w[x], w[x+DATA] = c*a+s*b, -s*a+c*b
        return w
    kind, bit, answer = gate
    assert kind == "Q"
    w = v.copy()
    for x in range(64):
        if x & (bit | answer):
            continue
        delta = c*(v[x+answer]-v[x]) + s*(v[x+answer+bit]-v[x+bit])
        for mask, coeff in ((0, c), (bit, s), (answer, -c), (answer+bit, -s)):
            w[x+mask] += coeff*delta
    return w


def replay(k):
    c, s = cos(k*pi/15), sin(k*pi/15)
    v = apply([1.]+[0.]*63, ("Q", TEMP, MINUS), c, s)
    success = sum(a*a for i, a in enumerate(v) if i & TEMP)
    assert abs(success-2*c*c*s*s) < 1e-13 and success > 0
    v = [v[i+TEMP]/sqrt(success) if not i & TEMP else 0. for i in range(64)]
    gates = prepare()
    for gate in gates:
        v = apply(v, gate, c, s)
    for i in range(8):
        p = (i >> 1)
        n = p.bit_count()
        spin = 2*POWERS[p]*k*pi/15
        expected = cos(2*k*pi/15)**(4-2*n)*sin(2*k*pi/15)**(2*n)
        expected *= (sin(spin) if i % 2 else cos(spin))**2
        assert abs(sum(a*a for a in v[8*i:8*i+8])-expected) < 1e-13
    values = []
    for rotate in (False, True):
        state = v.copy()
        for j in range(8):
            xgate = flip(DATA, lambda x: j < 4-INDEX[x >> 3])
            state = apply(state, xgate, c, s)
            state = apply(state, ("query",), c if rotate else 1., s if rotate else 0.)
            state = apply(state, xgate, c, s)
        for gate in reversed(gates):
            state = apply(state, gate, c, s)
        assert abs(sum(x*x for x in state)-1) < 1e-12
        assert all(abs(x) < 1e-13 for i, x in enumerate(state) if i & TEMP)
        assert all(abs(state[i]+state[i+1]) < 1e-13 for i in range(0, 64, 2))
        p_zero = sum(x*x for i, x in enumerate(state) if i >> 2 == 0)
        assert abs(p_zero-int(not rotate)) < 1e-12
        values.append(p_zero)
    return success, values


if __name__ == "__main__":
    exponents, residues = certificate()
    print("Exact integer cancellation and cyclotomic factorization verified.")
    print("Conjugate rotations in units of pi/15 modulo 30:", *exponents)
    for k in set(exponents).difference(residues):
        replay(k)
    print("Known Q uses are 1 per herald attempt plus 22 after success.")
    print("Eight forward calls. Projective representatives in units of pi/15.")
    print(" k   herald rate    Pr(zeros|I)  Pr(zeros|rotation)")
    for value in residues:
        rate, (p0, p1) = replay(value)
        print(f"{value:2}   {rate:.9f}   {p0:.9f}   {p1:.9f}")
