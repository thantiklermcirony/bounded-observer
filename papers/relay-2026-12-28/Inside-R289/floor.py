"""R289. An arithmetic obstruction and a bounded-gate error floor.

Model
-----
The unknown ordinary forward call is I or the real rotation R(-chi)
on a two-level wire. The same alternative holds throughout a trial.
Other resources are zero wires, basis permutations, basis measurements,
classical randomness and the canonical XOR readers of P=|0><0| and
Q=|q><q| with q=(cos chi,sin chi). The reader of Q is

    (I-Q) tensor I + Q tensor X.

The inverse is the same gate. There are no other amplitudes supplied.
Allow finite classical branching, adapting and heralding before the
first call. Preparation must succeed with positive probability. After
the first call every branch must give a guess. Count r uses of the Q
reader along a longest accepted trial INCLUDING preparation, and at
most n unknown calls. Discarded systems can be refined in the basis.
Fair coins are classical, not coherent Hadamard gates.

Theorem
-------
Suppose chi=k pi/(2N), 1<=k<N and gcd(k,4N)=1. Put d=phi(4N)/2,
where phi is Euler's totient. The first exact deadline is N. For
n<N the error with equal priors, conditional on preparation success,
obeys

    error >= 2^(-1 - 2 d (2r+n)).

The bound is deliberately conservative. It costs nothing in this
exponent to allow more classical random bits, basis wires or classical
feedback. Equivalently, for error <=delta at n<N one needs
r >= (log2(1/(2 delta))-2dn)/(4d) whenever the right side is positive.

Proof of the obstruction
------------------------
Freeze the entire classical random seed first, including unused future
coins. On each refined measurement path propagate UNNORMALIZED real
amplitudes. Basis projections, classical decisions on the fixed path
and discards then only select entries or relabel them. No division by
a herald probability occurs. Write c=cos chi and s=sin chi. Entries
are integer polynomials in c,s. In particular every amplitude lies in
the real cyclotomic field K=Q(z+1/z), z=exp(2 pi i/(4N)).

Take l inverse to k modulo 4N. By the cyclotomic automorphism z -> z^l,
c goes to cos alpha and s goes to +/- sin alpha, alpha=pi/(2N).
Indeed i=z^N goes to i^l. This is a physical circuit with the angle
replaced consistently in both readers and calls. Keep the program fixed,
including branches of zero probability, whose amplitudes remain zero.
Nonzero preparation probability also stays nonzero. Exact discrimination
would therefore be possible at angular separation alpha.

Even with arbitrary controls that is impossible for n<N. Purify the
strategy and compare successive replacements of the calls. For the
same input the real overlap of the two returned states is cos alpha,
or at least cos alpha if some branches have stopped. Subsequent common
isometries preserve overlap. The triangle inequality for angles of unit
vectors bounds the final angle by n alpha < pi/2, excluding disjoint
outcomes. Pre-contact conditioning is allowed since the normalized
successful preparation is the same for both labels.

Quantitative proof
------------------
For each seed with positive preparation probability there is a nonzero
wrong-guess leaf amplitude a under at least one label. Along this leaf
let m be twice the Q-reader count plus the number of rotations under
the label in question, m<=2r+n. The quantities 2c and 2s are sums
of two roots of unity, hence algebraic integers. Thus 2^m a is an
algebraic integer. Its norm over the d real embeddings is a nonzero
integer. Every conjugate of a has magnitude <=1, being an unnormalized
leaf amplitude of a physical circuit at a real conjugate angle. Hence

    1 <= |Norm(2^m a)| <= 2^(md) |a|.

The wrong unconditional probability on that label is at least |a|^2.
Dividing by the preparation probability cannot lower it. Averaging over
the posterior of frozen seeds after successful preparation gives the
stated floor. This does not authorize postselection after any query.

Attainment
----------
If the output can be recycled, just send |0> through all N calls. The
identity returns zero and the rotation gives +/-|1> since k is odd.
A swap into a fresh wire also works. No Q gate or sign resource is needed.

For parallel inputs use the normalized even-weight state with amplitude
(-1)^(weight/2) / sqrt(2^(N-1)) on each even string. It is the equal
sum of the two circular tensor powers divided by sqrt(2). The coefficient
after all rotations is cos(N chi + pi weight/2) / sqrt(2^(N-1)), supported
on odd strings. This calculation does not require a complex preparation.
Start target and pointer at zero, apply the Q reader and herald target
one. The pointer is proportional to (-cs,cs), with success 2c^2 s^2.
Obtain N such minus rays before querying. Keep one as a sign register.
On the other N-1 append their parity into a fresh zero. If their weight
is j, flipping the sign register for floor(j/2) odd changes (-1)^j to
(-1)^ceil(j/2) as required. These last steps are basis permutations.
The independent simultaneous herald probability is (2c^2 s^2)^N.

Transcendental case
-------------------
For 0<chi<pi/2 with tan(chi/2) transcendental, z0=tan chi is also
transcendental by the double-angle formula. On any fixed branch an
amplitude is c^m f(z0) with f an integer polynomial of degree <=m and
coefficient absolute sum <=2^m. Use 1-c^2=s^2 and 1-s^2=c^2 in the
canonical reader. Each of its rows has at most four signed quadratic
monomials, and a rotation has two linear ones. The bound follows by
induction. Classical choices are fixed on this branch.

Exact discrimination would make every wrong-guess polynomial zero
identically. At least one successful preparation amplitude is nonzero
as a polynomial, so the same circuit would still work at arbitrarily
small positive angles avoiding its finitely many roots. The angular
argument rules this out. A positive floor for fixed chi,r,n is half the
minimum of |f(z0)|^2/(1+z0^2)^m over the finite lists just described,
0<=m<=2r+n and f nonzero. No useful uniform size over all transcendental
angles is asserted. These conclusions are about exact finite operations
in this alphabet, not arbitrary reversible completions or analog controls.

The checks use integer polynomial arithmetic. The real minimal polynomial
at z+1/z follows from z^(-d) Phi_(4N)(z), replacing each z^j+z^(-j) by
its Chebyshev recurrence. A determinant of multiplication gives the norm.
The tested witness applies Q, rotates the two wires alternately, applies
Q again and checks for a return to 00. Its wrong-return amplitude under
the rotation has scale 2^(4+n). This is an audit of the arithmetic, not
an optimality claim for that witness.
"""

