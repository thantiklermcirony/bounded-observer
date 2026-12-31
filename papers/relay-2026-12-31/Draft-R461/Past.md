# What keeping one earlier reading changes

**Daniel John Murray · The Bounded Observer · R461 · Written results for review**

[Finite theorem](Main.md) · [Test plan](Test.md) · [Exact arithmetic](past.py) · [Results](past.txt) · [Prior work](Context.md)

## 1. A box of six

A mixture of independent and identically distributed (iid) copies means the box can draw a hidden preparation once, then use that same preparation independently on all its tracks. The finite dimension theorem does not imply this property.

For a concrete example, give each particular six-bit string with $j$ ones probability
$$
 w_j=\frac{15\cdot3^{6-j}+(-1)^j5^{6-j}}{16\cdot4^6}.
$$
These 64 weights are positive. For odd $j$ use $15>(5/3)^5$. They sum to one by the binomial theorem. Place the bits on the diagonal of a six-qubit density in the computational basis. The local algebra can be the full two-by-two matrices.

**Every unconditioned two-block test in Main passes with floor $1/2$.** Write $H(t)=\mathrm{diag}(1-t,t)$. Algebraically the density is
$$
 (15H(1/4)^{\otimes6}+H(-1/4)^{\otimes6})/16.
$$
The second term alone is unphysical. This is a linear identity for the calculation. Apply any identical filters on disjoint blocks of equal width at most three, tracing out everything except the output qubit of each. For each formal summand, the two outputs have form $T\otimes T$ with $T$ Hermitian and unnormalized. The swap numerator is $`\mathrm{Tr}\, T^2`$, the success denominator $`(\mathrm{Tr}\,T)^2`$. The former is at least half the latter even for an indefinite Hermitian matrix. Add with the two positive coefficients. Random replacement by unbiased bits attains equality.

**Independent copies are impossible, even allowing a common random preparation.** Measure the same bit on each carrier. Let $m_j$ be the probability of ones on the first $j$ trials. An iid mixture gives $m_j=\mathbb E[t^j]$ for a random $t\in[0,1]$. Here
$$
 m_1=7/32,\quad m_2=1/16,\quad m_3=7/512,\qquad
 m_3-m_2/2+m_1/16=-1/256 .
$$
This would be the expectation of $t(t-1/4)^2$. For $j$ ones in a triple, the score $\mathbf1_{j=3}-\binom j2/6+j/48$ estimates this quantity. Its range has length $11/16$, so the first three bits have total variation distance at least $1/176$ from every iid mixture.

**The observer can expose the difference by keeping one bit.** Require the first bit to be one. This succeeds with probability $7/32$. Each of the next two bits $X,Y$ now has mean $2/7$ and their product has mean $1/16$. Turn a bit $x$ into a random sign with mean $g(x)=(7x-2)/5$. Independently make this change on both sides. The chance of equal signs is

```math
 q_*=\frac{1+\mathbb E[g(X)g(Y)\mid\text{first}=1]}2
 =\frac{77}{160}=0.48125.
```

In an iid mixture, conditioning updates the common preparation distribution. Given the updated component the two signs are still independent with equal mean, so their mean product is nonnegative. This is a strict separation using the same apparatus with one extra retained fact. It requires no quantum interference.

## 2. An exact binary criterion

For binary exchangeable records of length $N$, require a match probability of at least half for any pair of identical independently randomized binary-output functions on disjoint blocks after a prescribed result on a disjoint common prefix. Test all functions including those that ignore inputs. A zero probability prefix imposes no condition. Under this rule a mixture of iid bits exists **if and only if** the tests pass. The following two families suffice.

| Supply | Prefix | Width of each block |
|---|---|---|
| $2m$ | empty | $m$ |
| $2m$ | one then zero | $m-1$ |
| $2m+1$ | one, or zero, tested separately | $m$ |

