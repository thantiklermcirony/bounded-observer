"""R290. Exactly twelve bare calls at every primitive angle k pi/15.

Alphabet
--------
Distinguish I from the ordinary forward gate [[c,s],[-s,c]] with
c = cos(chi), s = sin(chi), gcd(k,15) = 1 and chi = k pi/15.
Allow zero wires, basis permutations, computational measurements,
classical randomness and finite feedback. There is no coherent Q
reader, supplied superposition, signed permutation or other extra gate.
Each branch after a call must decide. The deadline is worst case.

Upper bound
-----------
The table below is a circuit on three bits, starting at label zero.
At tick j the four entries pair labels i=0,1,2,3 with labels
v=3+abs(entry). A positive entry gives J_j |i> = |v>, a negative
one gives J_j |i> = -|v>, and J_j^2 = -I. This sign only orders the
two labels within a pair. For positive entries put (v,i) on consecutive
labels in that order, otherwise put (i,v). Call on the low bit then
undo the permutation. Every tick is a genuine call on the entire space.

Set t = tan(chi). Under rotation the resulting gate is c(I+t J_j).
Multiplying the twelve integer polynomial matrices gives return
amplitude c^12 f(t) with

    f(t) = 1 - 28 t^2 + 134 t^4 - 92 t^6 + t^8.

This vanishes at every stated angle. Indeed Im((1+i t)^15)/t is
f(t) times the analogous factors for powers 3 and 5. Neither lower
factor vanishes. Identity returns label zero with certainty. Read
whether the final label is zero. No postselection or reader is used.

Lower bound, the return amplitude
---------------------------------
Fix a random seed successful for both hypotheses. Under identity take
the unique basis transcript up to its decision, with T calls. Coherently
copy computational readings to fresh wires, retain discarded wires and
use reversible controlled permutations. Off the selected transcript
pad as needed for these T ordinary calls. This dilation need only
preserve the selected path, since frozen history bits exclude reentry.
It ends with a particular basis state under identity, impossible under
rotation for an exact decision. Undo the known cumulative permutations
in the description. Each call then becomes I or c(I+t J_j) for some
oriented perfect matching J_j, on an arbitrarily large common space.
The starting and identity final basis vector is e.

Write p(t) for the e-to-e amplitude after dropping c^T. Its coefficient
at degree h sums the signed returns from selecting h of the T matchings
in chronological order. Each contributes 0 or +/-1. Thus p(0)=1,
p'(0)=0 and |[t^h]p| <= binom(T,h). Also |p(t)| <= (1+t^2)^(T/2)
for every real t. Since Q(t,i)=Q(i,exp(2i chi))=Q(zeta_60) at the
target, the real number t has degree phi(60)/2=8. Hence the monic
polynomial f divides p over the integers. This uses the cyclotomic
degree theorem.

For T<=11 this forces p=f(1+b t^2+a t^3). Degree eight gives
|1-92 b| <= binom(T,8), so T<=10 forces b=0. But at t^2=1/2,
f=145/16 exceeds (3/2)^5. For T=11 we have b in {-1,0,1}.
Taking the sign of t with a t^3 >= 0 rules out b=1 there too.

Lower bound, the eleven-call case
---------------------------------
Let v_j=J_j e. Skew symmetry gives

    -28+b = -sum_{i<j} <v_i,v_j> = (11 - ||sum v_j||^2)/2.

The nonzero absolute coordinates of sum v_j have sum at most eleven
and sum of squares 67-2b. Enumerating integer partitions gives only
(8,2,1) for b=-1 and (8,1,1,1) for b=0. Each uses all eleven units,
so no signs cancel. Eight main ticks pair e with the same basis label
h. Call the remaining three exceptional ticks A,B,C in time order.
At an exceptional tick i the labels x_i and y_i paired to e and h
are distinct and outside the plane span(e,h). Every main tick preserves
that plane and its orthogonal complement. Ignore signs when counting
possible returns, which only increases the upper bound.

At degree four, terms with exactly one exception cannot return.
The number left is at most

    binom(8,4) + 3 binom(8,2) + 8 = 162.

We now count guaranteed zeros among these 162. Choose two exceptions
i,j with x_i != x_j and let l,k,r count main ticks before, between and
after them. Ignore the unselected third exception. For the two remaining
selected main ticks, both before or both after gives zero. If both
are between, regard a possible return u<v as an edge of a graph on
the k internal ticks. It requires J_u x_i and J_v x_j to have the
same underlying label. A triangle u<v<w would then force J_v x_i
and J_v x_j to coincide, impossible. Hence there are at most floor(k^2/4)
edges. Indeed the degree sum across each edge is at most k, so summing
and applying Cauchy gives 4 |E|^2/k <= k |E| when k>0. This loses

    base(l,k,r) = binom(l,2)+binom(r,2)+binom(k,2)-floor(k^2/4)

terms. For l+k+r=8 this is strictly positive. For b=-1 at least
one such distinct pair exists and the required coefficient 134-28b
is the full 162, a contradiction.

For b=0 all x labels are distinct. Count additional losses for a pair.
For AB also assign the three-exception terms whose one selected main
tick lies between A and B to this pair. For BC do the same, reversing
time in the count, which preserves returns. These assignments are
disjoint. For the outer pair AC assign none. Let z=1 for an assigned
pair, z=0 otherwise.

* If y_i != y_j, a main tick before and one after always fails,
  losing l r. For each internal u a term selecting u and a later
  exterior main tick can return only if J_u x_i has label y_j.
  In that case the assigned three-exception term fails, since j
  sends the path to h and the third exception cannot return h to e.
  If the label differs, all r of these two-exception terms fail.
  Thus lose at least l r + k min(z,r).
* If y_i = y_j, whenever J_u x_i has label y_j the l choices of
  one earlier exterior main tick and u all fail, since a return
  would require J_u x_j to have the same label y_i. The assigned
  three-exception term also fails. Otherwise all r later choices
  fail. This loses at least k min(l+z,r).

These losses involve different terms from base. Add the smaller bound
to base and sum over the three pairs. The 165 placements of eight main
ticks in the four gaps around A,B,C give a minimum loss of 32 below.
The coefficient is therefore at most 130, short of the required 134.
This rules out eleven calls, with no bound on the number of wires.
"""

