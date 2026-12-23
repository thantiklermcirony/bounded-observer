# When the final fluctuations determine an entire history

**R65 · Prescribed geometries · Scalar wave theorem**  
[Guide](../README.md) · [Mode checks](check.py) · [Results](results.txt) · [Lean identities](History.lean) · [Coupled alternative](../Coupled/README.md)

**Question.** Could a better choice of drive make every unobserved wave return to the same state, even if the worlds followed different paths between launch and readout?

For the free reference field and initial vacuum below, exact agreement on an open frequency interval forces the same directional metric history. In a marked expanding space three axes suffice for the entire diagonal metric. On any **one finite torus**, exact agreement at finitely many frequencies does not imply the conclusion. The theorem concerns continuous frequency data and then a growing lattice. We also show why an observer with limited precision cannot use it as an unrestricted reconstruction algorithm.

## 1. From a history to one outgoing covariance

Keep the [free reference perturbations](../Coupled/README.md) on a prescribed homogeneous branch with no reaction on the metric. Work in volume time $\tau=\int dt/V$, $0\le\tau\le T$, in the same marked spatial frame in both trials. For a direction $n$ put $b=\sum_i n_i^2 V^{4/3}e^{-2x_i}$. We only need $b$ positive, piecewise continuously differentiable with bounded derivative and continuous, with $b(0)=1$. The normalized oscillator at wave number $k>0$ obeys
$$
 \dot q=k p,\qquad \dot p=-k b q .
$$
Denote the real transfer matrix by $S(k)$. The input covariance is $I/2$, the output $U/2$ with $U=SS^T$. The determinant is one for both $S$ and $U$. Write $(y,p)^T=S(1,-i)^T$, where the column on the right is the initial complex data. Then
$$
 |y|^2=U_{11},\qquad m=-p/y=(-U_{12}+i)/U_{11}.
$$
These formulas use the final quadrature **correlation** as well as the variance. They are invariant under the undetectable input phase rotation of the vacuum.

For two histories let $W=y_1p_2-p_1y_2$ at the end. The outgoing normalized wavefunctions, up to phase, are proportional to $\exp[-i\bar m q^2/2]$. A real Gaussian integral gives

```math
 |\langle\phi_2,\phi_1\rangle|=
 \left(1+\frac{|m_1-m_2|^2}{4\,\Im m_1\Im m_2}\right)^{-1/4}
 = (1+|W|^2/4)^{-1/4} . \tag{1}
```

If the durations differ, pad the shorter history at the **start** by $b=1$. Only an input phase changes. This is the unavoidable ambiguity of waiting in the initial vacuum.

## 2. Uniqueness, with a proof for this problem

For a common duration,

```math
 W(k)=k\int_0^T (b_1-b_2)(s)y_1(s,k)y_2(s,k)\,ds , \tag{2}
```

by differentiating the determinant. Picard iteration for the two-component system is entire in complex $k$ on finite intervals. Thus identical final covariances on an open interval imply $W=0$ for every $k$. Here is why the integral then determines $b_1-b_2$ uniquely.

For each history use $`r=\int_0^s\sqrt b\,ds`$, $u=b^{1/4}y$, $v=b^{-1/4}p$, $c=(d\log b/dr)/4$. Define $A=(u+i v)/2$, $B=(u-i v)/2$. Direct differentiation gives
$$
 A'=-ik A+c B,\qquad B'=ik B+c A,\qquad (A,B)(0)=(1,0).
$$
Consequently

```math
 b^{1/4}y=e^{-ikr}+\int_{-r}^r H(r,z)e^{-ikz}\,dz
```

with a bounded measurable kernel on this finite triangle. To verify this, expand by the number $m$ of off-diagonal transitions. A term of order $m\ge1$ has ordered times $`0<t_1<\cdots<t_m<r`$, weight $\prod_i c(t_i)$ and phase variable equal to the sum of successive durations with alternating signs. It lies between $-r$ and $r$. Its derivative in $t_m$ is $2$ or $-2$. Integrate that variable first. The resulting density has supremum at most $`\|c\|_\infty^m r^{m-1}/(2(m-1)!)`$. Summing proves the representation.

Put $R=r_1+r_2$, increasing with derivative bounded away from zero. Multiplication of the representations gives a leading exponential $e^{-ikR}$ plus a bounded density on $[-R,R]$ by translation and convolution. After changing variables to $R$, the transform in (2) divided by $k$ has, for $`0<z<R(T)`$, density