A zero-width test is automatic. These are operating instructions for the classical binary moment criterion, closely related to [Leonetti, Theorem 3](https://arxiv.org/pdf/1603.08442#page=4). They make no assertion for arbitrary coherent qubit states.

For the proof define the linear functional $L(t^j)=m_j$ through degree $N$, with $m_0=1$. By inclusion and exclusion a specified pattern of $i$ ones and $j$ zeros has probability $L(t^i(1-t)^j)$. In particular $L$ determines the whole law. Any polynomial $f$ of degree at most $s$ is realized up to positive rescaling as the iid expected sign on $s$ bits. Replace $t^j$ by the product of the first $j$ input bits, divide by at least the sum of absolute coefficients and use that bounded number as conditional sign mean. Thus the two-block tests, after multiplying by the prefix probability, require

```math
\begin{array}{ll}
N=2m &: L(f_m^2)\ge0,\quad L(t(1-t)f_{m-1}^2)\ge0,\\
N=2m+1 &: L(tf_m^2)\ge0,\quad L((1-t)f_m^2)\ge0 ,
\end{array}
```

for all real polynomials up to the indicated degree. This follows by expanding in disjoint products before applying $L$. If the prefix never occurs its weighted expression is identically zero.

These tests imply $L(p)\ge0$ for every polynomial of degree at most $N$ nonnegative on $[0,1]$. Indeed
$$
 (1+y^2)^N p\left(y^2/(1+y^2)\right)
$$
is an even nonnegative polynomial of degree at most $2N$. Factor conjugate roots and split the even multiplicities of real roots to write it as a sum of two real squares of degree at most $N$ in the factors. The zero case is immediate. Average at $y$ and $-y$ to split each factor into even and odd parts, giving squares of $A(y^2)$ and $yB(y^2)$. Substitute $y^2=t/(1-t)$ and multiply by $(1-t)^N$. The two degree bounds give exactly the types above, with equality at endpoints by continuity. This is the interval sum-of-squares argument.

If the moment vector lay outside the compact convex hull of $(1,t,\dots,t^N)$, separation would give such a polynomial with negative value under $L$. Hence an iid mixture exists, with at most $N+1$ components by the affine dimension bound. Conversely any iid mixture passes by conditioning and squaring the sign mean.

## 3. A third possible record changes the answer

For every $N\ge3$ there are exchangeable diagonal three-symbol sources that pass **all** common-prefix comparisons at floor $1/3$ yet admit no iid mixture. The common prefix here is a disjoint block used to decide whether to proceed or which identical filter to apply. No coherent system from the prefix is fed to the two probes. For a fixed message the choices on the probes are independent. The general separation and polynomial obstruction are already present in equivalent tensor language in [Gulati, Nechita and Pellegrini, Theorems 4.10, 4.20 and 4.29](https://arxiv.org/pdf/2602.15800). We give concrete source weights and a direct extension procedure.

Write $t_{ij}$ for unnormalized weight per ordered word with $i$ symbols X, $j$ symbols Y and remaining symbols Z. For length three use the following triangle with rows $i$ and columns $j$ from zero.

```math
\begin{pmatrix}5&6&11&77\\6&4&3&\\11&3&&\\77&&&\end{pmatrix}
```

The normalizer is 303. Conditional on an initial X, Y or Z the last two symbols have unnormalized joint matrices, in order X,Y,Z,

```math
 H_X=\begin{pmatrix}77&3&11\\3&3&4\\11&4&6\end{pmatrix},\quad
 H_Y=U H_X U^T,\quad H_Z=\begin{pmatrix}11&4&6\\4&11&6\\6&6&5\end{pmatrix}
```

where $U$ interchanges X and Y. All three are positive definite, with determinants 1, 1 and 21. However, for iid symbol probabilities $x,y,z$, the Motzkin form
$$
 M=x^2y+xy^2+z^3-3xyz
$$
is nonnegative by arithmetic and geometric means. Its expected value inferred from the four ordered word probabilities is $(3+3+5-12)/303=-1/303$. No iid mixture can reproduce those frequencies. On observed triples score ZZZ by 1, two X and one Y or vice versa by $1/3$, three different by $-1/2$, and everything else by zero.

**Extension in length.** Require all matrices

```math
 [t_{a+i+i',b+j+j'}]_{i+j,\ i'+j'\le s},\qquad a+b+2s\le N ,
```

indexed by nonnegative pairs, to be positive definite. For $N=3$ the nontrivial cases are the three displayed matrices up to ordering. Suppose the triangle is filled to degree $L-1$ with $L\ge4$. Set $t_{i,L-i}=C_L i!$. When $a+b+2s=L$ and $s>0$, the part of the new matrix of degrees at most $s-1$ is positive definite by induction. Its cross entries with degree $s$ are fixed. The last diagonal block is $`C_L[(a+i+i')!]_{0\le i,i'\le s}`$, a positive definite Gram matrix of monomials for weight $u^a e^{-u}$ on the positive line times $C_L$. Thus a sufficiently large common $C_L>0$ works by Schur complements, including the trivial scalar cases. Normalize the resulting ordered word weights by their sum $Z_N$. These are separate boxes for each length. They need not be consistent as marginals.

**Why arbitrary comparisons pass.** Fix a past and take two blocks of length $s$. If there are unused positions, sum over their contents. Each fixed assignment gives a positive matrix as above on counts, with $a,b$ counting the fixed X and Y. Repeating rows and columns for words with the same counts preserves positive semidefiniteness. Filtering on the disjoint past contributes nonnegative weights, since inputs are diagonal. Write $H$ for the resulting joint matrix on the two blocks. For any local quantum filter producing one three-level output, let $T_u$ be its unnormalized output on word $u$ and $B_u=T_u-I\mathrm{Tr}(T_u)/3$. The swap numerator minus one third of double success is
$$
 \sum_{u,v} H_{uv}\mathrm{Tr}(B_u B_v)\ge0 ,
$$
a pairing of positive semidefinite matrices. In contrast the mean inferred for $z^{N-3}M$ is $-1/Z_N$. Conditioning on the first $N-3$ symbols all Z recovers exactly the displayed triple. This proves the obstruction for every finite length.

The [integer checks](past.txt) expose a large practical cost. At $N=9$ the particular recursion already gives this prefix probability below $10^{-52}$. There is no claim that all such constructions cost this much. Even knowing the correct test can leave the required evidence beyond the observer's reach.
