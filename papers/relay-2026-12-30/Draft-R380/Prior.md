# What a shared support test can certify

**R380 · Theory and finite computations.** A single event must be impossible for every allowed device and have positive probability under independent service. The device applies an arbitrary fixed unitary on a port and a hidden system of dimension at most $D$ each call. The bath begins independent of the tester and receives no fresh subsystem. There is **no promise of four correct calls**. R379's six-call result used that promise and compared two possibly nonzero probabilities. The thresholds below answer a different question.

## 1. Exact reduction, including adaptive tests

Feed independent maximally entangled pairs into the port, keeping one half of each. Use an orthonormal basis of the full port-pair space whose first $r$ basis vectors span the one-call target Choi support. Let $A_a$ denote the corresponding linear combinations of the blocks of the repeated unitary, including the common Bell normalization. For $q$ letters define

```math
H_{D,q,n}=\mathrm{span}_{A_1,\ldots,A_q,i,j}
 \left\{\sum_{w\in[q]^n}(A_{w_n}\cdots A_{w_1})_{ij}|w\rangle\right\},
\qquad h_{D,q,n}=\dim H_{D,q,n},
```

with arbitrary complex $D\times D$ matrices. Its orthogonal complement consists of conjugated coefficients of homogeneous matrix polynomial identities, with word order reversed as needed. Equivalently $h$ is the dimension of the span of the matrix-valued word maps. This is the homogeneous matrix product state (hMPS) construction. [Navascués and Vértesi, §§2–3 and Eq. (7)](https://arxiv.org/pdf/1509.04507#page=4) explicitly give $h\le D^2\binom{n+qD^2-1}{n}$ and credit [Werner](https://doi.org/10.1016/B0-12-512666-2/00379-5) for the polynomial growth and identity connection. See also [Seynnaeve, Corollary 3.3](https://arxiv.org/pdf/2212.13806#page=8).

**Why all complex matrices give the exact joint support.** For a tracial bath, the output is a positive sum of outer products of the displayed vectors at the actual blocks. Any other initial bath gives support inside the same span. Even for a fixed nontracial bath, conjugating the unitary by all hidden basis changes averages the output to that from a tracial bath. The span over unitary blocks equals the entire generic span. Indeed a linear functional killing those vectors gives a holomorphic polynomial in entries of the joint matrix vanishing on all unitaries. For any unitary $V$ and Hermitian $K$, evaluate it at $V\exp(izK)$. It vanishes for real $z$, hence for $z=-i$. Polar decomposition and continuity cover all matrices. The block basis change is invertible. This argument uses the unrestricted family of unitaries. A single fixed device can have much smaller support.

Write $s$ for the full slot dimension and $P$ for projection onto the $r$-letter tensor power. Setting the other $A_a$ to zero proves $P H_{D,s,n}=H_{D,r,n}\subset H_{D,s,n}$. Thus $P$ commutes with the full support projector. Any fixed-order adaptive event pairs the process Choi operator with a positive tester operator, absorbing convention-dependent transpose and normalization. [Chiribella, D'Ariano and Perinotti, Eq. (66) and Theorem 12](https://arxiv.org/pdf/0904.4483#page=17). Zero probability on every device forces that operator to kill the full joint support. Consequently **some one-sided event exists exactly when $`h_{D,r,n}<r^n`$**. A Bell experiment projecting onto the complement attains this existence threshold. With a flat ideal support the optimal event probability *among measurements of that Bell experiment* is

$$
p_{\rm ideal}=1-h_{D,r,n}/r^n .
$$

For a nonflat target use the actual probability of the same projector. General tester normalization can differ from a state measurement. The equivalence concerns existence only.

## 2. A smaller count for high probability

For $D,r\ge2$, set $m=(r-1)D^2$. Then

$$
h_{D,r,n}\le 2r\sum_{k=\lceil n/r\rceil}^n
 \binom{k+D-1}{k}\binom{n-k+m-D}{n-k}.
$$

Cover words by the choice of a most frequent letter $A$ with count $k$, allowing ties. In each group diagonalize a generic $A$. Scale it to make $A_{11}=1$. Scale the remaining matrices together to set the first diagonal entry of a designated second matrix to one. A diagonal conjugation now sets each remaining first-row entry of that matrix to one. These normalizations are valid on a dense set. The word combinations have bidegree $(k,n-k)$, so undoing the scales and diagonal conjugation preserves entrywise zeros.

It suffices to test entries $(1,1)$ and $(1,2)$ on this normalized family. After undoing normalization, permuting the diagonal indices gives every diagonal and off-diagonal entry. Vanishing extends by density to arbitrary tuples after undoing diagonalization. These two polynomials therefore determine the word map. They have degrees at most $k,n-k$ in $D-1,m-D$ free variables respectively. Counting their coefficients and summing gives the bound.

| $D,r$ | Calls sufficient for 99% by Eq. (7) | Calls sufficient by this count | Upper bound on ideal miss at the latter length |
|---|---:|---:|---:|
| 4, 2 | 117 | 55 | 0.007349 |
| 16, 4 | 1032 | 623 | 0.007627 |

These are sufficient lengths for an ideal joint measurement. The false-event probability for each finite device is zero in the exact model. The two inequalities can be checked with Python integers.

~~~python
from math import comb
for D,r,n0,n in [(4,2,117,55),(16,4,1032,623)]:
    assert 100*D**2*comb(n0+r*D**2-1,n0) <= r**n0
    b = 2*r*sum(comb(k+D-1,k)*comb(n-k+(r-1)*D**2-D,n-k)
                for k in range((n+r-1)//r,n+1))
    assert 100*b <= r**n
    print(b/r**n)
~~~

## 3. First positive events can be much earlier

The [Amitsur–Levitzki theorem](https://doi.org/10.1090/S0002-9939-1950-0036751-9) supplies the alternating product $s_{2D}$, with no identity of smaller degree. For $r\ge2$, substituting $2D$ distinct equal-length words of length $\lceil\log_r(2D)\rceil$ guarantees distinct concatenations and a nonzero formal identity. This proves an upper bound for positive probability. A single normalized identity gives only $r^{-n}$ under the flat ideal. For $r=1$ there is no identity at any length.

**Binary letters, $D=4$. The exact first length is 14.** Alternate over all permutations $(a_0,\ldots,a_4)$ of $0,\ldots,4$ in $X^{a_0}YX^{a_1}YX^{a_2}YX^{a_3}YX^{a_4}$. The words are distinct. Cayley–Hamilton makes $I,X,\ldots,X^4$ dependent, so this alternating multilinear expression in the five powers vanishes.

For the lower bound, [Drensky and Kostadinov](https://arxiv.org/abs/2601.07750) report no binary identity through degree 12. [Navascués and Vértesi, Table 1](https://arxiv.org/pdf/1509.04507#page=5) already print full dimension 8192 at degree 13. The same table's 3278 at degree 12 is inconsistent with that, since multiplication by a letter preserves a nonzero formal identity. Here is an independent certificate.

Any shorter identity could be padded to degree 13. Split by the number $k$ of $Y$ letters by scaling $Y$, and interchange $X,Y$ if necessary to obtain $k\le6$. Taking the linear coefficient after $X\mapsto X+tY$ raises $k$ by one and preserves identities. On words viewed as $k$-subsets of the 13 positions, this operator $U$ sums all one-element additions. Its adjoint $L$ sums deletions. Off-diagonal terms cancel in $LU-UL=(13-2k)I$, making $U$ injective for $k<6$. Thus testing $k=6$ suffices.

The following square evaluation minor has determinant **46314 modulo 65521**. A nonzero minor modulo an integer gives a nonzero integer minor and hence independence over the complex numbers. The 1716 columns are the balanced words. Rows are successive matrix entries on deterministic pairs. Integer magnitudes in the delayed elimination stay below $(1716+1)65521^2$, inside signed 64-bit range.

~~~python
from itertools import combinations
import numpy as np
p, N, z = 65521, 1716, 1
W = list(combinations(range(13), 6))
M = np.empty((N,N),dtype=np.int64)
for b in range(0,N,16):
    T = np.empty(32,dtype=np.int64)
    for i in range(32):
        z = 16807*z % 2147483647
        T[i] = z % p
    A = np.eye(4,dtype=np.int64)
    for j in range(13):
        A = A @ T.reshape(2,4,4)[[int(j in w) for w in W]] % p
    M[b:b+16] = A.reshape(N,16).T[:N-b]
det = 1
for j in range(N):
    a = int(M[j,j]) % p
    det = det*a % p
    row = (M[j,j+1:] % p)*pow(a,-1,p) % p
    M[j+1:,j+1:] -= (M[j+1:,j,None] % p)*row
print(det)
~~~

**Four letters, $D=16$. Length 72 suffices.** Substitute the following ordered 32 words into $s_{32}$. Their displayed concatenation occurs exactly once. The 12 trigrams can occur only in the first 36 positions at the specified alignments. The remaining factorization is checked by exhaustively removing matching prefixes.

~~~python
W = """131 232 010 212 313 020 030 121 323 303 202 101
22 3 02 23 31 20 13 2 11 0 21 03 30 01 10 33 1 12 00 32""".split()
z = ''.join(W)
assert [i for i in range(70) if z[i:i+3] in W[:12]] == list(range(0,36,3))
def count(i, left):
    if not left: return int(i == len(z))
    return sum(count(i+len(w),left-{w}) for w in left if z.startswith(w,i))
assert count(36,set(W[12:])) == 1
~~~

This minimizes total degree among direct substitutions of distinct nonempty words into $s_{32}$, since only four words have length one and sixteen have length two. The shortest arbitrary identity could be shorter.

## 4. What the tester costs, and what is already known

- A repeated dilation can reproduce each individual use while correlating the sequence. [Rybár and Ziman](https://arxiv.org/abs/0808.3851) study repeatability. [Vieira et al.](https://quantum-journal.org/papers/q-2024-01-10-1224/) bound repeated measure-and-reprepare statistics for an effective environment using a hierarchy of semidefinite programs. Access to emitted purifying systems changes the discrimination problem, as [del Toro, Quintino and Bavaresco](https://arxiv.org/abs/2609.40218) demonstrate. Here the bath stays inaccessible.
- The cut-and-glue construction of [Navascués and Vértesi](https://arxiv.org/pdf/1509.04507#page=6) and the sequential probes of [Navascués, Appendix C](https://arxiv.org/pdf/1710.02470#page=7) use central polynomials to obtain a scalar multiple of the identity. The present event requires a zero matrix for every allowed mechanism.
- A direct implementation stores $n$ completed slots and uses a collective measurement. This gives an upper bound on storage. The one-bit report does not bound coherent memory, gates or precision. [Bisio et al., Theorem 3](https://arxiv.org/abs/1112.3853) characterize strategy memory cost across multiple steps with classical assistance. Our counting argument does not solve that optimization. A click excludes this precise family under the apparatus assumptions. It cannot certify independence against unrestricted alternatives.

The calculations above concern mathematical models. They establish neither experimental performance nor priority for these bounds.
