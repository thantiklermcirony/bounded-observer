# Counting the states hidden behind one visible reading

**Daniel John Murray · The Bounded Observer · R209 · Worked example**

[Guide](README.md) · [Dynamics](Memory.md) · [Rational certificate](states.py) · [Output](states.txt)

A dial has six positions. When it reads zero, is the present reading sufficient for predicting its next move? If it is insufficient, how many different internal states must be allowed behind **that same zero**?

**Result in this example.** Three classical states per visible value are both necessary and sufficient. The lower bound survives absolute errors of 0.009 in each entry of a three-by-three comparison table. No measurement of the hidden state is used to define that table.

## 1 · A bound from observation alone

Take three observations of a stationary process $X$, separated by an interval $t$. On trials where the middle observation is $x$, compare the previous and next readings using three functions $u_j(y)=\exp(2\pi ij(y-x)/6)$, $j=1,2,3$. The table is

```math
 H_{ij}(x)=\mathbb E\!\left[\overline{u_i(X_{-t})} u_j(X_t)\mid X_0=x\right].
```

Suppose that given the visible present $x$ and an internal classical state $a$, the past and future are independent. This is necessary for a full Markov state with a deterministic visible readout, and also works with independent measurement noise at each step after conditioning on the state. If there are $h$ possible internal states behind $x$, then

$$
 H_{ij}(x)=\sum_{a=1}^h p(a\mid x)\overline{v_{ai}}w_{aj},
$$

where $v,w$ are the two conditional means. This is a sum of at most $h$ rank-one matrices. Thus $`h\ge\mathrm{rank}\, H(x)`$. The lower bound requires neither reversibility nor the same hidden transition matrices as the generating model. It is a special case of the finite-rank idea in realization theory. It counts discrete classical alternatives, not bits of Shannon entropy, neurons, a quantum Hilbert dimension or experiences.

## 2 · A completely specified process

Use the six-position example in [Memory §3](Memory.md) with uniform weights on three internal modes, full stationary reset rate $1/10$ and $B=3$. The slowest rates are $1,9/5,1$ on the three characters. The complete rates within each mode for correlation propagation, including the chance of losing the comparison through a reset, are

```math
 R=\begin{pmatrix}
 1&14/5&37/10\\
 11/3&9/5&161/30\\
 133/40&151/40&1
 \end{pmatrix}.
```

Subtract $1/10$ from each entry to get the within-mode jump exponents. Extend each row by reflection and zero at the trivial character. Fourier inversion gives nonnegative off-diagonal rates, checked exactly in [states.py](states.py). Independently reset to a uniform one of all 18 full states. The uniform law is stationary, the generator symmetric and the reset makes the process irreducible.

At $t=2/5$, conditional on the middle mode $a$ and visible position $x$, the expected next character is $V_{aj}=\exp(-tR_{aj})$. A reset contributes zero to this conditional mean. Reversibility gives the identical mean in the reverse direction. Thus $H=V^\mathsf{T}V/3$ at **each** visible position. Direct exponentiation of the full generator and summation over the unobserved states check this identity at all six positions.

## 3 · Finite precision

The calculated table is approximately

```math
 \begin{pmatrix}
 0.190832&0.129809&0.118945\\
 0.129809&0.130729&0.093081\\
 0.118945&0.093081&0.171602
 \end{pmatrix}.
```

The [certificate](states.txt) bounds each exponential with the Taylor polynomials of orders 21 and 20. The remainder has the required sign for every nonnegative argument. The lower bounds here are positive. Multiplying the rational intervals and rounding the lower ends down gives a symmetric rational matrix $C$ within $2\times10^{-8}$ per entry of $H$. The three exact leading principal minors of $C-0.0275I$ are positive. The operator norm of a three-by-three perturbation with entries of modulus at most $\epsilon$ is at most $3\epsilon$. Hence

$$
 \sigma_{\min}(H)>0.02749994,\qquad
 3(0.009)<0.02749994.
$$

Every table in the stated entrywise neighborhood has rank three, even if the perturbation is complex and nonsymmetric. The three states used to generate the ideal data attain the lower bound. A classical Markov model with deterministic visible readout must have at least 18 states in total, because its six disjoint fibers each need at least three. The upper bound of 18 is for the specified process. It need not hold for an arbitrary perturbation of its table.

The 0.009 allowance is for the full error relative to the exact calculated table. A comparison of estimates must budget measurement and modeling errors together. These are synthetic correlations.

## 4 · Why rates alone cannot guarantee detectable memory

With the strictly subadditive construction of [Memory](Memory.md), give the modes realizing the target rates total stationary weight $\epsilon>0$. Use a new mode of weight $1-\epsilon$ with one uniform jump exponent faster than every reduced rate. Keep the reset rate fixed. Every target rate remains the slowest rate with positive weight for its character.

Compare this process with a walk always using the fast mode, resetting the visible position in the same way. Couple the walks until a slow mode occurs. Over any fixed observation window of length $T$ the probability of a mismatch is at most $\epsilon(1+\gamma T)$ by counting the initial choice and all reset choices. It can be arbitrarily small without changing the asymptotic rates. Even access to a finite stretch of the entire visible trajectory has no uniform distinguishing power over this family. The strength of the comparison in §3 comes from additional data about temporal correlations.
