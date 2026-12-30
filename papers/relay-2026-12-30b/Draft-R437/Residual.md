# What a reverse comparison adds to a short record

**Daniel John Murray · Bounded Observer R437 · Written theorem for review**

[Guide](README.md) · [Forward limit](Envelope.md) · [Sector](Main.md) · [Proof](Residual.lean) · [Compiler report](Residual-log.txt) · [Calculations](witness.py) · [Transcript](witness.txt)

An observer who can reverse a comparison gains a way to bound what can remain invisible, even without a supplied total dimension or the unnormalized return scale used in [Read](Read.md).

## A measurable matrix

Work in the real inner product space of Hermitian matrices, $\langle X,Y\rangle=\tau(XY)$. Use either quiet map in this study and uniform launch. Write $X_i=T^i(I)$, $`Y_n=(T^*)^n(I)`$. Both lie between zero and identity. Then

```math
 \langle Y_n,X_i\rangle=s_{n+i},\qquad \|Y_n\|^2\le s_n .
```

The Gram entry $G_{ij}=\langle X_i,X_j\rangle$ is the joint probability of $j$ quiet forward visits followed by $i$ quiet reverse visits, since it equals $`\tau((T^*)^i T^j(I))`$. This needs the adjoint **quiet operation**, without normalizing the intermediate state and discarding its probability. In [Main](Main.md) reverse the order and use the inverse paths before $C_i^\dagger$. In [Bell](Bell.md) use a fresh Bell pair and the reversed evolution with the same distribution of durations. Such access is a substantive extra requirement. Estimating many entries also requires reproducible initial launches. One trajectory alone does not supply the table.

Choose any real coefficients and form

```math
 R=I-\sum_{i=0}^{q-1}c_i(X_i-X_{i+1}),\qquad r\ge\|R\| .
```

The squared norm is $a^\top G a$ for the expanded coefficient vector $a$. If all entries are estimated with simultaneous absolute error at most $\epsilon$, add $`\epsilon\|a\|_1^2`$ to the estimated quadratic form before taking a square root. This remains valid for data-dependent coefficients on the simultaneous event. See the earlier [two-ended estimate](../Draft-R413/Forecast.md).

## A finite prediction

Pair with $Y_n$ and use Cauchy–Schwarz. With $d_i=s_i-s_{i+1}$,
$$
 s_n\le r\sqrt{s_n}+\sum_{i=0}^{q-1} c_i d_{n+i}.
$$
For $n>m$, each later drop is bounded by both $s_m/(n+i+1-m)$ and $(s_m-s_n)/(n-m)$ by summing earlier drops. The denominator in the **second** expression cannot be enlarged to $n+i+1-m$. A sequence of equal positive drops through index $n+i$ breaks it.

One can use cancellations too. Pick $A,B\ge0$, $B<1+A$, satisfying

```math
 \sum_{i<k} c_i\le A(n-m)+Bk\quad (0\le k\le q).
```

Summation by parts against the decreasing nonnegative drops gives an upper bound $A(n-m)d_n+B(s_n-s_{n+q})$ for the signed term. Thus with $z=1+A-B$,
$$
 z s_n\le r\sqrt{s_n}+A s_m,\qquad
 s_n\le\left(\frac{r+\sqrt{r^2+4zA s_m}}{2z}\right)^2 .
$$
[Residual437.certificate](Residual.lean) proves this implication, given the overlap and norm assumptions. One choice takes $B=0$ and $A$ the maximum nonnegative partial sum divided by $n-m$. Use a certified upper bound for $s_m$ if needed. The minimum with the [forward bound](Envelope.md) is always available.

## What is recoverable in the limit

For the reversible models studied here,

```math
 \inf_{q,c}\|R\|^2=\tau(P)=\lim_n s_n
```

where $P$ is the permanent quiet projector on the internal state. Indeed every difference vanishes on that block. Also $\sum_{i=0}^{j-1}(X_i-X_{i+1})=I-X_j\to I-P$ by [Main](Main.md). The finite-dimensional span is closed, so the infimum is attained. At most the first $N^2$ differences suffice in internal dimension $N$, by applying the characteristic polynomial of $T$ to $I-T(I)$. Exact linear dependence of the next difference on earlier ones certifies stabilization of this span, since $T$ advances each difference by one. An exact Gram matrix detects this dependence by zero residual. Near dependence under measurement noise does not suffice.

The smallest measured residual is always an upper certificate. A single measured zero residual proves the limiting miss probability is zero under the model. A positive residual from a short table alone need not prove a positive floor.

## Example

Take a scalar quiet contraction $M=I/\sqrt2$ and compare it with a rank-one projector on a two-level space. Both have $s_1=1/2$. The return after one forward and one reverse quiet visit is $1/4$ in the first case and $1/2$ in the second. For the first, $c_0=2$ gives zero residual. With $m=1$ the bound becomes $s_n\le1/(n+1)$ for $n>1$ even without assuming that all future visits are independent. The exact answer for this particular model is $2^{-n}$. For the projector the optimal squared residual is $1/2$ and the miss probability stays there.
