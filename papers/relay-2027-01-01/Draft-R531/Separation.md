# When the verifier may be correlated with the readers

**R531 · Test with an externally written word**  
[Small verifier](Small.md) · [Counterexamples](Counter.md) · [Designs](Examples.md)

Unlike [the internal test](Inside.md), writing a word $u\in\mathbb F_2^n$ prepares an arbitrary finite quantum state $\rho_u$ of verifier and three readers. A fixed measurement $(E_{v,y})$ returns a mask and sign. Send $s,t,s+t+v$, one mask per reader, with $s,t$ fresh independent uniform binary words independent of state and verifier. The three signs returned have product $R$. No other communication occurs. Count all retained controls.

Write $\chi_x(v)=(-1)^{x\cdot v}$, $e=\Pr[y\ne\chi_u(v)]$ and $\ell=\Pr[R\ne y]$. Define

$$
S_x=\sum_{v,y} y\chi_x(v) E_{v,y},\qquad
k=\max\left(1,\max_{u\ne x,\ b=\pm1}\lambda_{\max}(S_u+bS_x)\right).
$$

The $S_x$ are Hermitian contractions. If $k<2$, local word measurements exist whose simultaneous probability $G$ of correctly decoding the actual $u$ satisfies

```math
\boxed{G\ge [1-2(e+\ell)/(2-k)]_+^2}.
```

The positive part is $\max(0,\cdot)$. The source distribution is arbitrary. The resource bounds below use uniform input.

## Proof

Let $A_s,B_t,C_r$ be the readers' Hermitian sign contractions. Put $a_x=2^{-n}\sum_s\chi_x(s) A_s$ and similarly $b_x,c_x$. Character orthogonality gives $\sum_x a_x^2=2^{-n}\sum_s A_s^2\le I$. Write $K_x=a_x\otimes b_x\otimes c_x$ and $D_x=|K_x|$. At fixed $x$ the factors act at different sites, so $2|abc|\le a^2+b^2$ for scalar contractions gives $\sum_x D_x\le I$.

Averaging over $s,t$ keeps only a common frequency $x$ and contributes $\chi_x(v)$. Hence

```math
1-2\ell=\mathbb E_u\sum_x\mathrm{Tr}\,\rho_u(S_x\otimes K_x),\quad
1-2e=\mathbb E_u\mathrm{Tr}\,\rho_u(S_u\otimes I).
```

Split the reader identity into positive terms $(D_x\pm K_x)/2$ and remainder $I-\sum_xD_x$. In the sum of scores the associated verifier operators are $S_u\pm S_x$ and $S_u$ respectively. For $x=u$ their upper bound is $2I$, otherwise $kI$, including the remainder. With $`H=\mathbb E_u\mathrm{Tr}\,\rho_u(I\otimes D_u)`$,

$$
(1-2e)+(1-2\ell)\le k+(2-k)H .
$$

Measure the three local lists of squared Fourier coefficients, assigning each positive remainder to a fixed word. Joint recovery is at least the expectation of $D_u^2$, hence at least $H^2$ by variance positivity. These measurements do not depend on $u$. They pull back to any earlier complete local cut by channel adjoints if only fixed local channels intervene. A route around a cut invalidates that inference.

For the exact sign-only contract, $k=2$ precisely when a perfect state for some word $u$ can also have $\chi_{u+x}(v)$ constant on its mask support for a distinct $x$. Equality for the sum forces equality in each summand and conversely. Equivalently every perfect state's mask support must span affinely to avoid this obstruction. With perfect preparations available for every word, use the ambiguous state at $u$, supply readers with $x$ instead and reverse one reader's orientation if the constant is negative. Use the genuine word elsewhere. At least two readers then cannot distinguish inputs $u,x$ despite perfect scores. If specific frequencies are required, this change may violate them. [Counter.md](Counter.md) treats examples preserving full uniformity.

## A five-qubit example

For an affinely spanning list of $m$ masks $a_i$ use basis states indexed by list position. Prepare

$$
\psi_u=m^{-1/2}\sum_i\chi_u(a_i)|i\rangle.
$$

For ordered pairs $i,j$ and sign $y$ use outer products of $(|i\rangle+y|j\rangle)/\sqrt{4m}$, returning mask $a_i+a_j$. Summing over signs cancels the cross terms, so all effects together sum to identity. Each ordered pair has probability $1/m^2$ with the correct sign. Subtracting the two sign effects and summing with $\chi_x(a_i+a_j)$ gives $S_x=|\psi_x\rangle\langle\psi_x|$. Therefore

$$
k=1+\alpha,\qquad \alpha=\max_{d\ne0}\left|m^{-1}\sum_i\chi_d(a_i)\right|<1
$$

by the two-vector Gram matrix and affine spanning. At $e=0$ the verifier marginal is its unique top state, hence independent of readers given $u$. Averaging the two labels now gives the factor $\langle\psi_u,S_x\psi_u\rangle\le\alpha^2$ at every wrong word. Thus $1-2\ell\le H+\alpha^2(1-H)$ and $`G\ge[1-2\ell/(1-\alpha^2)]_+^2`$.

For sixteen bits the zero and sixteen unit labels use only 17 dimensions, reaching [the height bound](Height.md). The [32-label design](Examples.md) uses all five qubits and gives $`G\ge95.48\%`$ when $e+\ell\le0.005$. Still, guessing a uniform input from that verifier alone succeeds with probability at most $32/65536$ by summing traces of its guessing effects. The masks are not uniform over all subsets. R530's nine-qubit minimum applies to that different task. [Separation.lean](Separation.lean) checks the scalar estimates and finite sums. Operator identities and the measurement argument are on paper.
