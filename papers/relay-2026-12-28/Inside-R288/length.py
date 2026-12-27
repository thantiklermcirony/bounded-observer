"""R288. When causality saves one measured cell.

Result for the reflection completion in Intervention
----------------------------------------------------
For every S >= 3 the support measurement on k=ceil(S/2) adjacent
Bell-probe cells suffices for a stationary causal Choi process.
Its error implies the longer test's error up to a finite constant
depending on S. At S=3 and 4 this is the shortest zero-target-failure
test even for causal devices. In particular S=4 needs TWO cells.
The upper bound at other sizes makes no claim of causal minimality.
The proof uses exact modular ranks at S=3,...,6 and a general
argument at S>=7. Modular checks through 12 overlap the two methods.

For an arbitrary stationary stream, with no Choi assumption, the
shortest such test is max(2,floor(S/2)+1). Odd S>=3 uses
the same k-cell argument without causality. Even S really does need
k+1 cells for arbitrary streams. At S=1,2 both classes need two
cells under the assumed causal interface. Throughout, measurements
are on a consecutive block, not on arbitrarily distant sites.

Write V_l for the actual ideal support in l cells. For l>=k write
K_l for the intersection of the consecutive k-cell constraints inside
l cells. Put H_l=sum_i (I-P_Vk)_i, so K_l is its kernel. The physical
letter grade is input charge minus output charge, in [-2,2].
Every V_l lives at total grade between -S and S. The calculations
below certify the following statements.

  * For odd S >= 3, K_(k+1) = V_(k+1).
  * For even S >= 4, K_(k+2) coincides with V_(k+2) in every
    total grade |q| <= 2(k+1). Its possible extras lie strictly above
    that cutoff in absolute grade.

For S=4, in particular, the ranks at grades 0,1,...,8 of K_4 are
bounded by 5,4,3,2,1,0,0,2,1 and the same bounds hold at negative
grades. All five central values are attained by V_4. The single
extreme product in each direction is already enough to prevent
unconditional intersection. No dimension lower bound on the two
other extreme blocks is needed for the causal proof.

The last reference removes the extra sectors
---------------------------------------------
For even S measure the prefix failure Q=I-P_V(k+1) on the first k+1
cells of k+2. Split Q into its total-grade projections Q_r, which
commute since the ideal support is graded. Couple each Q_r to the
projector on the final retained reference corresponding to an empty
input when r>0, a full input otherwise. Sum these products to E.
No restriction is placed on the final output. This is a mathematical
witness for the implication. The observer only tests V_k.

E annihilates V_(k+2) by inclusion in the prefix constraint. Its
support has |q| <= 2(k+1), since the last contribution is in [-2,0]
for positive r and in [0,2] otherwise. Hence E kills K_(k+2) and
E <= H_(k+2)/gap, where gap is the smallest positive eigenvalue.
For a normalized causal Choi state the previous cells together with
the last reference have density rho_(k+1) tensor I/4 after tracing
the last output. Therefore E has expectation failure_(k+1)/4. If
every k-cell constraint has error <= eps then

    failure_(k+1) <= 12 eps / gap.

At odd S use I-P_V(k+1) <= H_(k+1)/gap directly to obtain 2 eps/gap.
The gap here is positive by finite dimension. The rank calculation
does not give a practical numerical lower bound on that gap. Apply
the k+1-cell theorem in Intervention after this reduction. The
argument needs the causal partial trace law. A maximally mixed
marginal of the references alone does not justify the conditional
identity with arbitrary prefix effects.

Obstructions
------------
At length l<=floor(S/2), the word consisting entirely of the unique
+2 letter has nonzero product because its displacement is 2l<=S.
It is the only word of its grade. Its basis ray belongs to V_l.
Thus a stationary product of this letter passes every such dark
test. It violates the Choi causal condition. For S=1,2,3,4 a causal
one-cell obstruction is two independent maximally mixed target
stores used in alternation, swapping store roles each step. This
unitary repeatedly returns the product store state under Bell probes.
Each single-cell Choi law is exact. The two-cell state is the tensor
square of that marginal, with rank 16 for S=1 and 81 for S=2,3,4,
larger than (S+1)^2. This counterexample allows extra store capacity,
as does the arbitrary causal class. There is no claim of meeting a
second restriction to a single store of width S. At S=1,2 the
two-cell upper bound is the general k+1 argument.

Certificate method
------------------
For S>=2 the active letter space has dimension nine. The matrices
I, X, Y, X*, Y*, XX*, YY*, XY*, YX* are independent by the separate
grades, strictly varying sine ratios and the independent diagonal
functions 1,R,T. Any redundant local letters can be removed. All
changes of basis below preserve grade and are invertible on this
active space over the physical field. They are used only to compute
subspace dimensions. They do not preserve angles or error rates.

Conjugate the matrices by diag(sqrt(v_i)) on the right and its
inverse on the left. Divide by the nonzero common t or t^2 where
appropriate. The positive and negative steps are the unweighted
shifts A and B. The transformed Y* and X* are A R and B T, where
R,T are the diagonal reciprocals in Intervention. The double steps
are A A R and B B T. This removes all square roots except the
cyclotomic parameter b=2 cos(pi/(S+2)). The ratios are rational
in b with integer coefficients by the sine recurrence.

For each S reduce in a prime field with an element z of order
2(S+2), sending b to z+z^(-1). This specializes the cyclotomic
integer ring since the order is prime to the characteristic and
z is a root of the corresponding cyclotomic polynomial. Every
ratio denominator is checked before inversion. Modular rank is a
lower bound on characteristic-zero rank. We verify full k-product
span also modulo this prime. Thus the modular local column space
has unchanged rank. Local constraints can be expressed with no
division by appending the candidate vector to the local columns
and setting every maximal augmented minor to zero for each fixed
choice of outside letters. These are linear equations, valid in
both fields. It follows that modular intersection dimensions are
UPPER bounds on the physical intersection dimensions. This step
uses full modular rank only at k. No assumption about unchanged
rank at later intersections is needed.

Efficient recursion
-------------------
Represent the k-cell basis of V_k by the endpoint columns of its
word matrices. Given a basis of middle-length products X, prefixing
i gives X U_i, suffixing j gives U_j X. Evaluating on the chosen
product basis suffices by linearity, even if the full middle word
list is dependent. These evaluations give the embeddings R and L
of V_k into a first letter and the middle, or the middle and a last
letter. Beyond k, K_(n+1) is the intersection of K_n tensor cell
and cell tensor K_n. On a word i,middle,j the two expressions
agree exactly when

    R_i left_j - L_j right_i = 0

for every i,j. Equality of vectors in the middle space is equality
of coordinate columns there. Since both embeddings are injective
the kernel dimension is the dimension of the intersection. Each
kernel basis supplies the next two embeddings. The code groups
all columns and equations by total grade. Only integer operations
are used, with small checked bounds to avoid int64 overflow.

General proof for S>=7
----------------------
First take m=k-1>=3, h=2m. Then S is h+1 or h+2.
With the nine matrices of the certificate, products of length m span
every matrix unit on every displacement |e|<h. At e=h there is a
single product Z^m, Z=A A R, whose entries are nonzero on all valid
starts. Use reflection i -> S-i for the negative displacements.

Here is the interpolation detail. A product with displacement e>=0
is specified by a coefficient on each start i=0,...,S-e. We can divide
all columns by any common nonzero function of i. A spare slot may be
filled by I. Write x=v_(i+1)/v_i. These x decrease strictly. On interior
starts R_i=1/x, T_i=1/(b-x). Put C=A R. In products below operations
are named in physical time order.

1. For e=2r use r double steps Z. For e=2r+1 use A followed by r
double steps. Let l be the number of spare slots, m-r or m-r-1.
If l>=2, divide by these baseline coefficients. At most 2l+3 starts
occur in the even case and 2l+4 in the odd case. The two endpoint
indicators are obtained by I-AB at the beginning or I-BA at the end
(these two displayed differences use ordinary matrix multiplication).
At the remaining interior points the functions

    1, R_i^a, T_i^a for a=1,...,l

are available by prepending diagonal factors. For odd e add R_i^(l+1)
by also using C in place of A. They interpolate the interior points.
Indeed multiplying by the common denominator gives the full polynomial
basis of degree one less than the number of functions, by the separate
pole orders at zero and b.

2. Write L_j(x)=v_(i+j)/v_i, so L_0=1, L_1=x and
L_(j+1)=b L_j-L_(j-1). The first four positive-index linear
polynomials have distinct roots, since

    L_j = [sin(j theta)x-sin((j-1)theta)]/sin(theta),
    theta=pi/(S+2).

At even e and l=1 there are at most five starts and at least two
double steps. Relative to the baseline take 1, R_i, x, R_(i+1),
R_(i+3). These come from doing nothing, prepending R, replacing the
first Z by two A steps, replacing the first Z by two C steps, and
replacing the second Z by two C steps. The three R functions have
distinct simple poles from L_1,L_2,L_4. Clearing denominators gives
all polynomials through degree four.

3. At odd e and l=0 or 1, e>=3. Use the first three units of
displacement and divide out the common later double steps. Taking
(Z,A), (A,Z), (C,Z), (Z,C) gives

    R_i, R_(i+1), R_i R_(i+1), R_i R_(i+2).

Their span contains the constant (use L_2=b x-1) and has the three
distinct simple poles L_1,L_2,L_3. For l=1 also prepend R to (Z,A)
or append T immediately after (A,Z). The new functions R_i^2 and
R_(i+1) T_(i+3) have separate double poles at L_1 and L_2.
The same argument gives interpolation on at most four or six starts,
respectively. None of these denominators vanishes on a valid start.
These cases exhaust the displacements below h.

Two-overlap argument
--------------------
Write f_i(a) for the only possible matrix entry of letter i on start
a, and p for its displacement. The end is a+p. Use zero for any
invalid index. The identity letter and the +2 letter Z are nonzero on
all their valid starts. For a vector of total grade q in the intersection
of two overlapping V_k constraints, the prefix representation has, for
each last letter j of shift r, coefficients x_j(a) over all starts of
valid k-products with shift q-r. The suffix representation has y_i(c)
for each first letter i over starts of k-products with shift q-p.
The k-product span is full by Intervention. The middle products span
the above single matrix units for |q-p-r|<h. Equating the two
representations on a middle unit from c to b' gives

    f_i(a) x_j(a) = y_i(c) f_j(b'),    c=a+p,   b'=a+q-r.         (*)

Only c and b' need be valid for this equation. Interpret a term as
zero when its other index is invalid. Reflect to assume q>=0. There
are no columns when q>S+2. A genuine V_(k+1) vector with coefficients
z_a has x_j(a)=z_a f_j(a+q-r), y_i(c)=z_(c-p) f_i(c-p), with z
supported on 0<=a<=S-q.

If q<h, first use both identity letters in (*). This identifies equal
coefficients on each genuine start. Subtract that genuine vector, so
x_I=y_I=0. Taking i=I or j=I in (*) now kills every x_j with
|q-r|<h and every y_i with |q-p|<h, in particular x_Z,y_Z.

If q>=h, first use i=j=Z. Then q-4<h, except for S=h+2 and q=S+2
which is treated separately. Every x_Z start a has a+2 valid because
q>=4. Every y_Z start c has c+q-4 valid. Thus (*) sees every variable
on these two lists. It pairs them precisely on genuine starts
0<=a<=S-q, killing any others because the opposite letter coefficient
is zero. Both coefficients on paired starts are nonzero, so subtract
the genuine vector with those same x_Z and y_Z, leaving both zero.

In either case use i=Z for each remaining x_j, and j=Z for each
remaining y_i. The residual displacements q-r and q-p are at least
two, so the corresponding middle indices are valid for every variable.
The middle displacement is at most S-2. If strictly below h, (*) sets
that variable to zero. Equality to h can only occur when S=h+2 and
the corresponding prefix or suffix shift equals S. There is just one
variable on that diagonal. Evaluate on Z^m in place of the middle
unit. Its weight there is nonzero and the opposite list is already
zero, so this last variable vanishes too.

The omitted exceptional case S=h+2, q=S+2 has only one word, made
entirely of Z, and it does pass. Consequently K_(k+1) equals V_(k+1)
for odd S. For even S it adds only the two extreme products.

For even S take a second overlap now using K_(k+1) on both sides.
Within |q|<=S+2 ignore the two middle words made entirely of extreme
letters of the same sign. On all other middle words the two extra
products make no contribution. The middle k-products still span every
diagonal of displacement |e|<S, since the two omitted words are on
the extreme diagonals. Repeat (*) with h=S. All comparisons now have
strict inequality and the exceptional case is absent. Subtract the
resulting vector in V_(k+2). Only extreme prefix and extreme suffix
products can remain. For both to occur the whole word must be the
same extreme letter, which is outside this grade range. This proves
the needed K_(k+2) claim and completes the reduction.
"""

