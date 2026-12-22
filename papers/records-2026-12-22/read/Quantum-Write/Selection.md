[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the ability to keep a record fails to select

[Guide](README.md) · [Classical model](../Local-Record/Lift.md) · [Intrinsic curvature](Geometry.md) · [Quantum propagation](Write.md) · [Calculation](../../collection/Quantum-Write/selection.py) · [Two-mark tests](../../collection/Quantum-Write/marks.py) · [Internal recording](Witness.md)

**Question.** If a universe must let an observer send a local signal, power a clock, store the answer and inspect it again, does the requirement determine the dynamics in this construction?

**Answer.** There is a continuous family of intrinsically different four-field actions with the same gravitational coupling and the same classical launch histories. They agree even on the full linearized evolution about those histories. They satisfy the same success guarantees for the regulated nonlinear quantum experiment, the two-state memory and the finite-action homogeneous comparison. A different launch, with exactly the same initial data for every rival, separates them by a large timing difference. This is a counterexample to a specific uniqueness inference. It does not exclude a further selection principle.

## 1. Change one coefficient, introduce no new fields

Use the canonical target coordinates of [Write](Write.md), $C=10^6\chi$, $K=10^{12}$. Write $j(\chi)$ for a step up from 0 to 1 over $[3,3.25]$ and down from 1 to 0 over $[3.75,4]$, using the polynomial ramp $U$ of [Lift](../Local-Record/Lift.md) at both ends. Set

```math
 r(C,W)=j(C/10^6)\sin^4 W,\qquad
 d\ell_\lambda^2=d\ell_0^2+\lambda r(C,W)\,dX^2,
 \qquad 4\cdot10^{-10}\le\lambda\le5\cdot10^{-10}.
```

Include also the original law $\lambda=0$. The change is confined to an originally flat interval between the two gates. There the new metric is diagonal with entries $1,1+\lambda r,1,1$. It is positive, has the same light cone in spacetime and retains the shift symmetry of $X$. Derivatives through third order of the change and of the inverse change have norm less than one in the canonical chart. For instance derivatives of $j(C/10^6)$ through order three are bounded by one directly from the ramp polynomial and the width 250000. Derivatives of $\sin^4 W$ through order three are bounded by 64. The small coefficient leaves ample slack even after the product and reciprocal rules.

In both original trajectories $W=0$ throughout passage through this interval. The metric change and all derivatives through order three vanish there. The classical equations, stress and initial constraints consequently give exactly the same solutions by uniqueness. The entire quadratic fluctuation action is unchanged, including terms involving first derivatives of the background. This equality holds for the same perturbation data with the same canonical normalization. It covers the linear response to arbitrary small perturbations at first order. Finite perturbations can tell the laws apart.

## 2. Why this is more than a change of coordinates

Use the target metric divided by $K$, as in [Geometry](Geometry.md). In the added interval the $X$ direction has length factor $B=(1+\lambda r)^{1/2}$ relative to its old value. The other three directions form a flat base. The only nonzero curvature block pairs $X$ with a base direction. In a Euclidean unit direction $v$ of the canonical base its normalized sectional curvature is
$$
 -K B_{vv}/B
 =K\left(-\frac{\lambda r_{vv}}{2(1+\lambda r)}
           +\frac{\lambda^2 r_v^2}{4(1+\lambda r)^2}\right). \tag{1}
$$
This follows from $\Gamma^X_{vX}=B_v/B$ and $\Gamma^v_{XX}=-B B_v$ before normalization. Any plane's curvature is bounded above by the positive maximum of this block, since its projection onto planes containing $X$ has norm at most one.

At $\chi=3.5,W=\pi/2,v=\partial_W$ this gives $2K\lambda/(1+\lambda)>799$. The original normalized curvature operator everywhere has norm below 400. In Geometry §3 the writing block has $|l'|<2, |l''|<10$ and the reading block has row sums below 301 by $|H'|\le1/2, |H''|\le1, |H|\le1$. In the new interval the last term of (1) is less than $0.000002$ using $|r_v|\le5$. The maximum exists by compactness in $C$, periodicity in $W$ and compactness of unit directions. At a maximizing direction $r_{vv}<0$. Holding that point and direction fixed, (1) increases strictly with $\lambda$. Thus even the **supremum of sectional curvature** increases strictly throughout the rival family. No two of these target metrics are related by field relabeling.

## 3. What happens to the quantum tests

**Spatial.** All hypotheses and constants used for [Write](Write.md) survive, including the derivative bounds and the same classical solution. The late region of [Escape](Escape.md) and [Bit](Bit.md) is unchanged. The early spin term uses only the original free interval above both gates. Thus the full family passes the same asymptotic tests without changing the preparation, detector, scaling or decision rule. Exact finite-mesh states need not be identical.

**Homogeneous at fixed action.** Use the divergence ordering of [Uniform (1)](Uniform.md), where $p_X$ is total momentum. The only extra term is
$$
 D_\lambda=-\frac{\lambda r}{1+\lambda r}\frac{p_X^2}{2\pi}.
$$
In the translating-clock comparison state $`\|p_X^2\Psi\|<1601`$ throughout, by the identical initial moments and exact $X$ translation symmetry. Through $s=20$ the added residual integral is bounded by

```math
 20\lambda\,1601/(2\pi)<0.00000255.
```

After $s=20$ the comparison is the freely escaping packet of Uniform §5. The extra term has clock support within $[3,4]$, and on the free matter factor costs at most $1601\lambda/(2\pi)<0.00000013$. The same tail integral estimate applies with $400$ replaced by $401$. The original budget $0.00066$ through 20 plus both additions, the outgoing tail and filtering errors still fits within $0.00067$. Thus even the numerical bound below 0.22% for either sign and the above 26% failure of the incoherent preparation for one sign survive. The $X$ kinetic correction on these states is tiny, but its second derivative in normalized field coordinates need not be small. We have used the specified ordering here. The proof does not require equality of arbitrary quantum observables.

## 4. A test using identical initial data and identical spacetime metrics

In a **new** spatially homogeneous classical preparation take area $t=1$, $s=\log t=0$, $\sigma=0$ and set
$$
 (\chi,X,q,W)=(3.5,0,0,0),\qquad
 (\chi_s,X_s,q_s,W_s)=(0,\sqrt K,0,1).
$$
There is no change to the Hamiltonian or the size of the clock coefficient. The clock stays at rest in the plateau of $j$ and the orbit area times the experiment. The field motion is a target geodesic, so $q=0$, $(1+\lambda\sin^4 W)X_s=\sqrt K$ and the speed squared is $K+1$. The metric rate is $\sigma_s=(K+1)/(4K)-1/4=1/(4K)$ throughout for **every** law, including the original. The initial data satisfy both reduced constraints. Gravitational observations of this metric alone cannot distinguish the histories.

Eliminating $X_s$ gives
$$
 W_s^2=1+\frac{K\lambda\sin^4 W}{1+\lambda\sin^4 W},\qquad
 s_\lambda=\int_0^{\pi/2}
 \frac{dW}{\sqrt{1+K\lambda\sin^4 W/(1+\lambda\sin^4 W)}} . \tag{2}
$$
The positive initial derivative cannot change sign. The first crossing of $W=\pi/2$ is strictly earlier as $\lambda$ increases. At $\lambda=0$ it takes $\pi/2$ in log area. For the alternatives, on $[\pi/6,\pi/2]$ we have $\sin^4 W\ge1/16$ and $W_s>5$. Thus
$$
 \boxed{s_0=\pi/2>1.57,\qquad s_\lambda<\pi/6+\pi/15<0.734.}
$$
A threshold of 1.15 tolerates an absolute error of 0.41 in log area on either side. The inequality follows from the equations. Numerical quadrature in [selection.py](../../collection/Quantum-Write/selection.py) sharpens it with monotone lower and upper sums. This is a separation between candidate models. It presumes that the fields, launch and area calibration can be realized and that a sensor can access the specified $W$ crossing. No corresponding laboratory particles or observed event have been identified.

## 5. What this rules out

A proof that records force a unique law must use more than the requirements tested here. In this case even giving an investigator all of the original classical trajectories, the spacetime geometry, every linear response around the trajectories, and the stated quantum success bounds leaves continuously many alternatives. The difference is testable within the mathematics using new initial data. A stricter simplicity criterion could favour the original, but that would be another premise. A derivation would have to specify the criterion independently and show what else it excludes.

The counterexample addresses selection inside a four-field Einstein model. It neither proves that every observer framework is underdetermined nor proposes the alternative as a law of nature.

## 6. An exact blind spot even with a sweep of input energies

Replace $\lambda\sin^4 W$ in the added interval by $F(W)/K$ for a smooth nonnegative profile with $F(0)=0$. Keep the same plateau. Start at $W=0$ with arbitrary $X_s=P$ and $W_s=V>0$. For $L=\pi/2$ the terminal time and the change in $X$ are

```math
 T_F(P,V)=\int_0^L D(W)\,dW,\qquad
 \Delta X_F(P,V)=\int_0^L\frac{P D(W)}{1+F(W)/K}\,dW,\qquad
 D(W)=\left(V^2+\frac{P^2 F(W)}{K+F(W)}\right)^{-1/2}.
```

Only the distribution of values of $F$ under uniform sampling of $[0,L]$ enters either integral. For example,
$$
 F_n(W)=g\sin^4(nW),\qquad 400\le g\le500,\quad n=1,2,3,\ldots
$$
give **exactly identical** $T_F$ and $\Delta X_F$ for every $P,V$ at fixed $g$. Change variables to $nW$. On each successive interval of length $L$ the integrand repeats in forward or reverse order. Even the metric history agrees at fixed launch velocities. This statement is about those endpoint observations. A velocity measured at the endpoint is additional information.

Conversely, for bounded nonnegative profiles the exact time curve for a continuum of sufficiently small $P^2/V^2$ determines this value distribution. Expand $VT_F$ in that parameter. The coefficients are nonzero binomial factors times all moments of $F/(K+F)$. The expansion is uniformly convergent for absolute parameter below one. Polynomial approximation on $[0,1]$ identifies the probability measure, and the map $F\mapsto F/(K+F)$ is injective. Thus the energy sweep recovers the distribution and discards ordering. Exact data on an interval are assumed. No stable numerical inversion of infinitely many moments follows.

Each finite harmonic vanishes through third order at $W=0$ and leaves the original trajectories and linear responses unchanged. For $1\le n\le100$ even the coarse derivative constants in Write hold unchanged, using $64 n^3$ for the first three sine-power derivatives, the ramp bounds and the factor $5\cdot10^{-10}$. For larger fixed $n$ those derivatives are still bounded but the energy proof would require adjusted constants. The homogeneous perturbation cost in §3 uses only the coefficient amplitude.

## 7. One extra mark distinguishes the first harmonic from every higher one

Return to $P=\sqrt K$, $V=1$ and use $T$ here for the common time to the final mark $L$. Let $M_n$ be the time when $W=L/2$ and $A=M_1-T/2$. By the alternating reflection just proved,

```math
 M_n=\begin{cases}
 T/2 & n\text{ even},\\
 T/2+(-1)^{(n-1)/2}A/n & n\text{ odd}.
 \end{cases} \tag{3}
```

Indeed the integral up to $nL/2$ has $\lfloor n/2\rfloor$ full intervals and, for odd $n$, a forward or reversed half. Divide by $n$. The field moves faster later on the first interval, so $`0<A<T/2`$. For fixed $g$ equation (3) even resolves each odd harmonic from exact data. All even ones remain tied in this two-mark test.

The following bounds avoid a fit to the numerical curves. Because $\sin W\le W$ for $W\ge0$,
$$
 T\ge\frac1{10}\sum_{j=1}^{6}
     \left(1+500(j/10)^4\right)^{-1/2}>0.27 .
$$
The rational check rounds each inverse square root down. On the last half of the first interval $\sin^4 W\ge1/4$, so $W_s>10$. Thus $T-M_1<\pi/40<0.079$. For $n>1$ the first positive correction in (3) can occur only at $n\ge5$. Consequently
$$
 \boxed{M_1>0.70T,\qquad M_n\le0.60T\quad(n>1).}
$$
Compare the measured $M$ with $0.65$ times the measured $T$. Each reading can have absolute error up to **0.008** in log area, with arbitrary correlation. The perturbation is at most $1.65(0.008)=0.0132<0.05(0.27)$. This separates the first harmonic from all the others without knowing $g$ within its stated range. The undeformed law is already separated by the final mark alone. This is a specific answer to what an observer should measure once endpoint information runs out.

## 8. Recovery with more marks and the special case of no effect

For a general profile in §6 let $s(w)$ denote the first crossing of $W=w$ in the standard launch of §4. Then
$$
 y(w)=s'(w)^{-2}-1,\qquad F(w)=\frac{y(w)}{1-y(w)/K}.
$$
This reconstructs the whole sampled coefficient in the calibrated chart from exact timing along one launch. The denominator is positive for finite $F$. With a known Lipschitz bound $B$ on $s'$ and timing error $\varepsilon$ per mark, a secant over length $h$ estimates the midpoint derivative with error at most $Bh/4+2\varepsilon/h$ by integration. Intersect the resulting interval with the allowed derivative range and invert its endpoints in decreasing order. If the data supply no positive lower bound away from the singular derivative $(1+K)^{-1/2}$, a finite upper coefficient bound need not follow.

There is a stronger negative test when the sign is known. If $F\ge0$ is continuous, $P\ne0$ and the terminal time is **exactly** the free time $L/V$, then $F=0$ everywhere on the traversed interval. The integrand cannot exceed its free value and is strictly smaller wherever $F>0$. In the standard launch, if the advance is only bounded above by $\delta$, the length on which $F\ge a>0$ is at most
$$
 \frac{\delta}{1-(1+a/(1+a/K))^{-1/2}} .
$$
This controls how much of the interval can carry an effect, without excluding very narrow peaks. Sign-changing changes would need a different argument. All these inversions require a calibrated $W$, the geodesic ansatz and the specified coupling location. None select the entire four-field action outside those hypotheses.
