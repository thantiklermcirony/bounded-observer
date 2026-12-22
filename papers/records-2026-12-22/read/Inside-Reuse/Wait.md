[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Wait.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How long is one copy enough?

[Two-pulse theorem](Travel.md) · [Exact arithmetic](../../collection/Inside-Reuse/bounds.py) · [Output](../../collection/Inside-Reuse/bounds.txt) · [Speed criterion](Principle.md)

A single copy of each lab suffices to get arbitrarily close to a perfect bit for **every equal rational mode $`0<a=b<1`$** under the joint saturated law. The price is waiting and maintaining phase. This is a paper proof. The short-time identity and timing obstruction are the parts checked in Lean.

## 1. A near-perfect controlled phase

Write $\alpha=\arccos a$, $\gamma=\arccos(a^2)$. At time $t$ the clean return on the comparison code is diagonal with entries

$$
1,\quad X=\cos(t\alpha),\quad X,\quad Y=\cos(t\gamma).
$$

If $X,Y$ both approach $-1$, this action approaches $\mathrm{diag}(1,-1,-1,-1)$ with leakage tending to zero, since each column has norm one. This is an entangling controlled phase up to local signs. For a plus input, row 0 has amplitude $(1-X)/2$ on clean minus and row 1 has amplitude $(X+Y)/2$ on clean plus. Bob's local score is at least

$$
B_t=\frac{(1-X)^2+(X+Y)^2}{8}.
$$

The bound includes every trial and tends to one along any such sequence. It also holds if the projector makes arbitrary choices in the hidden space, subject to clean calibration.

### Why these two angles can line up

Let $\lambda=e^{i\alpha}$, $\eta=e^{i\gamma}$ and write $2a=P/Q$ in lowest terms. For an algebraic phase $z$ with rational trace $z+z^{-1}$ of reduced denominator $q$, the trace of the $`k`$th power has denominator exactly $q^k$ for $k\ge1$. Indeed it is a monic integer polynomial of degree $k$ in the first trace by the recurrence $p_{k+1}=xp_k-p_{k-1}$ starting at $2,x$. Multiplying by $q^k$ leaves a numerator coprime to every divisor of $q$.

Thus a root of unity with rational trace has integer trace. Here $\eta$ can never be one because $2a^2=1$ is impossible for rational $a$ and the trace lies strictly between zero and two. The only possible root $\lambda$ has $a=1/2$. In that case take $t=3\bmod 6$, so $\lambda^t=-1$ and $\eta^t$ is dense on the circle.

Otherwise, if there is no nonzero integer relation between the phases, [the Kronecker–Weyl theorem](https://mathworld.wolfram.com/Kronecker-WeylTheorem.html) gives density on the two-dimensional torus. This follows also by averaging each nonconstant Fourier character, a geometric sum with limiting mean zero, and approximating a continuous bump around $(-1,-1)$ by trigonometric polynomials.

Consider a relation $\lambda^n=\eta^{\pm m}$ with positive integers $n,m$. Both phases belong to imaginary quadratic fields since they have rational traces and nonreal roots. The common power cannot be rational, as a rational unit on the circle is $\pm1$. The fields must coincide. Their defining square roots are of $a^2-1$ and $a^4-1$, forcing the ratio $1+a^2$ to be a rational square. Indeed in a quadratic field a nonreal element with real square is a rational multiple of the defining square root.

* **Odd $P$.** The denominator of $2a^2$ is $2Q^2$, so $Q^n=(2Q^2)^m$. This forces $Q=2^r$ with $r\ge1$. The square test gives $S^2=P^2+2^{2r+2}$ for an odd integer $S$. The two factors $S-P,S+P$ have greatest common divisor two, so the smaller is two. Hence $P=4^r-1<2^{r+1}$, forcing $r=1$, $a=3/4$. Here $\gamma=\pi-3\alpha$ by the triple-angle formula. Take even $t$ with $\lambda^t$ approaching $-1$. Then $\eta^t=\lambda^{-3t}$ approaches $-1$ too.
* **Even $P$.** The denominator of $2a^2$ is $Q^2$, hence $n=2m$. One of $\lambda^2\eta^{\pm1}$ must be a root of unity in the common imaginary quadratic field. Conjugation there is the nontrivial field automorphism, so its trace is rational. Put $c=\cos(2\alpha\pm\gamma)$ for the corresponding sign. Then $c$ is $-1,-1/2,0,1/2$ or $1$. Squaring the cosine addition formula, with $x=a^2$, gives
$$
(5-4c)x^2+(2c-4)x+c^2=0.
$$
For $c=-1,0,1$ the only candidates are $1/3$, $0$ or $4/5$, and $1$, respectively. None is a rational square strictly between zero and one. The other two discriminants are 18 and 6, excluding rational roots.

This exhausts the cases. The conclusion is a supremum. It gives neither a uniform small deadline nor guaranteed exact perfection at a finite tick. The dimension-derived parameters in [Mirror](Mirror.md) are rational, so this argument covers the entire unequal positive integer family.

### Certified finite examples

| First parameter | Pulses | Guaranteed success above |
|---|---:|---:|
| 0.09569504 | 360 | 99.253% |
| 0.09569504 | 1,885 | 99.973% |
| 0.09569504 | 7,031 | 99.990% |
| 0.4014 | 350 | 99.656% |

[Exact fractions](../../collection/Inside-Reuse/bounds.py) use $T_{2k}=2T_k^2-1$ and $T_{2k+1}=2T_k T_{k+1}-x$. The times are examples, with no claim of earliest success. An angle error $\Delta$ can move a cosine at tick $t$ by up to $t|\Delta|$. For a per-pulse operator error at most $\epsilon$ the vector error is bounded by $t\epsilon$ by telescoping. Drift, loss and errors in preparation and readout need separate budgets.

## 2. How far a silent implementation must miss

Keep the exact invariant first block but allow arbitrary unitary $W$. Write $d_j$ for the first value on clean column $z_j$ and $`r_j=\|W^2z_j-2d_j Wz_j+z_j\|`$. The proposed replacement $2d_jWz_j-z_j$ is a unit vector by first calibration. Replacing both vectors in the second contrast of row 1 changes its real overlap against $G=2P-I$ by at most $r_{10}+r_{11}$. The 00 column stays fixed. In row 0 the actual second contrast equals $\Re\langle z_{01},W^2 z_{01}\rangle=2b^2-1+r_{01}^2/2$, by expanding the square. Thus with $h=(1-a^2)(1-b^2)$,

$$
|D_2-4a^2 bD_1-2h|\le r_{10}+r_{11}+r_{01}^2/2.
$$

If both contrasts vanish and $h>0$, use $2hr\le h^2+r^2$ twice and $h\le1$ to obtain $\sum r_j^2\ge2h^2$. Multiplying each residual by $W^\dagger$ identifies it with the [two-time discrepancy](../Inside-Returns/TwoTimes.md). For the four-column port alone its normalized value $\delta_0$ is at least $h^2/2$, or **0.48193** at the 3∶4 setting. For a larger port of dimension $d$ the bound becomes $2h^2/d$.

This also puts a positive cost on locality for the [unrestricted speed criterion](Principle.md). If $A$ is nonzero positive semidefinite and the pulse is silent at both times, put $m=\mathrm{tr}(A)/d$, $u=\mathrm{tr}(I-A^2)/d$, $`z=\sqrt{2/d}\,h`$. The excess squared spread length $\epsilon$ for equal use weights satisfies

```math
z\le(48\epsilon)^{1/4}+2\sqrt{u\epsilon/m},\qquad
\epsilon\ge\min\{z^4/768,\ z^2m/(16u)\}.
```

At least one of the two terms must reach $z/2$. This consequence uses the paper's cost convention and has no preferred dimensional scale.

## 3. A test to run

Freeze the two programs, independently calibrate the first matrix and the local readout, and randomize the fresh inputs privately. Retain all shots. Check first-pulse silence on a separate run. Compare joint and independent programs in randomized blocks, verifying that timing and readout do not reveal Alice's choice by another route.

One proposed **screen for communication** is 16 independent trials of the two-pulse signed protocol at 3∶4. Declare a positive screen at 14 or more correct guesses. Under a fair independent bit with no information reaching Bob the probability is $137/65536$ (0.209%). Under the ideal joint score the miss probability is 0.03881%. Preselect one test and stopping rule. Repeated searches require adjustment. A positive screen alone cannot establish the exact law or exclude leakage through the apparatus.

To test the actual equality, estimate all eight probabilities $p_{is}(t)$ at fixed $a,b$ and report a confidence interval for $D_2-4a^2 bD_1-2h$. For independent samples of size $N$ per cell a conservative simultaneous half-width on each probability is $\sqrt{\log(16/\alpha)/(2N)}$ by the bounded Bernoulli tail bound and a union bound. Multiply this by $4(1+4a^2|b|)$ for the contrast residual, and propagate calibration intervals for $a,b$ separately. First-pulse silence is unnecessary for this residual test. A reproducible nonzero residual beyond measurement and calibration error would rule out the conjunction of the stated assumptions. Agreement would verify this relation on the tested apparatus. Both programs already use finite quantum mechanics.
