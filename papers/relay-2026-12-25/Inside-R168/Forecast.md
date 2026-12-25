# How soon is a later result forced?

**The Bounded Observer · R168 · Forecasts using only the ends of a wire**

[Overview](README.md) · [Actual wire](Wire.md) · [Short return test](Memory.md) · [Exact code](forecast.py) · [Results](forecast.txt) · [Lean error certificate](Future.lean)

Give a reader the two ends of each of two devices. Hide the number and kind of intermediate states. Supply a repeatable clock tick, a norm and a symmetry assumption. How long must the reader watch to predict which device will carry the stronger signal much later?

The two datasets come from the [five-site calculation](Wire.md). Call phase retained A and phase erased B. We withhold the gate formulas in the inference. For each device we supply exact endpoint responses at every integer time through a cutoff $N$, including time zero.

| Question | Last ambiguous cutoff | First sufficient cutoff |
| --- | ---: | ---: |
| Which contrast is larger at tick 128? | 4 | 5, B wins |
| Which is larger at tick 1,024? | 12 | 13, A wins |
| Are all future endpoint responses fixed for both? | 14 | 15 |

These are exact cutoffs **in the linear model class below**. An observer who knows the wire family has more information and can use the [two-tick test](Memory.md). With measurement error the table need not hold. Section 4 gives a separate certificate using only six quantities at two later times.

## 1. What the reader is given

In each device let $T$ be a single fixed self-adjoint operator with spectrum in $[0,1]$ on a real finite inner product space of unknown dimension. The two probes $l,r$ are orthonormal. We are given all four entries of the compression of $T^j$ to their span for $0\le j\le N$. They can be estimated in the wire by preparing at either end and reading either end on separate runs. An uninterrupted run and a sequence of intermediate measurements can give different answers.

Write $R_j$ for the mean of the two diagonal entries and $C_j=\langle l,T^j r\rangle$ for the signed transmission. Our decision compares $C_j$ for the two devices. In the actual wire the chance of success with the specified readout is $(1+C_j)/2$. We never optimize over an unknown terminal measurement. Consider the two unit vectors $u_\pm=(l\pm r)/\sqrt2$. By the spectral theorem,

```math
m_j^\pm=R_j\pm C_j=\langle u_\pm,T^j u_\pm\rangle
=\int_0^1 x^j\,d\mu_\pm(x).
```

Each measure is a probability measure. In the supplied tables the two return entries coincide through $N$. Consequently every pair of finite scalar solutions can be realized jointly in the allowed class. Put the two multiplication operators on orthogonal spaces, with $u_\pm$ the normalized constant functions, and reconstruct $l,r$ by the inverse rotation. The off-diagonal terms between these sectors vanish. This realizes all supplied entries.

This construction is essential for **ambiguity**. Alternative linear realizations need not be local quantum circuits of the original type. Imposing a particular contact rule or physical channel could move the decision earlier. Conversely, any bounds valid for the larger class apply to all its physical members.

## 2. The sharp interval at a chosen future time

