# The exact range of the fourth reading

**Daniel John Murray · R501 · Written classification and construction**

[One detector](Forward.md) · [Build examples](device.py) · [Forecast checks](drift.py) · [Proof scope](Kernels.md)

Can two finite devices agree on every word built from three visits, agree even on the ordinary fourth return, and disagree on how large the carrier must be? Yes. Here is a classification with an explicit minimum dimension. This question drops the exact recurrence in [the forward protocol](Forward.md). It uses a stronger model for the tick and access to additional word traces.

## Data and answer

Let $X_j=U^j A U^{-j}$ for a single unitary $U$ and a Hermitian involution $A$ on $\mathbb C^d$. Write $A,B,C,D$ for the first four signs and $\tau=\mathrm{Tr}/d$. Use the returns and order statistic

```math
g_j=\tau(AX_j),\qquad h=\mathrm{Im}\,\tau(ABC),\qquad
\sigma_j^2=\frac{1+\mathrm{Re}\,\tau(AX_jAX_j)}2-g_j^2.
```

The last quantity is the trace variance of $(AX_j+X_j A)/2$. It can be accessed by coherent word comparisons, or a discarded intermediate read with return to the same sign. One cannot reuse forward extrapolation without first establishing the recurrence.

Assume $\sigma_1=\sigma_2=0$. Let $a=g_1,b=g_2$ and suppose the unit-diagonal Gram matrix $G$ of $A,B,C$ with off-diagonals $a,b,a$ in positions $12,13,23$ is positive definite. This follows if $h\ne0$, since the imaginary triple trace is alternating. Define
$$
\Delta=(1-b)(1+b-2a^2)=\det G,\quad
\alpha=\frac{a(1-b)}{1-a^2},\quad
\beta=\frac{b-a^2}{1-a^2},\quad r=\sqrt{\frac{\Delta}{1-a^2}}.
$$
Here $r$ denotes a residual length, unrelated to the rank variable in the forward protocol. Use the dimensionless coordinates
$$
\eta=\frac h{\sqrt\Delta},\quad u=|\eta|,\qquad
\rho=\frac{g_3-\alpha b-\beta a}{r^2},\qquad v=\frac{\sigma_3^2}{r^4}.
$$

**Theorem.** The specified moments are attainable in dimension $d$ exactly under the following conditions.

1. $d=2k$ for a positive integer $k$ and $k(1+\eta)/2,k(1-\eta)/2$ are nonnegative integers.
2. For $u=1$ require $\rho=1,\ v=0$. Otherwise require $2u-1\le\rho\le1$ and

```math
\boxed{\quad
\frac{u}{1-u}(1-\rho)^2 \ \le v\le\
1-\rho^2-\frac8k\,\theta(1-\theta),\qquad
\theta=\mathrm{frac}\left(\frac{k(1-\rho)}4\right).
\quad}
```

Here the fractional part of $x$ is $x-\lfloor x\rfloor$. In particular the finite-size correction to the upper edge is essential.

## Why the fourth reading has this range

Faithfulness and the two zero variances make the first two lag anticommutators scalar at every shift. Project $A,D$ onto the common plane of $B,C$ to get $\alpha B+\beta C,\ \beta B+\alpha C$. Both residuals have squared length $r^2=1-\alpha a-\beta b$. By the scalar relations the normalized residuals square to $I$ and anticommute with that plane.

The orthogonal signs $B,C'=(C-aB)/\sqrt{1-a^2}$ anticommute. The second maps the two eigenspaces of the first unitarily onto each other. Choosing paired bases and a spin basis change puts them in the form $X\otimes I,Y\otimes I$ for the usual Pauli matrices. The two normalized residuals are then $Z\otimes J,Z\otimes J'$ by expansion in the Pauli basis. Both $J,J'$ are Hermitian involutions on $k$ dimensions. Direct multiplication, with $XYZ=iI$, gives

```math
\mathrm{tr}_k J=\mathrm{tr}_k J'=\eta,\qquad
R=(JJ'+J'J)/2,\quad \rho=\mathrm{tr}_k R,\quad
v=\mathrm{tr}_k R^2-\rho^2
```

using normalized trace and $\tau(ABC)=\tau(BCD)$. Each orientation has the multiplicity in condition 1.

