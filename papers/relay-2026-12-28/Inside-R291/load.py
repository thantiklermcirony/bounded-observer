"""R291. Eight forward calls from blanks, with no preparation failures.

Exact result
------------
The unknown ordinary forward call is I or R(-chi), where R is a real
plane rotation. The known reader V_a coherently XORs the answer for
the projector onto (cos(a chi), sin(a chi)) into an answer bit. Only
V_1 costs known calls. V_0 is a basis permutation. Allow blanks, basis
permutations, basis measurements, classical randomization and finite
feedback. All trials count, with no rejected branches and no supplied
state, phase gate, signed permutation or controlled device bypass.

For chi = k pi/15 with gcd(k,15)=1, the optimal forward deadline is
eight. At that deadline the worst-case known-reader count is between
three and fourteen inclusive. The bounds on readers need not be tight.
The same circuit works throughout this class, using seven two-state
wires. Its only measurement is at the end.

Eight is necessary even with arbitrarily many known readers in a
finite circuit. The real-angle bound at k=1 is n pi/15 >= pi/2.
Every unnormalized path amplitude is an integer polynomial in cos chi
and sin chi after fixing a classical seed. An exact circuit transfers
to the small angle by a cyclotomic embedding, up to signs that do not
affect the angle bound. See the detailed argument in R290 eight.py.

Three successive questions to ONE signal
-----------------------------------------
Use a fresh blank answer for each question and leave all answers
coherent. If the signal is parallel to one of the two axes at angle
a chi, the next question at b chi gives the same axis index with
probability cos^2((b-a) chi). This follows by projecting the signal
on the new basis. Different answer paths are orthogonal because we
keep all the bits. Computing these probabilities does not require
actually reading a bit.

Start with signal zero, parallel to the angle-zero ray. Ask at +chi,
then -5 chi. Denote change of axis index by 1 and no change by 0.
Let A,B be these first two changes. Choose the third angle m chi by
the following table, and let C indicate the last change. The index j
is chosen by C in the last two columns.

    AB       m     |m+5|    j(C=0)   j(C=1)
    00       0       5         4        1
    01      -1       4         4        4
    10      -1       4         3        0
    11       1       6         0        2

All eight forward slots act on one payload wire initially zero and
distinct from the question registers. In branch j, conjugate the first 4-j
calls by X. Only permutations are controlled. The net rotation is
R(-2 j chi), or identity under the other hypothesis. Undo the entire
question circuit, including its unused work on the spare wires. Guess
identity exactly on the all-zero word.

For x=2 cos(2 chi) write T_i=2 cos(2 i chi), T_0=2, T_1=x,
T_(i+1)=x T_i-T_(i-1), and C_a(p,q)=(2+T_a)p+(2-T_a)q.
The rotation return amplitude times 128 is

  C_1(C_6(C_5(T_4,T_1),C_4(T_4,T_4)),
      C_6(C_4(T_3,T_0),C_6(T_0,T_2))).

The factors arise from the three successive binary choices and the
payload return cos(2 j chi). The exact integer calculation below gives
zero modulo x^4-x^3-4x^2+4x+1. That polynomial vanishes here because
u^4 f(u+1/u)=Phi_15(u) for u=exp(2 i chi) a primitive fifteenth root.
Identity returns the blank word with certainty.

Compilation
-----------
The answer X eigenvalue +1 sector is fixed by every reader. On the
minus sector V_a acts on the signal as the reflection I-2 Q_a. Hence
V_5=(V_1 V_0)^4 V_1. Conjugating V_a by X on the signal and flipping
the answer gives V_(-a), since the ray is then the complementary one.
For the third question swap the signal and its new answer with a spare
blank pair on branch 00. Use the one ordinary V_1 unconditionally,
using the preceding sign trick on negative branches. Undo the swap
and apply V_0 to the active pair on 00. Spare garbage stays coherent
and is undone on decoding. This costs 1+5+1 readers in each direction.

Why at most two known readers cannot suffice
--------------------------------------------
It suffices to treat k=1 by the embedding argument. Put t=tan chi,
x=t^2 and F(x)=1-28x+134x^2-92x^3+x^4. The minimal polynomial of t
is F(t^2). Indeed Im((1+i t)^15)/t factors as F(t^2) times the two
analogous polynomials for 3 and 5, which do not vanish. Adjoining i
to Q(t) gives Q(i,exp(2 i chi))=Q(zeta_60) of degree 16 by the
cyclotomic degree theorem, and t is real.

Freeze all classical coins at a seed successful for both labels.
Cut off any unreachable over-budget histories before the excess
gate, assigning arbitrary decisions there. This preserves the target
performance and makes the budgets hold at every angle.
Retain every measured result and final basis coordinate as a leaf.
The resulting vector of real unnormalized amplitudes has norm one
for all real t. On a rotation leaf with n calls and r readers the
amplitude is p(t)/(1+x)^(d/2), where d=n+2r<=12 and p is an integer
polynomial of degree at most d. For identity omit n. This follows
by multiplying [[1,t],[-t,1]] and the reader with projector numerator
[[1,t],[t,t^2]], with the corresponding positive denominators.
In particular every identity numerator has degree at most four.

At t=0 both final vectors are a single common basis leaf e. Write W
and Z for the derivatives there under identity and rotation. Norm
preservation gives W_e=Z_e=0. Their difference is a sum of at most
eight signed basis vectors, one per forward call along the unique
zero-angle path. At first order a changed coordinate follows only
zero-angle permutations and deterministic readings thereafter, even
with adaptive control. Reader derivatives are common to both labels.
Let S=supp W. Thus ||Z outside S||<=8. On e and every leaf in S the
identity numerator is nonzero as a polynomial, hence nonzero at the
target t by degree. Exact decisions require F(t^2) to divide each
of the corresponding rotation numerators over the integers.

Write the e numerator as F(x)(1+b x+a t^3+h x^2), with d its own
degree budget. Evaluating both signs of t gives

   |1+b x+h x^2| <= M(x) = (1+x)^6/|F(x)|.

At x=3 this is 16/5, so b+3h is -1 or 0. At x=6 it is below 9,
forcing h=0 since 1+6(b+3h)+18h would otherwise have magnitude
at least 13. For b=0, x=1/2 requires d>=11 by the sharper bound
with exponent d/2. For b=-1, x=3 requires d>=12. Expanding the
unit norm to second order yields ||Z||^2=d+56-2b. Consequently
||Z on S||^2 >= 3 or 6, respectively.

For the S leaves write the odd numerator parts as t F(x)(u+x v)
with u=Z on S. Average the squared norms at both signs of t, using
the common upper bound 12 on the leaf budgets. Retaining only the
even e and odd S terms yields

   ||u+x v||^2 <= (M(x)^2-(1+b x)^2)/x.

At x=1/2 and 3 the norm bounds are respectively below 1.09 and 1.76
for b=0, or 1.64 and 1.45 for b=-1. Since
5u=6(u+v/2)-(u+3v), these imply ||u||^2 < 3 or < 6 respectively,
a contradiction. The exact rational inequalities are checked below.
This argument allows arbitrary finite memory and variable stopping
times under both worst-case budgets.

What the older herald costs
---------------------------
In R290 eight.py one independent herald attempt costs one reader
and succeeds with q=2 cos^2(chi) sin^2(chi). With at most m attempts
the failure rate is f=(1-q)^m, and the expected total reader bill
is (1-f)(1/q+22), including all failed starts. Worst case is m+22.
After a total failure, a blind fair guess has error f/2. A better
fallback spends the same eight forward calls as the successful branch
on two independent blanks, seven on one and one on the other. Guess
identity only on two zeros. For k=1 its equal-prior error is
f cos^2(chi) cos^2(7 chi)/2. This fallback is optimal without readers
at that deadline by the separate first-deadline argument in R291.
The deterministic construction above removes this tail entirely.
These are exact model calculations, not noisy-device guarantees.
"""

