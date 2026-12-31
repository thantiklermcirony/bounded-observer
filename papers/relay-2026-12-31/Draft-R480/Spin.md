# The last recoverable window for every input spin

**R480 · [Certificate](spin.py) · [Output](spin.txt)**

For the fixed turn $`\begin{pmatrix}3&-4\\4&3\end{pmatrix}/5`$, the threshold is **13 hidden ages for every known pure spin in the two-dimensional active sector**. This includes arbitrary complex superpositions. Requiring the *same* recovery to handle every spin changes the answer to **six ages**. A fixed full-rank mixed launch spin with no accessible purification also has threshold six.

These are exact possibilities with a success flag. They give no practical lower estimate for the probability of success. The source, carrier and displays are available after the evolution. The age is hidden among $0,\ldots,N-1$ with positive weight on every age. The launch is at vertex zero in the given route and right flip sector. There is no auxiliary input. A fixed isometric encoding of the output, such as the equivalent right Bell display construction, does not change these feasibility statements.

## 1. A dimension test

Use the compressed step and the four launch columns of the companion turn.py. In the scaled spin coordinates a nonzero complex pair $(a,b)$ represents the ray of $a u+b\sqrt5 w$, with $u,w$ the two orthonormal Hadamard vectors. Let $V_t=[x_t,y_t]$ be the two launched source columns at age $t$. Their entries are linear in $a,b$ after dropping common scalar normalizations. Multiplying $V_t$ by a nonzero age-dependent scalar changes no feasibility test here.

A successful recovery row pair $`K=\begin{pmatrix}k_0\\k_1\end{pmatrix}`$ has to satisfy $KV_t=\lambda_t I$ at every age. Indeed the Choi matrix of a successful exact operation is a positive multiple of a rank-one maximally entangled projector. Every Kraus vector of the age mixture must lie on that line. Therefore allowing several successful Kraus operators cannot rescue a case where every individual $K$ gives only zeros. Conversely a solution with some $\lambda_t\ne0$ gives a physical operation after extension from the accessible subspace and multiplication by a sufficiently small nonzero constant. This handles the nonorthogonal compressed basis as well.

Concatenate the blocks in increasing order of age.

```math
 S_N=[V_0,\ldots,V_{N-1}],\qquad
 H_N=\left[\ \begin{pmatrix}y_t&0&x_t\\0&x_t&-y_t\end{pmatrix}\ \right]_{t=0}^{N-1}.
```

The row vector $[k_0,k_1]$ annihilates $H_N$. Its dimension of freedom is $40-h$ where $`h=\mathrm{rank}\,H_N`$. The subspace giving all scalars zero has dimension $40-2r$ where $`r=\mathrm{rank}\, S_N`$. The achievable vector of success amplitudes thus has dimension $2r-h$. The uniform computation gives the following table.

| Ages | $r$ | $h$ | Dimension of success amplitudes |
| --- | ---: | ---: | ---: |
| $1\le N\le9$ | $2N$ | $3N$ | $N$ |
| 10, generic spin | 20 | 30 | 10 |
| 10, exactly 20 exceptional spin rays | 19 | 30 | 8 |
| 11 | 20 | 33 | 7 |
| 12 | 20 | 36 | 4 |
| 13 | 20 | 39 | 1 |
| $N\ge14$ | 20 | 40 | 0 |

For the threshold alone it suffices that $S_{11}$ has rank 20 and $H_{14}$ has rank 40 uniformly. At 13 ages there are only 39 constraints. Restrict any successful 13-age protocol to a shorter window with care, since its nonzero amplitudes might lie at discarded ages. The table and Section 3 settle every shorter window separately.

## 2. How a finite calculation proves a statement about all complex rays

The compressed step times its common denominator has entries in the Gaussian integers. The script starts from that matrix. Each maximal minor of size $m$ is a homogeneous polynomial of degree $m$ in $a,b$. On $a=1$ write $z=b$. A pair of such polynomials of full degree $m$ with no common complex root certifies full rank for all finite $z$. A nonzero leading coefficient also handles the missing ray $a=0$.

Reduce the Gaussian integers to the field of 65,537 elements by sending $i$ to $256$. The script tests primality by trial division, verifies $256^2=-1$ in the field and checks that the discarded denominators of the step are nonzero there. For a selected minor, evaluate its determinant at $z=0,\ldots,m$ and interpolate. The script checks all $m+1$ values, the leading coefficient directly and an additional spin. All field operations are exact. The largest inner products in the array operations use 20 bounded integer products and stay within signed 64-bit range.