from math import isqrt

import numpy as np


STEPS = (0, 0, 0, 1, 1, -1, -1, 2, -2)


def field(s):
    order = 2*(s+2)
    for p in range(1+order, 4096, order):
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        for z in range(2, p):
            if pow(z, order, p) == 1 and all(pow(z, j, p) != 1
                                             for j in range(1, order)):
                return p, (z+pow(z, -1, p)) % p
    raise ValueError("increase prime bound with a fresh overflow check")


def letters(s, p, b):
    d = s+1
    sine = [1, b]
    while len(sine) <= d:
        sine.append((b*sine[-1]-sine[-2]) % p)
    assert not sine[d] and all(sine[:d])
    r = [sine[i]*pow(sine[i+1], -1, p) % p for i in range(s)]+[0]
    R = np.diag(np.array(r, dtype=np.int64))
    T = R[::-1, ::-1]
    I = np.eye(d, dtype=np.int64)
    A = np.diag(np.ones(s, dtype=np.int64), -1)
    B = A.T
    return [I, R, T, A, A @ R, B, B @ T, A @ A @ R, B @ B @ T]


def elimination(mat, p):
    """Reduced nonzero rows and pivot locations in the prime field."""
    M = np.array(mat, dtype=np.int64, copy=True) % p
    assert p <= 4096 and max(M.shape) < 10000
    piv = []
    for j in range(M.shape[1]):
        r = len(piv)
        hits = np.flatnonzero(M[r:, j])
        if not len(hits):
            continue
        M[[r,r+hits[0]]] = M[[r+hits[0],r]]
        M[r] = M[r]*pow(int(M[r,j]), -1, p) % p
        rows = np.flatnonzero(M[:,j])
        rows = rows[rows != r]
        M[rows] = (M[rows]-M[rows,j,None]*M[r]) % p
        piv.append(j)
    return M[:len(piv)], piv