from fractions import Fraction
from math import comb, cos, gcd, log, log1p, pi, sin


THIRD = (0, -1, -1, 1)
INDEX = (4, 1, 4, 4, 3, 0, 0, 2)


def add(a, b):
    return [x+y for x, y in zip(a, b)]


def sub(a, b):
    return [x-y for x, y in zip(a, b)]


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def certificate():
    f = [1, 4, -4, -1, 1]

    def product(a, b):
        p = mul(a, b)
        for i in (6, 5, 4):
            for j in range(4):
                p[i-4+j] -= p[i]*f[j]
        return p[:4]

    t = [[2, 0, 0, 0], [0, 1, 0, 0]]
    while len(t) <= 6:
        t.append(sub(product(t[1], t[-1]), t[-2]))

    def mix(i, a, b):
        return add(product(add(t[0], t[i]), a), product(sub(t[0], t[i]), b))

    q = [mix(5+m, t[INDEX[2*i]], t[INDEX[2*i+1]]) for i, m in enumerate(THIRD)]
    assert mix(1, mix(6, q[0], q[1]), mix(6, q[2], q[3])) == [0]*4
    phi, p = [0]*9, [1]
    for j, coeff in enumerate(f):
        for i, x in enumerate(p):
            phi[4-j+i] += coeff*x
        p = mul(p, [1, 0, 1])

    def unity(n):
        return [-1]+[0]*(n-1)+[1]

    assert mul(mul(phi, unity(3)), unity(5)) == mul(unity(15), unity(1))