Given $m_0,\ldots,m_N$, compute the least and greatest possible $m_t$ for integer $t>N$. These are classical moment bounds. See [Dette and Schorning, Lemma 2.1](https://arxiv.org/pdf/1306.4872#page=3). Here are the construction and its proof for these powers.

| $N$ | Lower nodes | Upper nodes |
| --- | --- | --- |
| $2k-1$ | $k$ free nodes | $0,1$ and $k-1$ free nodes |
| $2k$ | $0$ and $k$ free nodes | $1$ and $k$ free nodes |

Let $a,b$ indicate inclusion of 0 and 1, respectively. Let $s$ be the number of free nodes. Form the monic degree-$`s`$ polynomial $q$ orthogonal to powers $0,\ldots,s-1$ with weight $`x^a(1-x)^b\,d\mu`$. This linear system uses only the given moments since $2s+a+b=N+1$. Use the roots of $q$ and the included endpoints as nodes.

If the weighted support has more than $s$ points, the roots are simple and internal. Otherwise the product of the sign-changing linear factors in the open interval would have degree below $s$ and multiplying by it would give a nonzero integral of constant sign, contrary to orthogonality. At exactly $s$ points the roots equal that support. If a smaller support is detected by a singular moment matrix, a zero squared norm already identifies an annihilating polynomial as in Section 3. Use that smaller support and any included endpoints. Zero weights are allowed.

For clarity, the quadrature weights are the integrals of the nodal Lagrange polynomials. Division by $x^a(x-1)^b q$ proves exactness through degree $N$, because the quotient has degree at most $s-1$ and integrates to zero after multiplication by the divisor. The weights are nonnegative. For a free node $y$, test exactness on $x^a(1-x)^b(q(x)/(x-y))^2$. For either included endpoint, test $q^2$ times the factor vanishing at the other endpoint if included. Each test is nonnegative and isolates one node. Thus the rule itself is an admissible discrete measure. In the singular case the starting measure is already supported on the shortened list.

Interpolate $x^t$ with double conditions at the free nodes and single conditions at any fixed endpoints. The interpolation error has the sign of

$$
x^a(x-1)^b q(x)^2
$$

because the derivative of order $N+1$ of $x^t$ is nonnegative on $[0,1]$. Integrate to obtain the desired bound. Equality is achieved by the nodal rule. These same measures give the extrema for **all** later integer powers. The [code](forecast.py) computes their moments by the linear recurrence of the nodal polynomial, with rational coefficients and integer propagation. It never needs rounded roots.

To minimize $C_t$, use the lower rule for $m^+$ and the upper rule for $m^-$. Reverse them to maximize. Here are the resulting intervals, rounded for reading. The [integer checks](forecast.txt) use outward bounds before display rounding.

| Data through | Target | A | B |
| ---: | ---: | ---: | ---: |
| 4 | 128 | −0.179069 to 0.197599 | 0.005724 to 0.166651 |
| 5 | 128 | −0.093969 to 0.144919 | 0.166651 |
| 12 | 1,024 | 0.071556 to 0.267222 | 0.200000 |
| 13 | 1,024 | 0.219479 to 0.267143 | 0.200000 |
| 14 | 1,024 | 0.230198 to 0.266934 | 0.200000 |
| 15 | 1,024 | 0.266934 | 0.200000 |

The strict overlaps in rows one and three admit realized alternatives with either ordering. The next respective rows separate. Compatible sets shrink as observations accumulate, proving minimality.

## 3. When every future reading follows

For a unit probe $u$, a monic polynomial $q$ of degree $k$ has

```math
\|q(T)u\|^2=\sum_{i,j=0}^k q_i q_j m_{i+j}.
```

If this vanishes, the vector relation $q(T)u=0$ propagates under every power of $T$. Inner products with either probe give a recurrence for every later reading. This is the Gram matrix reason behind rank stabilization of Hankel data. For a general treatment see [Kimsey and Trachana, Corollary 5.66](https://d-nb.info/1259629767/34#page=51).

A shorter check is possible when a mode stays fixed. If $`\int(1-x)q(x)^2\,d\mu=0`$, then $(T-I)q(T)u=0$. This uses moments only through $2k+1$, one fewer than squaring the degree-$`(k+1)`$ polynomial. The earlier stop relies on the spectral bound from above.

For A, the plus and minus ranks are 8 and 6. The weighted plus test stops at 15 and the ordinary minus test at 12. For B the ranks are 3 and 2 with stops at 5 and 4. At 15 these relations fix even the future cross terms between sectors because their starting values are measured. The endpoint-generated spaces have dimensions 14 and 5 respectively. This counts linearly independent observable directions, with no claim to count physical sites, particles or conscious states.

The interval at 14 still varies at tick 1,024. Hence 15 is minimal for complete prediction in this class. The recurrence check at 128, 437, 438, 1,024 and 1,400 agrees with independent direct propagation. The [tail argument](Wire.md) proves A retains its lead at every tick from 438 onward. Every realization matching the exact data through 15 must share that entire endpoint history. Dynamics on orthogonal invisible directions remain free.

## 4. Finite accuracy changes the experiment

Replace A's step by $(2999/3000)T$. This is allowed in the comparison class. Every endpoint entry through tick 15 changes by at most $15/3000=0.005$ because $`\|T\|\le1`$. Yet at 1,024 the new contrast is smaller than B's. A near-zero determinant is a poor substitute for an exact zero. Even within the calibrated wire family any fixed finite precision over a finite interval can miss a sufficiently small positive erasure rate, which changes the limiting contrast by [continuity and the fixed spaces](Wire.md).

**A more stable design.** Take observations at $h$ and $2h$ to compare the two contrasts at $4h$. It suffices that the sampled step $T^h$ is self-adjoint with spectrum in $[0,1]$. For example, an even power of a self-adjoint contraction has this property. The probes are still orthonormal. This bound needs no equality of the two return entries. Use their average if they differ.

Let $(a,b)=(R_h,C_h)$ and $(c,d)=(R_{2h},C_{2h})$ for A. Let $(e,f)=(R_{2h},C_{2h})$ for B. Then

$$
C^A_{4h}-C^B_{4h}\ \ge\
S=\frac{42c+150d-39a-89b-3}{64}-\frac{e+f}{2}.
$$

Indeed, on $[0,1]$,

$$
3x^2-2x\le x^4\le\frac{27}{16}x^2-\frac{25}{32}x+\frac3{32}.
$$

The nonnegative differences factor respectively as $x(x-1)^2(x+2)$ and $(x-1/4)^2(1-x)(x+3/2)$. Apply the lower estimate to A's plus measure and the upper to its minus measure. For B use $x^4\le x^2$ for plus and $x^4\ge0$ for minus. Subtract. The absolute coefficients of the six inputs sum to 6. If each true value is within $\delta$ of its supplied value, the guaranteed gap is at least $S_{\rm supplied}-6\delta$.

At $h=256$ the synthetic values give $S=0.033343327\ldots$. The entire box of radius 0.005 **around those values** still forces a gap above 0.00334 in contrast. In a future experiment compute $S$ from its actual readings and use a simultaneous error allowance, including calibration. Claim the ordering only if that observed lower bound is positive. No precision, resource count or physical performance is assumed to have been achieved. The two ages certify a single ordering. They do not identify the crossover time or the entire future.

[Future.lean](Future.lean) checks the polynomial inequalities, their finite spectral sums, the gap bound and the error factor. The use of the spectral theorem, quadrature argument, exact-data stopping rules and experimental interpretation are separate mathematical arguments. [forecast.py](forecast.py) evaluates the rational examples and the failure under scaling.

## 5. What would fail

A calibrated later reversal of a strictly positive certified gap would refute at least one item in the joint specification. Check the clock, repeatability of the preparation, the measurement metric, linear dynamics, the spectral symmetry and the error budget. A disagreement does not identify the failed item on its own. A successful test can establish prediction in the probed sector while leaving many possible worlds compatible with it.