def kernel(mat, p):
    M, piv = elimination(mat,p)
    free = sorted(set(range(M.shape[1]))-set(piv))
    null = np.zeros((M.shape[1],len(free)), dtype=np.int64)
    null[free] = np.eye(len(free),dtype=np.int64)
    null[piv] = -M[:,free] % p
    assert not np.any((mat @ null) % p)
    return null


def products(ops, n, p):
    d = len(ops[0])
    P = {0:np.eye(d,dtype=np.int64)[None,:,:]}
    for _ in range(n):
        new = {}
        for x,step in zip(ops,STEPS):
            for grade,old in P.items():
                new.setdefault(grade+step,[]).append((x @ old) % p)
        P = {}
        for grade,blocks in new.items():
            rows = np.concatenate(blocks).reshape(-1,d*d)
            basis,_ = elimination(rows,p)
            if len(basis):
                P[grade] = basis.reshape(-1,d,d)
    return P


def initial(s, k, ops, p):
    # L[q,j] appends a last letter j. R[q,i] prepends a first i.
    short = products(ops,k-1,p)
    full = products(ops,k,p)
    assert sum(map(len,full.values())) == (s+1)**2
    dims = {q:len(x) for q,x in full.items()}
    L,R = {},{}
    for q in dims:
        for i,(x,g) in enumerate(zip(ops,STEPS)):
            middle = short.get(q-g)
            if middle is None:
                continue
            # (row,col) with row-col=q is the diagonal at offset -q.
            L[q,i] = np.diagonal(x @ middle, -q, axis1=1, axis2=2) % p
            R[q,i] = np.diagonal(middle @ x, -q, axis1=1, axis2=2) % p
    return dims,L,R