**Spectral accounting.** The contraction $R$ commutes with both signs. At any eigenvalue $`-1<x<1`$, $J$ anticommutes with the sign $(J'-xJ)/\sqrt{1-x^2}$ on that eigenspace. Both signs therefore balance there. At $x=-1$ the signs are opposite, and equality of their total traces forces balance there as well. At $x=1$ they agree. Hence $ku$ mandatory eigenvalues are $+1$, with the remaining $2M=k(1-u)$ eigenvalues occurring in pairs $x_i,x_i$. Conversely, take $ku$ one-dimensional copies with the common majority sign and $M$ blocks

```math
J=Z,\qquad J'=x_i Z+\sqrt{1-x_i^2}\,X .
```

This is the elementary two-involution geometry related to [Halmos, Two subspaces](https://doi.org/10.1090/S0002-9947-1969-0251519-5).

**A single tick realizes all four signs.** First take $J'=J$. In each sign sector the two ordered triples $(A,B,C)$ and $(B,C,D)$ of Pauli vectors have identical Gram matrices. Since $D=A+(\alpha-\beta)(C-B)$ the change has determinant $+1$. The resulting proper rotation is implemented by a two-dimensional unitary, for example the exponential of the rotation axis times $-i$ times half the angle in Pauli coordinates. Use the direct sum of these unitaries controlled by $J$. Finally postcompose with $I\otimes W$ for any unitary $W$ satisfying $`WJW^*=J'`$, which exists by equal ranks. This leaves the target $B,C$ unchanged and produces the desired $D$. Iterating this one unitary supplies an entire stationary orbit. Four separately selected signs would not prove sufficiency.

**All intermediate values.** Put $y_i=(1-x_i)/2$ in $[0,1]$. Then
$$
s=\sum_i y_i=\frac{k(1-\rho)}4,\qquad
v=1-\rho^2-\frac8k\sum_i y_i(1-y_i).
$$
Precisely $0\le s\le M$ is feasible. For $M>0$ the equal allocation $s/M$ maximizes the sum of concave terms by completing squares, giving the lower variance. The minimum occurs with $\lfloor s\rfloor$ ones, at most one fraction, then zeros. Indeed two interior coordinates can be moved apart at fixed sum until one reaches an endpoint, decreasing the sum. Interpolating from equal allocation to this corner with weight $z\in[0,1]$ gives $v=v_{\min}+z^2(v_{\max}-v_{\min})$. This includes both endpoints. If $M=0$ the spectrum consists solely of ones.

**Minimum carrier.** The least admissible $2k$ is the exact minimum for these moments under ordinary normalized trace. There is a finite stopping rule in exact arithmetic with known rationality. Irrational $\eta$ is impossible. For rational $\eta$ use the multiples of the denominator of $(1+\eta)/2$ in lowest terms. Reject violations of the dimension-independent bounds. If the slack $1-\rho^2-v$ is positive, a compatible $k$ at least $2/(1-\rho^2-v)$ suffices because $\theta(1-\theta)\le1/4$. At zero slack one needs $k(1-\rho)/4$ integral too, so $\rho$ must be rational and a common multiple suffices. These exact arithmetic assertions cannot decide rationality from finite precision.

| $a=b=0$, $h=1/3$, $g_3=1/3$ | Least $d$ | Paired values |
|---|---:|---|
| $\sigma_3^2=2/9$ | 6 | $0$ |
| $\sigma_3^2=8/9$ | 12 | $-1,1$ |

Both devices have the same normalized trace on every word of $A,B,C$. Their spin representations agree with the same relative orientation weights. The extra return rules out the smaller carrier for the second row. It does not determine the actual size, since identical copies can be added.

## When every later sign follows

Let $t=(a-b)/(1-a)=\alpha-\beta$. The one-step residual $E=D-A-t(C-B)$ has squared normalized Hilbert–Schmidt norm
$$
e^2=\tau(E^2)=2r^2(1-\rho),\qquad u e^4\le 4(1-u)\sigma_3^2 .
$$
Thus nonzero orientation together with three zero variances forces the proper recurrence of [the forward test](Forward.md), and it persists at every shift. All normalized word traces in the sign orbit follow from the first triple. The tick's independent spectrum and its action on extra factors remain unidentified. At $u=0$ take $a=b=0,k=2,J=Z$. Either $J'=X$ or $J'=J$ gives all three variances zero. The first makes $D$ perpendicular to $A$ and the second gives $D=A$.

## Imperfect first two lags

Keep the unitary model and $G>0$ and drop both zero variances. The proper forecast is still meaningful. Put $e^2=2(1-g_3-t(a-b))$ as in the forward test. For real linear combinations $F,H$ of the four signs with coefficient lists $f,g$, define

```math
\delta(F,H)=\sum_{i<j}|f_i g_j+f_j g_i|\,\sigma_{j-i}.
```

The triangle inequality bounds the normalized Hilbert–Schmidt norm of $`\{F,H\}/2-\tau(FH)I`$ by this quantity. Put

```math
p=\sqrt{1-h^2}\,\delta(E,E),\qquad
q=\delta(E,A)+\delta(E,B)+\delta(E,C).
```

Then
$$
|h| e^2\le p+q e,\qquad 2|h| e\le q+\sqrt{q^2+4|h|p}.
$$

Indeed $\tau(EB)=\tau(EC)=0$ by the overlaps, and $`\mathrm{Im}\,\tau(EBC)=0`$ by cyclicity and shift invariance. Move $E$ through the triple to get

```math
2\tau(E^2 ABC)=
\tau(\{E,A\}BCE-A\{E,B\}CE+AB\{E,C\}E).
```

Scalar parts of the three anticommutators make no imaginary contribution. The remaining imaginary part after halving is bounded by $qe$ using Cauchy–Schwarz and unitary invariance. On the left, replacing $E^2$ by $e^2 I$ costs at most $p$ because its centered part pairs only with $ABC-\tau(ABC)I$, whose norm is at most $\sqrt{1-h^2}$. This proves the bound. It weakens as the two orientations cancel.

[The numerical checks](drift.txt) include nonzero defects at all lags. They illustrate the inequalities and do not estimate experimental errors. The assumptions for this section differ from the forward test with irreversible dynamics.
