# How a chain of fields appears in one observable

**Daniel John Murray · The Bounded Observer · R214 · Analytical draft for review**

[Guide](README.md) · [Recover the chain using timed inputs](Sampling.md) · [Formal arithmetic](Power.lean)

If each field affects the next and each step can be inverted locally, the number of hidden steps has an observable signature. Every step adds two derivative orders. At the first constraint, the highest derivatives contain **the product of all the wave operators' principal polynomials**. This gives a test for common geometry even when the individual factors are not labeled.

## 1 · The chain assumption

Use $n\ge1$ scalar fields $u_1,\ldots,u_n$. Observe only $u_1$. On a common laboratory chart consider

$$
 P_i u_i+F_i(x,u_1,\ldots,u_i,u_{i+1})=0,\qquad
 P_i=A_i^{ab}(x)\partial_a\partial_b+C_i^a(x)\partial_a .
$$

Omit $u_{n+1}$ at the last site. Take smooth coefficients, $A_i^{00}=1$ with negative definite spatial blocks, and $\partial_{u_{i+1}}F_i\ne0$ for every $`i<n`$ throughout a small neighborhood. These include reciprocal nearest-neighbor potentials on regular branches. Use a Cauchy slice on which smooth local solutions exist for freely prescribed nearby smooth data. In the smooth semilinear system here one uses the common time and separate positive wave energies, bounded on a smaller chart, with local iteration of the nondifferentiated forces. No common spatial metric is assumed.

The claim concerns the **locally attainable family** of visible derivatives at the event within one branch. We give an active finite measurement alternative in [Sampling](Sampling.md) for a narrower linear class. A single unspecified passive history need not expose the family.

## 2 · Exact order and normal

Start with a candidate visible derivative list through order $2n$. For $`i<n`$ solve the $`i`$th equation pointwise for $u_{i+1}$ by the implicit function theorem, and differentiate to the necessary order. If $r_i=2(n-i+1)$, we recover the derivatives of $u_i$ through $r_i$. Each inversion uses two more derivatives of the visible history. All equations except the last hold to order $r_i-2$ by construction. The last has one scalar condition left.

Write $Q_i(\xi)=\xi^T A_i\xi$. When taking the highest derivatives the implicit inverse contributes $-1/\partial_{u_{i+1}}F_i$ and the wave term contributes $Q_i$. Derivatives of coefficients and earlier fields contribute only lower orders. Thus the derivative of the last constraint with respect to the highest visible derivative tensor, encoded as a homogeneous polynomial, is

```math
 \frac{(-1)^{n-1}}{\prod_{i<n}\partial_{u_{i+1}}F_i}\prod_{i=1}^n Q_i(\xi).
```

In particular the coefficient of the pure $`2n`$th time derivative never vanishes. At fixed lower derivatives the constraint is affine in the highest derivatives, since the last two differentiations of each already inverted field introduce its highest derivative linearly. For $n=1$ the original equation has that property.

There are no missing compatibility equations. Use the recovered traces with zero or one time derivative for each field as its initial derivatives. The equations determine all higher time derivatives in increasing total order and then increasing number of time labels. Earlier fields have more than enough derivatives and the next field is needed only through $r_i-2=r_{i+1}$. Thus the local Cauchy solution reproduces the proposed derivatives. Equivalently the number of free trace entries is

$$
 \sum_{i=1}^n\left[\binom{r_i+3}{3}+\binom{r_i+2}{3}\right]
 =\binom{2n+4}{4}-1.
$$

The identity subtracts consecutive counts of full spacetime derivatives at orders $r_i$ and $r_i-2$. The visible derivatives through order $2n-1$ are locally free since one can solve for the final pure time entry. The **first constraint order** fixes $n$ within this class. The normalized normal fixes the unordered quadratic factors by irreducibility as in [Interaction §2](Interaction.md). These statements hold pointwise for variable coefficients. They do not assign factor labels through a crossing, identify an absolute conformal scale or derive a gravity equation.

A broken link, a derivative of the next field in the coupling, an unmeasured branch of a network, a singular inverse or a restricted preparation can invalidate this count. Appending a decoupled field would leave the observed equations unchanged.

## 3 · A test using just four powers on each line

Write the normalized polynomial along a nonzero spatial label $k$ as

$$
 D(r,k)=\prod_{i=1}^n (r^2-a_i(k)r-b_i(k)),\quad
 a_i(k)=-2\sum_j A_i^{0j}k_j,\quad b_i(k)=-\sum_{j,l=1}^3 A_i^{jl}k_j k_l>0.
$$

Each factor has one positive and one negative root. Let $S_j$ be the sum of the $`j`$th powers of **all** roots counted with multiplicity. Then $S_0=2n$. If $D=r^{2n}+c_1r^{2n-1}+\ldots$, Newton's identities compute the next four sums from the top four coefficients after the leading one. With $c_j=0$ beyond the degree,

$$
 S_j=-j c_j-\sum_{l=1}^{j-1}c_l S_{j-l}.
$$

This follows by expanding $D'/D$ in inverse powers of $r$ and multiplying by $D$. No root pairing is needed.

For a candidate quadratic compute

$$
 E(a,b)=S_4-2aS_3+(a^2-2b)S_2+2abS_1+b^2 S_0
       =\sum_\rho(\rho^2-a\rho-b)^2 .
$$

Two choices give the same zero test. The first is $a=2S_1/S_0,\ b=S_2/S_0-a^2/2$, as checked in [Power.lean](Power.lean). The second minimizes $E$ by solving

```math
 \begin{pmatrix}S_2&S_1\\ S_1&S_0\end{pmatrix}
 \binom{a}{b}=\binom{S_3}{S_2}.
```

The matrix is positive definite since distinct roots occur. If every factor agrees, both choices recover it. Conversely, zero residual forces every root into the same quadratic. Since each pair has distinct roots, every factor equals it. The replay reports the minimized value divided by $S_0$.

For any candidate with $E\le\delta^2$, each root has absolute polynomial error at most $\delta$. If positive and negative root magnitudes are at least $m>0$, then for every factor

$$
 |a_i-a|\le\delta/m,\qquad |b_i-b|\le\delta .
$$

Subtract the errors at the two roots to bound the slope of the difference of the quadratics. Interpolate to zero between the two roots to bound the intercept. For measured moments with absolute errors at most $e_j$, add $e_4+2|a|e_3+|a^2-2b|e_2+2|ab|e_1+b^2 e_0$ to the computed residual to get an upper bound on the true one. This holds for a candidate chosen using those same observations.

## 4 · Six lines, including both signs

Check the three basis labels and the three pairwise sums. The linear forms are fixed by the first three, and polarization recovers the spatial quadratic forms using all six. Thus six zero tests force a single principal geometry at the event. Any five lines can miss a nonzero perturbation in the six-dimensional space of spatial quadratic forms. A small perturbation preserves definiteness. These tests use both roots per line, whereas R213 counted positive roots on **directed** labels.

The demonstration takes three fields with equal drift. Two have $b=|k|^2$ and one has $b=|k|^2+0.7 k_2 k_3$ in the chosen coordinates. Five tests vanish. On $e_2+e_3$ the minimized mean square residual is $2(0.7)^2/9=0.108888\ldots$. The apparent common metric in the first five tests was an artifact of where we looked.

This is a criterion for **detecting** shared geometry. If all six tests vanish in a regular chain, the normalized principal forms coincide. The model permits nonzero results. What could require nature to give zero is a separate dynamical question.
