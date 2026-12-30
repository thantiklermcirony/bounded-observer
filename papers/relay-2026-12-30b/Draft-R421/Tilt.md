# The test that the original pointer missed

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Derivation and design for review**

[Guide](README.md) · [Calculation](tilt.py) · [Output](tilt.txt) · [Scalar proofs](Tilt.lean) · [Distance](Distance.md)

An observer has to decide when to read an instrument. If different hidden conditions make the instrument stop faster or slower, the apparent physics can change. We can detect this effect without seeing the conditions or timing the runs. A second way of preparing the same pointer is enough.

## 1. A concrete failure of the old readout

Take three independent fair energies 0 or 1, $d=E_1+E_2-2E_3$ and drive $l=1$. In one apparatus the rate is always 1. In a second apparatus use these probabilities, conditional on the absolute difference.

| Magnitude of $d$ | Chance of this magnitude | Rate if switched | Chance of switching |
|---|---:|---:|---:|
| 0 | 1/4 | 1/2 | 5/9 |
| 1 | 1/2 | 2 | 1/3 |
| 2 | 1/4 | 2 | 1 |

Otherwise use rate 1. Both give **exactly the same output state** for the [R420](../Draft-R420/Pointer.md) input $+Z$, even with unlimited trials. They give different outputs for $+Y$. The mean reading of $Y$ increases by exactly $1/12$. The energy source did not change. We changed what the observer could ask.

## 2. What has to stay fixed

A launch draws a real $d=D-u$ and a finite $R>0$ from a stable law. The wait conditional on that draw has density $R e^{-Rt}$ for $t\ge0$. The pointer rotates under $(lX+dZ)/2$ at known drive $l>0$. Its preparation is independent of the draw and the readout is calibrated. No transitions, input-dependent stopping, disturbance before the stop or discarded events are included. No independence between $R$ and $D$ is needed.

Let $q=R^2+l^2+d^2$. Form the three by three matrix

```math
 M=\mathbb E\frac{(R,l,d)^{\mathsf T}(R,l,d)}{q}
  =\begin{pmatrix} A&C&G\\ C&B&J\\G&J&F\end{pmatrix}.
```

It is positive semidefinite, with trace 1 and $B,C>0$. The rotation about $h=(l,0,d)$ has mean cosine $R^2/q$ and mean sine $`R\|h\|/q`$. Resolving into parallel, transverse and cross product parts gives the Bloch map

```math
 T=\mathbb E\frac{R^2 I+hh^{\mathsf T}+R[h]_\times}{q}
 =\begin{pmatrix}1-F&-G&J\\G&A&-C\\J&C&1-B\end{pmatrix}.
```

The two mean outputs for $+Y,+Z$ are $(-G,A,C)$ and $(J,-C,1-B)$. Their common entry up to sign gives a consistency check. They determine the whole channel under this model, including the response to any other input. For the example above $(B,C)=(1/3,1/3)$ in both devices, with $J=G=0$. The first has $A=1/3$, the second $5/12$.

## 3. The exact test

Take just three scalar means, $A$ from $Y$ on $+Y$, $C$ from $Z$ on $+Y$, and $B$ from one minus $Z$ on $+Z$. Each axis uses separate fresh launches. For any real $a$,

$$
 A-2aC+a^2 B=\mathbb E\frac{(R-al)^2}{q},\quad
 AB-C^2=B\mathbb E\frac{(R-lC/B)^2}{q}.
$$

Consequently **one common rate is possible exactly when $AB=C^2$**, and then $R=lC/B$ almost surely. This proves a statement about the generating law, even if it has infinitely many sectors. It does not identify arbitrary correlations between energy and rate. See [how much can be hidden](Blind.md).

For a predeclared rate $al$, $a>0$, prepare the pure state with Bloch vector $b_a=(0,1,a)/\sqrt{1+a^2}$. Every model with that rate returns

$$
 T b_a=(0,0,a)/\sqrt{1+a^2}
$$