def extend(dims, L, R, p):
    sizes, nextL, nextR = {}, {}, {}
    for q in range(min(dims)-2, max(dims)+3):
        levels = [q-g for g in STEPS]
        ends = np.cumsum([0]+[dims.get(v,0) for v in levels])
        n = ends[-1]
        if not n:
            continue
        blocks = []
        for i, qi in enumerate(levels):
            for j, qj in enumerate(levels):
                a,b = R.get((qj,i)), L.get((qi,j))
                if a is None and b is None:
                    continue
                rows = len(a) if a is not None else len(b)
                eq = np.zeros((rows,2*n), dtype=np.int64)
                if a is not None:
                    eq[:,ends[j]:ends[j+1]] = a
                if b is not None:
                    eq[:,n+ends[i]:n+ends[i+1]] = -b
                blocks.append(eq)
        basis = kernel(np.concatenate(blocks),p)
        if not basis.shape[1]:
            continue
        sizes[q] = basis.shape[1]
        for j,v in enumerate(levels):
            if v in dims:
                nextL[q,j] = basis[ends[j]:ends[j+1]]
                nextR[q,j] = basis[n+ends[j]:n+ends[j+1]]
    return sizes,nextL,nextR


def certificate(s):
    k = (s+1)//2
    p,b = field(s)
    ops = letters(s,p,b)
    stages = initial(s,k,ops,p)
    stages = extend(*stages,p)
    middle = sum(stages[0].values())
    if s % 2 == 0:
        stages = extend(*stages,p)
    dims = stages[0]
    assert all(q == 0 or dims[-q] == dims[q] for q in dims)
    for q in range(-2*(k+1), 2*(k+1)+1):
        assert dims.get(q,0) == max(0,s+1-abs(q))
    if s==4:
        assert [dims.get(q,0) for q in range(9)] == [5,4,3,2,1,0,0,2,1]
    return p,b,k,middle,sum(dims.values()),[(q,n) for q,n in dims.items() if q>s]


if __name__ == "__main__":
    print("S  prime  b mod p  k   dim K(k+1)   final upper   positive extra grades and upper bounds")
    for S in range(3,13):
        p,b,k,n,m,extra = certificate(S)
        print(f"{S:2} {p:5} {b:8} {k:2} {n:12} {m:13}   {extra}")