```math
 f(z)+\int_z^{R(T)} f(R) H_{12}(R,z)\,dR,\quad
 f(R(s))=\frac{(b_1-b_2)(s)}{(b_1 b_2)^{1/4}(s)R'(s)}.
```

A zero transform means a zero density. Indeed all polynomial moments vanish by differentiation, and polynomials are dense among continuous functions on a compact interval. Thus $|f(z)|\le C\int_z^{R(T)} |f(R)|dR$. Iteration gives the factorial bound $`|f(z)|\le\|f\|_\infty C^m(R(T)-z)^m/m!`$ almost everywhere. This forces $f=0$, hence $b_1=b_2$ everywhere by continuity.

**A first-order change cannot be hidden either.** Differentiating (2) at identical histories replaces $b_1-b_2$ by its first variation and $y_1y_2$ by $y^2$. The same argument proves that the derivative of the outgoing covariance is injective on history variations. This extra result is needed for the resource exponent below.

An independent route to the nonlinear conclusion uses the de Branges inverse theorem. Reverse time and the momentum sign, continue with the unit medium after the reversed path and select the decaying solution at infinity. For $\Im k>0$ it has terminal slope $i$ at the start of the unit continuation. Its initial slope is the meromorphic continuation of $m$ above. In the convention $JY'=kHY$, $J_{12}=-1$, the Hamiltonian is $\mathrm{diag}(b(T-s),1)$ before the continuation. The second entry fixes the reparametrization freedom in [Eckhardt, Kostenko and Teschl, §2.1, Theorem 2.2 and Lemma 2.6](https://arxiv.org/pdf/1412.0277#page=4). The elementary integral proof above also treats the derivative explicitly.

## 3. How much history, and at what precision?

For three fixed axes, $b_1 b_2 b_3=V^4$ at every common time. Thus the final spectra specify $V$ and the three scale factors $a_i=V/\sqrt{b_i}$ as functions of time counted backward from the endpoint. The product first differs from one immediately upon expansion, fixing the initial padding convention for strictly increasing $V$. Proper time follows from $`dt=V\,d\tau`$. This is a uniqueness statement for the specified metric class, vacuum and known wave equation. An unknown initial state can absorb a change of transfer by a compensating inverse map.

A related result for the **elastic longitudinal axis** is weaker. In the notation of [Axis](../Axis/README.md) use the normalized equations $\dot q=k A p,\ \dot p=-k B q$ with $A,B>0$ and $B(0)/A(0)=1$. Replace the time by $`\int A\,d\tau`$. The proof recovers $B/A$ in that time, with the same padding ambiguity. Without an independent clock one cannot recover both coefficients. For example $A=B$ always preserves the vacuum for arbitrary positive time dependence.

The ideal inverse does not grant unlimited vision to a bounded observer. For an explicit counterexample on $[0,T]$ take $b=1$ and $\tilde b=1+c\sin(2\pi Ns/T)$ with integer $N$ and fixed $`0<c<1`$. Their maximum difference stays $c$. On any fixed bounded frequency band the two transfers differ by $O(1/N)$. Duhamel expresses their difference using a single sine times the two propagators. Those propagators and their first time derivatives are uniformly bounded by the coefficient bound at fixed $k$. Integrating by parts against the primitive of the sine gives the estimate. No uniform derivative bound on the histories was imposed in this example. The [replay](results.txt) includes the precision loss.

## 4. Single-wave information becomes an extensive cost

On a cube count one real oscillator per signed lattice vector in a fixed annulus $\mathcal B$ with nonempty interior and all directions. This equals a sine and cosine for each pair. Use the product of launch vacua and evolve them independently, conditional on the prescribed branch. If the two limiting metrics differ in a directional history, §2 provides a difference inside **any** open frequency interval on that axis. Continuity in direction extends it to an open set of nonzero volume. As $L_c\to\infty$ the Riemann sum gives

```math
 \frac{-\log |\langle E_l,E_j\rangle|}{\mathcal V}
 \longrightarrow \frac{1}{4(2\pi)^3}
 \int_{\mathcal B}\log(1+|W_{jl}|^2/4)\,d^3k>0,\qquad \mathcal V=L_c^3.
```

If the histories shrink toward a common path with $`b_j-b_l=a\,f_{jl}+o(a)`$ uniformly, equal duration and nonzero limiting first variation on one axis, then instead

```math
 \frac{-\log |\langle E_l,E_j\rangle|}{\mathcal V a^2}
 \longrightarrow D_{jl}=\frac1{16(2\pi)^3}
 \int_{\mathcal B}|\partial_a W_{jl}|^2\,d^3k>0 . \tag{3}
```

