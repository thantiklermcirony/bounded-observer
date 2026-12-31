# How many bags recover a hidden switch?

**Daniel John Murray · Bounded Observer R548 · 1 January 2027 · Mathematical draft for review**

[Finite comparison theorem](Occupations.md) · [Calculation](occupations.py) · [Transcript](occupations.txt)

Assume the finite-group setting of [Occupations](Occupations.md), with common real singleton values and an exact trace mixture. A **mode** means one character of dimension $d$ up to simultaneous complex conjugation. The observable count is the number of modes of positive weight. Splitting a mode into two identical copies is undetectable.

From the singleton table one can compute all possible modes. Suppose their number is $M$. Exactly $M-1$ additional scalar bag scores suffice in the worst case to recover both the weights and the number present. There is also an exact bound on the largest bag needed. With at most $r$ active modes, the sharp worst case over finite groups in dimension $d$ is
$$
\min\big(2\lfloor d/2\rfloor,\ 4r-2\big).
$$
All claims concern exact values. Measurement noise and the conditioning of the interpolation are separate questions.

## 1. The possible models are a grid with one reflection

Expand $`s(g)=S(\{g\})`$ in the irreducible characters of $G$ by character orthogonality. A self-conjugate irreducible has its multiplicity fixed. On each distinct pair of non-self-conjugate irreducibles $(\psi_j,\bar\psi_j)$, the coefficients of $s$ are both $m_j/2$, where $m_j$ is the sum of their multiplicities. Keep the pairs with $m_j>0$. Every allowed character is obtained by choosing
$$
0\le n_j\le m_j,\qquad n_j\in\mathbb Z,
$$
and assigning $n_j$ copies to $\psi_j$ and $m_j-n_j$ to its partner. All choices keep dimension $d$. Write $x_j=2n_j-m_j$. The character is

```math
\chi_x(g)=s(g)+i\sum_j x_j\mathrm{Im}\,\psi_j(g).
```

Global conjugation identifies $x$ with $-x$. There is a fixed point precisely when all $m_j$ are even. Thus
$$
M=\frac{\prod_j(m_j+1)+\mathbf1_{\text{all }m_j\text{ even}}}{2}
\le 2^{d-1}.
$$
Indeed $D=\sum_j m_j\le d$ and $\prod_j(m_j+1)\le2^D$. Equality in the mode bound is attained on $C_{2d+1}$ by choosing one member from each of its $d$ nontrivial conjugate pairs and giving positive weight to every orbit. With no pairs, $D=0$ and $M=1$.

## 2. Which moments are actually available?

Lift the mode law to the grid by splitting each two-point orbit equally. This symmetric probability gives the score on a bag as the expectation of the complex product of its character values. Odd total moments of $x$ vanish. Every score on $k$ loops is a linear combination of moments of degree at most $k$.

Conversely, every such moment can be recovered from those bags. Character orthogonality expresses $x_j$ as
$$
x_j=\frac1{|G|}\sum_{g\in G}
\big(\overline{\psi_j(g)}-\psi_j(g)\big)\chi_x(g).
$$
Multiply these formulas and take the expectation. Every product of characters in that expansion is read by a bag of the corresponding size after averaging. Thus the use of complex algebra in the calculation requires only measured real scores.

## 3. Exact largest bag size for fixed singleton data

A polynomial basis for functions on the grid is given by monomials with individual degrees $0\le b_j\le m_j$, by univariate interpolation in succession. The invariant functions have the subbasis with $\sum_j b_j$ even. These functions describe all mode indicators. It follows that the largest needed size is
$$
B=2\lfloor D/2\rfloor .
$$
For $B=0$ the singleton table determines everything. Otherwise all of the required queries can be made at the **one** size $B$ by padding smaller bags with idle loops and dividing by the corresponding power of $d$.

This maximum is necessary for arbitrary weights on that grid. Choose $b_j\le m_j$ with total $B$ and put $a_j=m_j-b_j$. Take the signed array
$$
q(n)=\prod_j (-1)^{n_j}\binom{m_j}{n_j} P_{a_j}(n_j)
$$
where $P_0=1$ and $P_1(t)=2t-m_j$ in coordinate $j$. Here either all $a_j=0$ or just one is one. By reflection the sign multiplier is $(-1)^{D+\sum a_j}=1$. Finite differences give $\sum_{t=0}^m(-1)^t\binom mt p(t)=0$ for $`\deg p<m`$. Thus the array annihilates all moments of total degree below $B$. In at least one coordinate the monomial has degree below $b_j$, and multiplication by $P_{a_j}$ still leaves degree below $m_j$. The array is nonzero and has total zero. Move from the uniform grid law along this signed array to the first boundary of the probability simplex. The two laws agree below $B$ yet have different numbers of occupied orbits.

In particular the sharp worst-case bound at fixed $d$ is $2\lfloor d/2\rfloor$. One pair with $m_1=d$ on $C_4$ already attains it.

## 4. Number of queries

Form a matrix whose columns are the $M$ modes and whose rows give their real scores on each bag through size $B$. Include the row of ones for normalization. The interpolation argument proves rank $M$. Select $M-1$ independent rows in addition to the normalization row by ordinary elimination. These are actual bags. Solving the resulting square system gives all weights, including zeros, so counting the positive ones recovers the number present.

Fewer scalar bag values cannot guarantee even the count. Run any deterministic querying procedure on the uniform mode law. With fewer than $M-1$ queries its recorded rows and the normalization row have a common nonzero null direction. Move along it until a mode vanishes. Every answer is unchanged, so even adaptive choices follow the same sequence on this second law. The numbers of active modes differ.

## 5. Few active modes

Suppose at most $r\ge1$ modes are active. The quadratic products $x_i x_j$ separate all orbits, since $xx^T=yy^T$ implies $x=\pm y$. Choose a real linear combination $t(x)$ of these products that separates the entire finite orbit set. Only finitely many proper hyperplanes of coefficients are excluded. Two candidate distributions together use at most $2r$ values of $t$. Moments of $t$ through degree $2r-1$ distinguish them by the Vandermonde determinant. They use bags of size at most $4r-2$. Recovery can be performed by solving the linear moment equations on each possible support of size at most $r$ and retaining the unique nonnegative law. Combine this upper bound with section 3.

For sharpness at fixed $d,r$, take $C_4$ with $m_1=d$ and generator character value $i$. Choose
$$
\ell=\min(\lfloor d/2\rfloor+1,2r)
$$
distinct possible squared imbalances $`u_1<\cdots<u_\ell`$, where $u=x_1^2$. Set
$$
q_j=\frac{1}{\prod_{i\ne j}(u_j-u_i)}.
$$
Lagrange interpolation, comparing the highest coefficient, gives $\sum_j q_j u_j^h=0$ for $0\le h<\ell-1$ and one at $h=\ell-1$. The signs alternate, so the positive and negative parts each use at most $r$ modes. Normalize these parts separately. They agree on every bag of size below $2(\ell-1)$ because their lower even moments agree. Repeating the generator $2(\ell-1)$ times distinguishes them. This gives the stated sharp worst-case bound.

The use of moments up to degree $2r-1$ has a direct analogue in grouped-sample identifiability. [Vandermeulen and Scott](https://arxiv.org/abs/1502.06644) prove a sharp bound for arbitrary mixtures of probability measures with groups from one shared component. Here the observed quantities are real parts of character products, and conjugation makes each separating coordinate quadratic. The finite group grid imposes a further ceiling. No claim of priority is made for the interpolation tools.

AI-assisted working mathematics. Independent review remains open.
