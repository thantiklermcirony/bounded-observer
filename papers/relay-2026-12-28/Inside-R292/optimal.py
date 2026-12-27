"""R292. Which displacement tables are possible?

One-law setting
---------------
N labels in cyclic order, d dimensions at each label. A unitary U acts
on the whole space with the uniform state. Write U_x for the part that
moves label j to j+x, modulo N. With normalized trace inner product,
p_x=||U_x||_2^2. Internal labels are never selected before calibration.
Real amplitudes, phases, independent labels and translation invariance
are not assumed. This calculation starts from the unitary premise.

Exact realization of one table
------------------------------
Let S be the positive support of p. A finite d exists if and only if
sum_x p_x f(x) is rational for every integer-valued f on S such that

    f(a)+f(b) = f(c)+f(e)   whenever a+b = c+e modulo N in S.

Necessity. Replace U by U(t)=sum_x exp(i t f(x)) U_x. In U(t)*U(t)
each displacement group y-x has a common phase because f preserves
equal pair sums. All nonzero groups still vanish and U(t) is unitary.
Its determinant has logarithmic derivative i Nd sum_x p_x f(x) by
trace orthogonality. Period 2 pi therefore requires Nd sum p f integral.

Sufficiency. Form all switch vectors e_a+e_b-e_c-e_e for the displayed
equalities, with e_x the coordinate vector at x. Their orthogonal
complement has an integer basis over the reals by rational elimination.
Choose a rational probability table p0 on S arbitrarily close to p with
the same values on that basis. This is possible by the rational linear
constraints, including normalization, and strict positivity on S.
Expand p-p0 in a fixed basis of switch vectors, reversing signs as needed
to make coefficients gamma nonnegative. They can be made arbitrarily
small. For a large common denominator d with d p0 integral, start
with d p0_x channels shifting by x. For each switch reserve ceil(d gamma)
pairs of channels of types c,e. This is possible since the total demand
as a fraction of d can be made smaller than min p0_x. Omit zero terms.

On each reserved pair, implement the displacement array [[c,a],[b,e]]
with amplitudes given by a real planar rotation of squared sine
d gamma/ceil(d gamma). Equal diagonal and off-diagonal displacement
sums modulo N mean the array consists of a row shift plus a column
shift, so the operation factors into conditional shifts around the
rotation and is unitary. The net change is exactly gamma times the
switch vector. This proves sufficiency without mixing dimensions using
irrational classical weights. Two separately realizable tables can be
placed on a common finite space by replicating to a common multiple.

For full interval support with no modular collisions, f is affine by
the consecutive second differences, so rational mean suffices. When
no two distinct unordered pairs (including repetitions) have the same
sum, every f is allowed and every p_x must be rational. For example on
{-1,0,2} with N>=7 the law (2a,1-3a,a) for irrational 0<a<1/3 has
zero mean but no finite complete realization. This exact arithmetic
test cannot be settled by a finite frequency estimate.

A bound on any linear endpoint score
------------------------------------
Use the same maps for two separate calibrations p,q of U,V and for
the uninterrupted VU with displacement law r. For each endpoint z let

    G_z[x,x'] = <V_(z-x) U_x, V_(z-x') U_x'>.

Use only feasible pairs (x,z-x), padding by zeros elsewhere. Each G_z
is positive semidefinite and the sum of all its entries is r_z.
Embedded by x, sum_z G_z = diag p. Indeed the sum of V_(z-x)* V_(z-x')
is the displacement x-x' part of V* V. Embedded instead by y=z-x,
sum_z G_z = diag q by cyclicity and U U*=I. Both are matrix identities,
stronger than normalization of rows of ordinary probabilities.

Choose real symmetric A,B indexed by the two supports. If for every z

    A[x,x'] + B[z-x,z-x'] - score(z) >= 0  as a matrix,

where the score is subtracted from EVERY entry of the feasible block,
then sum_z score(z) r_z <= sum_x A[x,x] p_x + sum_y B[y,y] q_y.
Take the trace pairing with G_z and sum. This includes arbitrary hidden
dimension and phases. The converse for general p,q,r is open here.
One useful consequence is that r_k=1 is possible iff the separate
tables are realizable and q_y=p_(k-y). For necessity VU has only
displacement k, hence V=(VU)U* reverses and shifts the first table.
Conversely use V=T^k U* with T the shift.

Parabolic example for N>=17
----------------------------
Take p_x=q_x=(25-x^2)^2/3333 on -4,...,4. A positive classical joint
law of two additive steps has r_1 <= sum_x min(p_x,q_(1-x))=2708/3333,
attained by matching then pairing leftovers. This comparison holds
only for classical paths with the same intermediate marginals in the
uninterrupted test. The coherent construction below beats that ceiling.

Each two-channel component uses input shifts v=(0,b), intermediate
shifts u=(a,c), and output shifts w=(e,1). Let D_u mean shift by u_i
on channel i and L a rotation with squared sine t. Use

    U = D_u L D_v,     V = D_w L D_(-u),     VU = D_w L^2 D_v.

Thus the uninterrupted rotation has squared sine 4t(1-t). Include a
second two-channel component with stages swapped and each matrix
transposed on its internal indices in Fourier space. This reverses the
order of operations within each stage, transposes the rotations and
keeps each conditional displacement. It exchanges p and q and leaves
the final displacement frequencies unchanged. The integer repetitions
and squared sines below specify a single d=3333 unitary pair with no
external randomization. Fractions verify all three laws. An integer
matrix found by semidefinite search gives the upper bound. Fractional
elimination verifies positive definiteness independently of the search.
The two bounds leave a gap. They are population statements.
"""