from itertools import product
from math import comb, cos, gcd, pi, sin


TABLE = (
    (2, 4, -3, 1),
    (1, -2, 3, -4),
    (1, -2, -4, -3),
    (1, 3, 2, 4),
    (2, -1, -4, 3),
    (1, -2, -3, -4),
    (1, -3, 2, -4),
    (3, -1, -4, -2),
    (-3, -1, 4, 2),
    (1, 2, -3, -4),
    (1, 4, 3, 2),
    (1, -4, -2, -3),
)
F = [1, 0, -28, 0, 134, 0, -92, 0, 1]


def ordered_pairs(row):
    pairs = []
    for i, entry in enumerate(row):
        v = 3 + abs(entry)
        pairs.append((v, i) if entry > 0 else (i, v))
    assert sorted(k for pair in pairs for k in pair) == list(range(8))
    return pairs


def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def imag(m):
    return [(-1)**(i//2)*comb(m, i+1) if i % 2 == 0 else 0
            for i in range(m)]


def circuit():
    assert multiply(multiply(imag(3), imag(5)), F) == imag(15)
    # All eight amplitudes as polynomials in ascending powers.
    polys = [[int(i == 0)] for i in range(8)]
    for row in TABLE:
        for a, b in ordered_pairs(row):
            x, y = polys[a], polys[b]
            polys[a] = [u + v for u, v in zip(x + [0], [0] + y)]
            polys[b] = [v - u for v, u in zip(y + [0], [0] + x)]
    assert polys[0] == F + [0]*4
    norm = list(map(sum, zip(*(multiply(p, p) for p in polys))))
    assert norm == [comb(12, i//2) if i % 2 == 0 else 0 for i in range(25)]
    print("12 ordinary calls on three bits, exact return coefficients", polys[0])

    # Independent forward call in the permuted computational ordering.
    residuals = []
    for k in range(15):
        if k and gcd(k, 15) != 1:
            continue
        chi = k*pi/15
        c, s = cos(chi), sin(chi)
        v = [1.] + [0.]*7
        for row in TABLE:
            order = [i for pair in ordered_pairs(row) for i in pair]
            w = [v[i] for i in order]
            for i in range(0, 8, 2):
                x, y = w[i:i+2]
                w[i:i+2] = [c*x + s*y, c*y - s*x]
            for j, i in enumerate(order):
                v[i] = w[j]
        assert abs(sum(a*a for a in v) - 1) < 5e-14
        residuals.append(abs(v[0] - int(k == 0)))
    assert len(residuals) == 9 and max(residuals) < 1e-14
    print("Identity and eight primitive angles, max return error %.2e" % max(residuals))


def partitions(budget, cap):
    yield ()
    for i in range(1, min(cap, budget) + 1):
        for tail in partitions(budget - i, i):
            yield (i,) + tail


def base(l, k, r):
    assert l + k + r == 8
    return comb(l, 2) + comb(r, 2) + comb(k, 2) - k*k//4


def loss(l, k, r, z):
    return base(l, k, r) + min(l*r + k*min(z, r), k*min(l+z, r))


def obstruction():
    assert 92 - 1 > comb(10, 8) and 2*92 - 1 > comb(11, 8)
    assert sum(F[2*i] * 2**(4-i) for i in range(5)) == 145
    assert 145 * 2 > 3**5 and (145*3)**2 * 2**11 > 32**2 * 3**11
    for b, expected in ((-1, (8, 2, 1)), (0, (8, 1, 1, 1))):
        candidates = [p for p in partitions(11, 11) if sum(i*i for i in p) == 67 - 2*b]
        assert candidates == [expected]
    assert min(base(l, k, 8-l-k) for l in range(9) for k in range(9-l)) > 0
    total = comb(8, 4) + 3*comb(8, 2) + 8
    assert total == 162
    losses = []
    for l, a, b, r in product(range(9), repeat=4):
        if l + a + b + r == 8:
            losses.append(loss(l, a, b+r, 1) + loss(r, b, a+l, 1)
                          + loss(l, a+b, r, 0))
    assert len(losses) == 165 and min(losses) == 32
    assert total - min(losses) == 130 < 134
    print("11 calls excluded, %d placements, minimum loss %d, degree four at most %d"
          " when 134 required" % (len(losses), min(losses), total - min(losses)))


if __name__ == "__main__":
    circuit()
    obstruction()