Uniform convergence after division follows from (2) and continuous dependence on the compact band. With slightly different durations use initial padding if the padded difference has the same uniform limit. For [R64's cyclic paths](../../R64/Return.md), the linear changes in $x_i$ are permutations of a nonzero profile, the clock rate is common, and every pair has a nonzero directional variation. On the actual weakly perturbed classical paths the normalized differences have the same limit. At zero drive the paths agree for all $\epsilon$, and at $\epsilon=0$ the duration is independent of drive. Smooth dependence gives a duration difference $o(a)$, which affects the padded coefficients by $o(a)$ by the uniform Lipschitz bound. These statements concern the original R64 prescription, without adding any wave stress to the trajectories.

For a numerical scale, $b=V^{4/3}$ at zero drive. With $z$ the revised [R64 profile](../../R64/Sound/README.md), $\partial_a(b_j-b_l)=-2bz\sum_i n_i^2(d_{ji}-d_{li})$. The difference of cyclic vectors has squared norm six and zero trace, so the angular mean of the squared sum is $4/5$. Equation (3) reduces to

```math
 D_{jl}=\frac1{10\pi^2}\int_1^2 k^4
 \left|\int_0^T b z y(\tau,k)^2\,d\tau\right|^2 dk
 \simeq1.89918\,10^{-12}.
```

The [floating-point replay](results.txt) uses two radial quadratures with a rounded center. A small positive coefficient is consistent with an extensive loss that only becomes important for very large systems. This number belongs to the prescribed scalar calculation alone.

Independent elastic modes in a full shell within $`1<k<2`$ also have a strictly positive coefficient of this type. The [axial certificate](../Axis/README.md) gives a position variance separation at least $`2.5\,10^{-5}a k^2`$ for the R64 repaired paths at $\epsilon=0$. The longitudinal mode decouples on that axis. For a nearby direction take the same position observable. Smoothness of the matrix ODE and its derivative in $a$ extends a positive lower bound on the scaled separation to a fixed angular neighborhood for small $\epsilon,a$. The absolute quantum overlap is bounded above by the integral of the square root of the two measured densities by Cauchy–Schwarz. For centered Gaussians of variances $v,w$ this is $(1-((v-w)/(v+w))^2)^{1/4}$. With variances bounded on the band this yields loss at least $c a^2$ per mode there. Smooth normalized wavefunctions on the finite band also give loss at most $C a^2$ uniformly by the squared vector difference. Only the lower and upper orders are needed here.

## 5. What a memory alone can learn

Conditional on each of three equally populated branches let $E_j$ be its unobserved state, including the prescribed waves. If all pair overlaps are at most $r$, each off-diagonal entry of the memory has magnitude at most $r/3$. Its distance in operator norm from $I/3$ is at most $2r/3$ by the row sum bound. For three equally likely laws every measurement on the memory then has average success at most $1/3+2r/3$ by positivity and completeness. Other unobserved tensor factors cannot increase those overlaps.

At the [weak-drive calibration](../Weak/README.md), $\mathcal V=1/(\gamma(a)\epsilon^4)$ in unit action with $\gamma(a)/a\to g>0$. The relevant quantity is therefore $\mathcal V a^2\sim a/(g\epsilon^4)$.

| Drive | Fate of prescribed-wave contrast |
|---|---|
| Fixed nonzero R64 drive, or $a\to0$ with $a/\epsilon^4\to\infty$ | All branch overlaps vanish. Memory alone tends to chance. |
| $a/\epsilon^4\to c\in(0,\infty)$ | Scalar overlaps tend in modulus to $\exp(-c D_{jl}/g)$ strictly between zero and one. |
| $a/\epsilon^4\to0$ | Loss of modulus vanishes. Relative phases still require control. |

Any fixed loss of purity precludes asymptotically perfect three-way memory discrimination. In dimension three, three perfectly distinguishable states must have mutually orthogonal supports, hence each must be pure. Equivalently the row bound above is already strictly below one if $r<1$. For these fixed-profile calibrated paths recovering full contrast requires $\mathcal V\epsilon^8\to\infty$ as $a\to0$. The [coupled construction](../Coupled/README.md) obtains the same sufficient power with a different drive and quantization. A separate [converse](../Coupled/Threshold.md) establishes necessity in that model using collective moments. Measuring a [joint permutation charge](../Charge/README.md) is another option under different access assumptions.