def obstruction():
    def imaginary(n):
        return [(-1)**j*comb(n, 2*j+1) for j in range((n+1)//2)]

    assert mul(mul(imaginary(3), imaginary(5)), [1, -28, 134, -92, 1]) == imaginary(15)

    def f(x):
        return abs(1-28*x+134*x*x-92*x**3+x**4)

    def M(x):
        return Fraction((1+x)**6, f(x))

    half = Fraction(1, 2)
    assert M(3) == Fraction(16, 5) and M(6) < 9
    assert f(half)**2 > (1+half)**10 and (2*f(3))**2 > 4**11
    for b, left, right, minimum in [(0, 109, 176, 3), (-1, 164, 145, 6)]:
        for x, cap in [(half, left), (3, right)]:
            assert (M(x)**2-(1+b*x)**2)/x < Fraction(cap, 100)**2
        assert Fraction(6*left+right, 500)**2 < minimum


# The three answers are stored as actual XOR answers. A yes answer
# means parallel, so an initial zero signal would give a 1 at angle 0.
A, B, C, SIGNAL, PAYLOAD, SPARE1, SPARE2 = 64, 32, 16, 8, 4, 2, 1


def prefix(i):
    a, b = int(bool(i & A)), int(bool(i & B))
    return 2*(1-a)+(a ^ b)


def index(i):
    last = int(bool(i & B)) ^ int(bool(i & C))
    return INDEX[2*prefix(i)+last]


def permutation(action):
    p = [action(i) for i in range(128)]
    assert all(p[p[i]] == i for i in range(128))
    return ("P", p)


def flip(bit, condition=lambda i: True):
    return permutation(lambda i: i ^ bit if condition(i) else i)


def exchange(i):
    if prefix(i):
        return i
    for a, b in [(SIGNAL, SPARE1), (C, SPARE2)]:
        if bool(i & a) != bool(i & b):
            i ^= a | b
    return i


def prepare():
    question = lambda bit: ("Q", bit)
    p0 = lambda bit: flip(bit, lambda i: not i & SIGNAL)
    gates = [question(A), flip(SIGNAL)]
    gates += [question(B), p0(B)]*4 + [question(B), flip(SIGNAL), flip(B)]
    swap = permutation(exchange)
    negative = lambda i: THIRD[prefix(i)] < 0
    turn = flip(SIGNAL, negative)
    gates += [swap, turn, question(C), turn, flip(C, negative), swap,
              flip(C, lambda i: prefix(i) == 0 and not i & SIGNAL)]
    assert sum(g[0] == "Q" for g in gates) == 7
    return gates


def apply(v, gate, c, s):
    kind, payload = gate
    if kind == "P":
        return [v[j] for j in payload]
    w = v.copy()
    if kind == "U":
        for i in range(len(v)):
            if not i & PAYLOAD:
                j = i | PAYLOAD
                w[i], w[j] = c*v[i]+s*v[j], c*v[j]-s*v[i]
        return w
    assert kind == "Q"
    for i in range(len(v)):
        if i & (SIGNAL | payload):
            continue
        a, b, d = i | SIGNAL, i | payload, i | SIGNAL | payload
        delta = c*(v[b]-v[i])+s*(v[d]-v[a])
        w[i] += c*delta
        w[a] += s*delta
        w[b] -= c*delta
        w[d] -= s*delta
    return w


def replay(k):
    chi = k*pi/15
    c, s = cos(chi), sin(chi)
    program = prepare()
    v = [1.] + [0.]*127
    for gate in program:
        v = apply(v, gate, c, s)
    for i in range(8):
        pr = sum(a*a for a in v[16*i:16*i+16])
        ab = prefix(16*i)
        changes = [ab >> 1, ab & 1, ((i >> 1) ^ i) & 1]
        expected = 1.
        for change, angle in zip(changes, (1, 6, THIRD[ab]+5)):
            expected *= (sin if change else cos)(angle*chi)**2
        assert abs(pr-expected) < 1e-13
    results = []
    for rotate in (False, True):
        w = v.copy()
        for step in range(8):
            turn = flip(PAYLOAD, lambda i: step < 4-index(i))
            w = apply(w, turn, c, s)
            w = apply(w, ("U", None), c if rotate else 1., s if rotate else 0.)
            w = apply(w, turn, c, s)
        for gate in reversed(program):
            w = apply(w, gate, c, s)
        assert abs(sum(a*a for a in w)-1) < 1e-12
        assert abs(w[0]-int(not rotate)) < 1e-13
        results.append(w[0]**2)
    return results


def bill():
    chi = pi/15
    q = 2*cos(chi)**2*sin(chi)**2
    bare = cos(chi)**2*cos(7*chi)**2/2
    print("At pi/15 the old herald succeeds with probability %.9f per attempt." % q)
    print("Error target     cap m    worst Q    mean Q    unconditional error")
    for exponent in (3, 6, 9, 12):
        target = 10.**(-exponent)
        m = int(log(target/bare)/log1p(-q))+1
        fails = (1-q)**m
        assert fails*bare <= target < fails*bare/(1-q)
        print("1e-%-2d           %4d      %4d     %6.3f      %.5e"
              % (exponent, m, m+22, (1-fails)*(1/q+22), fails*bare))


if __name__ == "__main__":
    certificate()
    obstruction()
    print("Exact cancellation and two-reader obstruction inequalities verified.")
    print("No herald. Eight forward calls, fourteen known readers, seven bits.")
    print(" k   Pr(zeros|I)   Pr(zeros|rotation)")
    for k in range(1, 15):
        if gcd(k, 15) == 1:
            p0, p1 = replay(k)
            print("%2d   %.9f   %.9f" % (k, p0, p1))
    bill()