from collections import Counter
from fractions import Fraction as F


weights = {x: (25-x*x)**2 for x in range(-4, 5)}


def transfers(rows, columns, t):
    counts = Counter()
    for i, a in enumerate(rows):
        for j, b in enumerate(columns):
            counts[a+b] += t if i != j else 1-t
    return counts


def construction():
    stage, final = Counter(), Counter()
    stage[-3] = 119
    final[-6] = 119
    for n, x in [(256, -2), (257, -1), (410, 0)]:
        stage[x] += n
        stage[1-x] += n
        final[1] += 2*n
    for n, a, c, b, e, t in [
            (147, -1, -3, 2, -1, F(22, 49)),
            (80, -1, 1, -3, -3, F(29, 80)),
            (38, -1, 2, -3, -2, F(23, 76)),
            (77, 0, 1, -3, -2, F(71, 154))]:
        p = transfers((a, c), (0, b), t)
        q = transfers((e, 1), (-a, -c), t)
        r = transfers((e, 1), (0, b), 4*t*(1-t))
        for x, m in (p+q).items():
            stage[x] += n*m
        for x, m in r.items():
            final[x] += 2*n*m
    assert stage == weights and sum(final.values()) == 3333
    assert sum(z*m for z, m in final.items()) == 0
    return final[1]/3333


def positive(matrix):
    # Sylvester's criterion by exact Schur complements.
    M = [[F(v) for v in row] for row in matrix]
    assert all(row == list(col) for row, col in zip(M, zip(*M)))
    while M:
        assert M[0][0] > 0
        M = [[x-row[0]*b/M[0][0] for x, b in zip(row[1:], M[0][1:])]
             for row in M[1:]]


def certificate():
    # Upper triangle of A=B, in billionths, displacement order -4 to 4.
    data = [
        [26905961,-12862839,-33641420,4532618,135657589,281494759,375388647,402539035,431045839],
        [1622315,10433348,54925652,170284583,310607986,415958635,461149099,491803149],
        [44015196,97967137,204665195,336416418,445083390,500004817,533646563],
        [158241133,262733025,390032446,498594126,556940839,590962213],
        [370738839,499519557,606632888,663824295,697401141],
        [631386562,738892837,794093127,825772542],
        [847080758,901456723,932240988],
        [957001659,990840402],
        [1030111516]]
    scale = 10**9

    def A(x, y):
        return data[min(x, y)+4][abs(x-y)]

    for z in range(-8, 9):
        feasible = [x for x in weights if z-x in weights]
        positive([[A(x, y)+A(z-x, z-y)-scale*(z == 1) for x in feasible]
                  for y in feasible])
    return F(2*sum(A(x, x)*p for x, p in weights.items()), 3333*scale)


if __name__ == "__main__":
    classical = F(sum(min(p, weights.get(1-x, 0)) for x, p in weights.items()), 3333)
    lo, hi = construction(), certificate()
    assert classical == F(2708, 3333)
    assert classical < F(837983, 10**6) < lo < hi < F(846407, 10**6)
    for name, result in [("classical maximum", classical),
                         ("unitary construction", lo), ("unitary ceiling", hi)]:
        print(name, result, f"{float(result):.10f}")
    print("All 17 matrix inequalities and both stage tables verified exactly.")