for every law of $d$. Measure along $(0,1,-a)/\sqrt{1+a^2}$. The probability of a positive sign is

$$
 p_+=\frac{1}{2(1+a^2)}
 +\frac12\mathbb E\frac{(R-al)^2}{q(1+a^2)} .
$$

Thus **one binary experiment** detects any departure in the exact means. A large detuning can make the gap arbitrarily small. If $q\le Q$ is independently justified, an upper confidence limit $p_U$ bounds the fraction with $|R-al|\ge h$ by $2Q(1+a^2)(p_U-p_0)/h^2$, clipped to $[0,1]$, where $p_0$ is the stated null probability. A large negative discrepancy calls the model or error allowance into question. Without a cap, this controls a weighted error. The [integrated test](Angle.md) trades additional controls for a different bound.

## 4. Which resources are essential?

These minimality statements allow arbitrary real offsets with arbitrary finite joint laws. Extra knowledge about the energy source can make the problem easier. The [realization theorem](Distance.md) shows that positive semidefinite, trace one and $C>0$ suffice in this class.

**Three scalar means are necessary** for a universal unknown-rate test using fixed affine statistics of a single use. Even an untouched auxiliary system gives affine statistics. Restrict to $G=J=0$ and $F=1-A-B$. At most two real affine statistics leave a nonzero invisible direction $(\delta A,\delta B,\delta C)$. Choose $a>0$ with $\delta A-2a\delta C+a^2\delta B\ne0$, possible since this polynomial is nonzero. Orient it to be positive. Start at $A=a^2B,C=aB$ with $`0<B<1/(1+a^2)`$. Along the chosen direction the derivative of $AB-C^2$ is strictly positive. A small positive step is physical and violates the common-rate condition without changing the statistics.

**One fixed unassisted input can fail even with every output axis.** For Bloch input $(x,y,z)$ put $v=(y,-z,x)$. The variable part of its output is $`(-(Mv)_2,(Mv)_0,(Mv)_1)`$ with indices starting at zero. Choose the same starting matrix, whose only null direction is $w=(1,-a,0)/\sqrt{1+a^2}$, avoiding $w$ parallel to $v$. For $v\ne0$ choose $s$ along the projection of $w$ onto $v^\perp$ and $t$ orthogonal to both $v,s$, both unit. For $v=0$ take $s=w$ and any unit $t\perp w$. Add a small positive multiple of $ss^{\mathsf T}-tt^{\mathsf T}$. The trace and output stay fixed. The perturbation is strictly positive along $w$. Its cross terms reduce the Schur complement only at second order, so the result is positive definite. Two fixed preparations suffice by section 2.

Counting means differs from counting configurations or launches. With **two independent uses per block**, prepare $+Y,+Z$. Uniformly choose one of the signed observables $Y\otimes I,-Y\otimes Z,Z\otimes Y$. Three times its average equals $AB-C^2$. This statistic is quadratic in the channel. Reused hidden draws can invalidate it.

## 5. Finite error

In three independent arms take 1,200 fresh signs for each of $A,B,C$ as in section 3. Reject a common rate if both estimated diagonals are at least $3/8$ and the estimated cross term is at most $1/8$. Under the null either some true diagonal is at most $1/4$ or the true cross term is at least $1/4$. In each null model a particular arm must miss by at least $1/8$ in one direction. Each arm's variable has range width 2. The false alarm probability is at most $\exp(-1200/128)$ by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). No search over arms is needed for this bound.

The [calculation](tilt.txt) gives a deliberately strong two-rate alternative and the sum of three one-sided miss bounds. This is a power illustration, with no empirical rate estimate. Finite accuracy never rules out arbitrarily small heterogeneity. [An alternative design](Test.md) works with only the original preparation and two drive strengths.

The matrix and measurement proofs here are written mathematics. [Tilt.lean](Tilt.lean) checks the finite weighted identity, its zero condition, and algebra used here and in [Distance](Distance.md). No pointer data were collected.