If the two reductions keep full degree and have polynomial gcd of degree zero, their Sylvester determinant is nonzero modulo the chosen prime. The original Gaussian-integer determinant therefore cannot vanish. Equivalently the polynomial combinations of the two minors with multipliers of degree below $m$ span all polynomials of degree below $2m$ over the complex numbers. A common complex root would make this impossible. This checks complex rays far beyond the finite test points. The same reasoning with a polynomial and its derivative certifies simple roots when their reduced gcd is constant.

For reproducibility, transpose each tall matrix first and take two square minors on consecutive columns. With zero-based indices the first minor always starts at zero.

| Matrix | Minor size | Second start |
| --- | ---: | ---: |
| $S_9$ | 18 | 1 |
| $S_{11}$ | 20 | 1 |
| $H_{13}$ | 39 | 1 |
| $H_{14}$ | 40 | 2 |
| $H_{12}$ with one scalar column appended | 37 | 1 |

In each pair the two polynomials have full degree and constant gcd after reduction. The ranks extend to earlier or later ages by column independence or full row rank. For $S_{10}$ the single square determinant has degree 20 and only simple roots, all finite. At those roots its rank falls by exactly one, since a rank loss of two would make every cofactor vanish and hence also the first derivative.

## 3. An age can be excluded even when the window succeeds

Append to $H_N$ the scalar column $c_t=\binom{x_t}{0}$, denoting vertical stacking of two blocks. A rank increase means that some row pair satisfying the constraints has $\lambda_t\ne0$.

At 12 ages each of the 12 augmented matrices has full column rank for all spins. For a fixed spin the forbidden choices of row pair, one kernel for each $\lambda_t$, are finitely many proper linear subspaces. Their union cannot cover the space over $\mathbb C$. Thus one successful Kraus operator can have nonzero amplitude at every age, also for every shorter window.

At 13 ages the allowed row pair is unique up to normalization. For each age define $Q_t=\det[H_{13},c_t]$. A zero of $Q_t$ forces the unique solution to have $\lambda_t=0$. Each of these 13 homogeneous determinants has exactly 40 distinct finite complex roots, and the sets are pairwise disjoint. They also avoid the 20 roots of $\det S_{10}$. The script checks all 14 derivatives and all 91 pairs of polynomials by the preceding gcd test.

Hence exactly **520 spin rays** miss one age each at $N=13$. Even there the other twelve ages succeed with nonzero probability. All remaining rays allow strictly positive success at every one of the 13 ages. The three spins used in the initial calculation have coordinates $(1,0),(0,1),(1,-i)$ and avoid every exceptional set. At 14 ages every spin fails, even under the weaker requirement of positive average success.

## 4. Losing access to the preparation cuts the threshold to six

Suppose there must be one fixed successful operation for all spin preparations. Each successful Kraus operator must satisfy both spin basis systems at once. The same necessity holds if a single known mixed spin has rank two and the preparing label or purification is inaccessible. Its two positive-weight eigenvectors span spin space, so the rank-one Choi argument imposes the constraints on both. Solving both systems gives the scalar identities for every superposition by linearity. Strict positivity for all inputs uses the four operators constructed below.

Let $\widehat H_N=[H_N(1,0),H_N(0,1)]$. At seven ages its first 40 columns have determinant 55,235 modulo 65,537. Thus every possible row pair vanishes on the accessible coordinates for seven or more ages. At six ages it has 36 columns. Append both spin scalar columns at any two distinct ages. Every one of the 15 resulting square determinants is nonzero modulo the same prime, as listed in [the output](spin.txt).

Therefore the four-dimensional space annihilating $\widehat H_6$ permits arbitrary amplitudes on both spin basis vectors at any chosen pair of ages. In particular, take a basis of four successful row pairs and scale them together so the operation is trace nonincreasing. At each individual age the four scalar functionals span the spin dual. Their squared magnitudes cannot all vanish on a nonzero spin vector. This one recovery has strictly positive success at every age for every spin, including mixed states. Restricting to shorter windows preserves that property.

The factor of two in these window thresholds comes from imposing two independent sets of spin constraints and verifying that their combined ranks reach the available dimension. It is specific to the given dynamics, preparations and accessible output. No statement about a spin initially entangled with an accessible extra register is needed here.