from functools import lru_cache
from math import comb, cos, gcd, pi, sin


def trim(p):
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def sub(p, q):
    a = list(p)+[0]*max(0, len(q)-len(p))
    for i, x in enumerate(q):
        a[i] -= x
    return trim(a)


def add(p, q):
    return sub(p, [-x for x in q])


def mul(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i+j] += x*y
    return trim(r)


def divide(p, q):
    assert q[-1] == 1 and len(q) > 1
    quo = [0]*max(1, len(p)-len(q)+1)
    rem = list(p)
    while len(rem) >= len(q):
        j = len(rem)-len(q)
        quo[j] = rem[-1]
        rem = sub(rem, [0]*j+[rem[-1]*x for x in q])
    return trim(quo), rem


@lru_cache(None)
def cyclo(n):
    f = [-1]+[0]*(n-1)+[1]
    for d in range(1, n):
        if n % d == 0:
            f, rem = divide(f, cyclo(d))
            assert rem == [0]
    return tuple(f)


@lru_cache(None)
def cosine(n):
    if n == 0:
        return (2,)
    if n == 1:
        return (0, 1)
    return tuple(sub([0]+list(cosine(n-1)), cosine(n-2)))


def real_cyclo(n):
    f = cyclo(n)
    d = len(f)//2
    assert len(f) == 2*d+1 and f == f[::-1]
    g = [f[d]]
    for j in range(1, d+1):
        g = add(g, [x*f[d+j] for x in cosine(j)])
    assert g[-1] == 1 and len(g) == d+1
    return g


def norm(p, modulus):
    d = len(modulus)-1
    matrix = []
    for i in range(d):
        row = divide([0]*i+list(p), modulus)[1]
        matrix.append(row+[0]*(d-len(row)))
    prev = sign = 1
    for j in range(d-1):
        if not matrix[j][j]:
            swap = next(i for i in range(j+1, d) if matrix[i][j])
            matrix[j], matrix[swap] = matrix[swap], matrix[j]
            sign = -sign
        pivot = matrix[j][j]
        for i in range(j+1, d):
            for k in range(j+1, d):
                value = matrix[i][k]*pivot-matrix[i][j]*matrix[j][k]
                matrix[i][k], r = divmod(value, prev)
                assert not r
        prev = pivot
    return sign*matrix[-1][-1]


def witness(nmax, k):
    f = real_cyclo(4*nmax)
    d = len(f)-1
    red = lambda p: divide(p, f)[1]
    c, s = red(cosine(k)), red(cosine(nmax-k))
    assert red(add(mul(c, c), mul(s, s))) == [4]
    cs = red(mul(c, s))
    start = [red(mul(s, s)), sub([0], cs), red(mul(c, c)), cs]
    vec = start[:]
    x, y = [1], [0]
    for n in range(1, nmax+1):
        x, y = red(add(mul(c, x), mul(s, y))), red(sub(mul(c, y), mul(s, x)))
        if n == nmax:
            assert x == [0] and abs(y[0]) == 2**n and len(y) == 1
            break
        for i, j in (((0, 1), (2, 3)) if n % 2 else ((0, 2), (1, 3))):
            a, b = vec[i], vec[j]
            vec[i] = red(add(mul(c, a), mul(s, b)))
            vec[j] = red(sub(mul(c, b), mul(s, a)))
        value = [0]
        for a, b in zip(start, vec):
            value = red(add(value, mul(a, b)))
        assert 1 <= abs(norm(value, f)) <= 2**((4+n)*d)


def parity(n, k):
    # Symmetric amplitudes in the ordinary real basis. For a fixed
    # output of weight j, i input ones overlap its ones, l the zeros.
    a = k*pi/(2*n)
    c, s = cos(a), sin(a)
    for j in range(n+1):
        value = 0.
        for i in range(j+1):
            for l in range(n-j+1):
                if (i+l) % 2:
                    continue
                sign = (-1)**((i+l)//2)
                value += (sign*comb(j, i)*comb(n-j, l)*c**(i+n-j-l)
                          *(-s)**(j-i)*s**l)
        assert abs(value-cos(n*a+j*pi/2)) < 2e-12


if __name__ == "__main__":
    cases = checks = 0
    for n0 in range(2, 13):
        for numerator in range(1, n0):
            if gcd(numerator, 4*n0) != 1:
                continue
            witness(n0, numerator)
            parity(n0, numerator)
            cases += 1
            checks += n0-1
    print(cases, "angles checked, sequential return exactly zero at N, parallel parity verified.")
    print(checks, "nonzero integer norms below threshold, two-reader return witnesses.")
    print("Equal-prior floor at n=N-1 and r=2, displayed as a power of two.")
    for n0 in (3, 5, 8, 12, 315):
        degree = sum(gcd(i, 4*n0) == 1 for i in range(1, 4*n0))//2
        print(f"N={n0:3}  real degree={degree:3}  error >= 2^-{1+2*(n0+3)*degree}")
