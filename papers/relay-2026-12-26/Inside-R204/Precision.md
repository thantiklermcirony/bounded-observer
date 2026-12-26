# What can a finite detector certify?

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md)

In a model with a 5% signal rate, an observer needs **4,325** attempts to distinguish a weak response from no response at 5% average error. Preserve one extra bit saying when the signal arrived and **91** attempts suffice. The separation of the two full sets of single-observation probability columns is identical in both experiments.

There are two issues. If all local yes-or-no tests agree to a known accuracy, what part of their algebra must agree? And how much evidence is needed to justify such a comparison? The following calculations concern finite matrix laboratories. Nothing here certifies the fastest signal of an unknown field theory or the sufficiency of a chosen cutoff.

## 1 · Compare the sets of possible readings

Take $m$ labeled preparations in each room, described by normalized density matrices $\rho_i$ and $\sigma_i$. One effect $0\le A\le I$ gives one column with an entry for each preparation. Write

```math
 T_\rho(A)_i=\mathrm{Tr}(\rho_i A),\qquad
 K_\rho=T_\rho([0,I]).
```

Let $\delta$ be the Hausdorff distance of $K_\rho,K_\sigma$ in the maximum coordinate norm. Each column in either room must be within $\delta$ of some column in the other, with the **same** effect used for all rows of that column. The detector labels need not already correspond. Related testing regions are studied by [Dall'Arno, Buscemi and Scarani](https://arxiv.org/abs/1910.04294).

There is an exact expression in terms of contrasts,

```math
 2\delta=\sup_{\|w\|_1\le1}
 \left|\left\|\sum_i w_i\rho_i\right\|_1-
             \left\|\sum_i w_i\sigma_i\right\|_1\right|.
```

Here $w$ is real and the matrix norm is the trace norm. Indeed maximizing $\mathrm{Tr}(HA)$ over effects gives the sum of positive eigenvalues of $H$, equal to $`(\mathrm{Tr}\, H+\|H\|_1)/2`$. The trace terms agree by normalization. For closed convex bodies, inclusion in another body enlarged by an error cube is equivalent to every support function being at most the other support function plus $`\delta\|w\|_1`$. A point outside the enlargement has a separating hyperplane. Apply this in both directions.

A measured column and an upper bound on the other room's support function can therefore refute agreement. Two observed lists alone need not upper-bound $\delta$ when effects are missing from both.

## 2 · An error bound for products and postselection

Suppose both rooms are full $d$ by $d$ matrix laboratories, $d\ge2$. Choose $d^2$ of the paired preparations so that $T_\rho$ on the self-adjoint matrices of the first room is invertible. In this section restrict both tables to those rows. Their distance is bounded by the original $\delta$. Use the operator norm on matrices and put

```math
 \kappa=\|T_\rho^{-1}\|_{\infty\to\mathrm{op}},\qquad
 \epsilon=\kappa\delta,\qquad
 S=T_\rho^{-1}T_\sigma.
```

A large $\kappa$ means near-blindness to some operator direction. Assume $2\epsilon<1$. The unital real-linear $S$ takes effects of the second room to within $\epsilon$ of effects of the first and conversely its image approximates every effect of the first. Rescaling about $I/2$ gives Hausdorff error at most $2\epsilon$ between $S$ of the operator unit ball and the ball itself. By separation, the image contains the ball of radius $1-2\epsilon$ and lies inside the ball of radius $1+2\epsilon$. Thus $S$ is invertible and $T_\sigma$ separates as well.

### Repair the small defect of positivity

Let $\epsilon'=\epsilon/(1-2\epsilon)$. The inverse takes effects to within $\epsilon'$ of effects, by applying it to the approximation error in the first room. Define

$$
 F(X)=\frac{S(X)+\epsilon\mathrm{Tr}(X)I}{1+d\epsilon},
 \qquad
 R(Y)=\frac{S^{-1}(Y)+\epsilon'\mathrm{Tr}(Y)I}{1+d\epsilon'} .
$$

On each rank-one projection $S$ has lower bound $-\epsilon I$. The correction makes its image positive, so spectral decomposition makes $F$ positive on the whole cone. Likewise $R$ is positive. Both are unital. For an effect $X$ we have $`\|F(X)-S(X)\|\le d\epsilon`$, using $S(X)-F(X)=d\epsilon(F(X)-\mathrm{Tr}(X)I/d)$.

Put

$$
 c=\frac1{(1+d\epsilon)(1+d\epsilon')},\qquad D=\frac{1-c}{c}.
$$

Expanding either composition gives $c$ times the identity map plus a scalar-valued functional times $I$. The functional is positive. For each rank-one projection evaluate the composition in a unit vector orthogonal to that projection. Positivity gives a nonnegative value. The functional takes value $1-c$ at $I$, so

$$
 RF(X)=cX+(1-c)\omega(X)I,\qquad FR(Y)\ge cY\quad(Y\ge0)
$$

for some normalized state $\omega$, arbitrary if $c=1$.

### What the comparison preserves

For any unital positive map $G$ and self-adjoint $X$, $D_G(X)=G(X^2)-G(X)^2\ge0$ by [Kadison's inequality](https://doi.org/10.2307/1969657). In this setting let $X=\sum_j x_jP_j$. The map $`Vv=(G(P_j)^{1/2}v)_j`$ is an isometry. With $L$ diagonal by blocks $x_jI$, the difference is $`V^*L(I-VV^*)LV`$, proving positivity.

For an effect $X$, positivity and the inequality for $R$ give

$$
 0\le R(D_F(X))\le D_{RF}(X)
 =(1-c)\big[c(X-\omega(X)I)^2+
       (\omega(X^2)-\omega(X)^2)I\big]\le(1-c)I .
$$

For the final bound replace $c$ in the bracket by one and $\omega(X^2)$ by $\omega(X)$. At an eigenvalue $x\in[0,1]$ the resulting convex quadratic has endpoint values $\omega(X)$ and $1-\omega(X)$. Apply $F$ and use $`FR\ge c\,\mathrm{id}`$ on positive matrices to obtain $0\le D_F(X)\le DI$.

Write $X\circ Y=(XY+YX)/2$. For two effects,

```math
 \|F(X\circ Y)-F(X)\circ F(Y)\|\le D,\qquad
 \|F(XYX)-F(X)F(Y)F(X)\|\le8D .
```

Indeed, evaluating the square defect in a unit vector gives a positive quadratic form. Cauchy–Schwarz on its polarization bounds the first error by the geometric mean of the square-defect norms. A self-adjoint contraction $Z$ has $D_F(Z)=4D_F((I+Z)/2)$, hence the mixed error for an effect and a contraction is at most $2D$. Expand $XYX=2X\circ(X\circ Y)-X^2\circ Y$. The first part costs at most $2(2D+D)$ and the second $D+D$, since Jordan multiplication by a contraction has norm at most one.

For a filter with **specified** successful operation $\rho\mapsto X\rho X$ followed by a yes-or-no test $Y$, set $q=\mathrm{Tr}(\sigma_i X^2)$ for a selected row. If $q>d\epsilon+D$, its comparison succeeds with nonzero probability and

$$
 \left|
 \frac{\mathrm{Tr}(\sigma_i XYX)}{q}-
 \frac{\mathrm{Tr}(\rho_i F(X)F(Y)F(X))}
      {\mathrm{Tr}(\rho_i F(X)^2)}
 \right|
 \le\min\left(1,\frac{2d\epsilon+9D}{q}\right).
$$

The unconditioned numerator and denominator errors are at most $d\epsilon+8D$ and $d\epsilon+D$, respectively, since $T_\rho S=T_\sigma$. The compared conditional probability lies between zero and one, which gives the ratio bound. The constants here are sufficient bounds. The inverse-success factor warns against applying a high relative precision claim to a rare selected event.

At zero error the Jordan product is exactly preserved. Ordinary multiplication has an orientation ambiguity. Simultaneous transposition of preparations and effects leaves all these probabilities and filters unchanged while reversing products. No quantum channel implementing $F$ on an entangled reference system has been deduced.

## 3 · A sharp threshold for losing a qubit direction

Take three pairs of qubit preparations with Bloch vectors $\pm a_j$ in one room and $\pm b_j$ in the other, all of length at most one. Thus the density matrix for $+a$ is $(I+a\cdot\boldsymbol\sigma)/2$ in Pauli notation. Write $A,B$ for the matrices with these vectors as columns. Suppose $A$ is invertible. Set

```math
 r=\min_{|v|=1}\|A^Tv\|_\infty
   =\min_{\|w\|_1=1}|Aw|
   =1/\max_{s\in\{-1,1\}^3}|A^{-T}s| .
```

The bars on vectors denote Euclidean length in the qubit coordinate representation. The first two minima are reciprocals of dual operator norms of the inverse. The maximum over a cube occurs at some corner by convexity. Paired weights $w_j/2,-w_j/2$ in §1 give

```math
 \big||Aw|-|Bw|\big|\le2\delta\|w\|_1 .
```

If $`2\delta<r`$ then $B$ is invertible. All singular values of $BA^{-1}$ lie within $2\delta/r$ of one. The orthogonal polar factor $Q$ therefore gives $|b_j-Qa_j|\le(2\delta/r)|a_j|$, with a reflection still possible.

**Sharpness.** Take $v$ attaining the first minimum and $B=(I-vv^T)A$. This loses a direction. Yet the same effect in both rooms differs by at most $r/2$ on every row, since the traceless vector part of a qubit effect has length at most $1/2$. Thus the least full-table error allowing rank loss is exactly $r/2$. Three orthogonal unit axes give $1/(2\sqrt3)$. The lost-direction construction uses two valid preparation tables. It makes no claim that projecting an arbitrary input Bloch vector onto a plane is a physical quantum channel.

## 4 · A detector test with exact trial counts

Consider independent resets with two equally likely hypotheses. The observer chooses a classical setting $s=\pm1$ per trial. A source flag occurs with probability $p$ under both hypotheses. Without a flag the qubit is maximally mixed. With a flag it is maximally mixed under $H_0$ and the pure eigenstate of the Pauli $z$ operator of sign $s$ under $H_1$. One experiment retains the flag. The other discards it. Extra settings identical under the two hypotheses can be included, for instance the four pure states on the other two axes. These extra settings make the unflagged alternative separating for $p>0$.

Both experiments have $\delta=p/2$ between their null and alternative tables. Using the same effect under both hypotheses gives the upper bound from the weight $p$ and the maximal pure-versus-mixed probability difference $1/2$. A positive-$`z`$ detector ignoring the flag attains probabilities $(1+p)/2,(1-p)/2$ in the two sign rows under $H_1$. Under $H_0$ those rows are identical for every effect. The lower bound follows.

**Optimal test when the flag is lost.** Measure $z$ and record whether the result matches $s$. The match probability is $1/2$ under $H_0$ and $(1+p)/2$ under $H_1$. Compare the two likelihoods after $N$ trials. Summing the smaller probability for each outcome string gives the minimum average error

```math
 R_N=\frac12\sum_{j=0}^N \binom Nj
 \min\left\{2^{-N},\left(\frac{1+p}2\right)^j
                      \left(\frac{1-p}2\right)^{N-j}\right\}.
```

**Optimal test when the flag is retained.** A flagged mismatch proves $H_0$. In every other case the likelihood favors $H_1$ or ties. Breaking ties in favor of $H_1$ gives minimum average error $\tfrac12(1-p/2)^N$.

**Why adaptation cannot do better here.** A simulator given the classical match bits, and flags when available, can prepare the precise quantum outputs for either sign choice by returning the corresponding $z$ eigenstates. For an extra setting it ignores the bit and prepares the common output. It does not need the unknown hypothesis. Every adaptive procedure with independent resets, classical setting choices, memory and collective quantum readout can therefore be run starting with the classical samples. No such procedure can beat the best rule on those samples. Conversely measuring $z$ actually supplies them. This excludes coherent superpositions of source settings or interventions inside the preparation device.

| Signal rate $p$ | Column distance | Flag lost | Flag retained |
|---:|---:|---:|---:|
| 20% | 0.100 | 267 | 22 |
| 10% | 0.050 | 1,079 | 45 |
| 5% | 0.025 | 4,325 | 91 |

The last two columns give the minimum trials for at most 5% **average** classification error with equal priors. A detector with unverified flag efficiency, errors or state drift needs its own model. The numbers do not guarantee 5% error separately under each hypothesis.

The scaling difference persists. The sum of square roots of the products of the two one-shot bit probabilities is $f=(\sqrt{1+p}+\sqrt{1-p})/2$. It multiplies across independent samples. Bounding the smaller likelihood by the geometric mean gives $R_N\le f^N/2$. Applying Cauchy–Schwarz to the difference of likelihoods factored into the difference and sum of their square roots gives $R_N\ge(1-\sqrt{1-f^{2N}})/2$. Since $f=1-p^2/8+O(p^4)$, the unflagged count grows as $1/p^2$ at fixed error below $1/2$. The exact flag formula grows in trial count as $1/p$.

## 5 · What the room must calibrate

One sufficient finite design uses an operator-norm $\tau$-net of effects in each room certified independently. Every effect must have a tested neighbor within $\tau$. If the largest sampling error over all estimated entries is $a$, each empirical set approximates its full body within $a+\tau$. Thus the empirical Hausdorff distance plus $2(a+\tau)$ bounds $\delta$ from above. This requires the same preparation labels and stable resets. The net assumption cannot be inferred from simply collecting many columns.

For $M$ preselected binary table entries, each estimated from $n$ independent resets with unchanged mean, take $a=\sqrt{\log(2M/\alpha)/(2n)}$ for simultaneous coverage at least $1-\alpha$. Indeed the log moment generating function of a centered bit has second derivative at most $1/4$ because this derivative is a tilted bit variance. Its value and slope at zero vanish. The exponential moment bound $\exp(t^2/8)$ then gives the two-tail probability $2\exp(-2na^2)$ by Markov's inequality at $t=\pm4a$ per bit. Take a union bound. For conditioned rows these are counts of successful preparations and the number of initial attempts must also be accounted for.

The supplied precision.py and precision.txt check 360 pairs of effects in dimensions two through four, 180 qubit frames and the exact trial thresholds by integer and rational arithmetic at $N-1$ and $N$. The matrix examples use the coordinate basis states and the equal real and imaginary superpositions on each pair. If all their readings on a self-adjoint matrix are bounded by one in magnitude, its diagonal entries are bounded by one and the real and imaginary parts of each off-diagonal entry by two. The row-sum bound gives $\kappa\le1+2\sqrt2(d-1)$. A unitary rotation followed by contamination of weight $0.00005$ gives the certified column-error upper bound used there. These are synthetic checks, with no empirical observations.

