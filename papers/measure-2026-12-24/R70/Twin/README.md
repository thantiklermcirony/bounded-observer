# Two spacetimes, one station and a way to tell them apart

**R70 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Clock theorem](../Clock/README.md) · [Test protocol](../Test.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Twin.lean) · [Compiler](Lean-log.txt)

The [one-station reconstruction](../Clock/README.md) assumes the two transverse directions expand alike. Drop only that restriction and allow the scalar normalization to be unknown. An entire continuum of matter and geometry assignments reproduces every passive longitudinal clock and acceleration record of the original examples. A controlled change of initial conditions can distinguish them and recover the scalar wave without even reading its local value.

## The ambiguity

Write $\kappa>0$ for the squared scalar radius and replace the transverse metric by two factors with the same product,

$$
ds^2=e^{2\sigma}(-dt^2+dx^2)+t(e^{2B}dy^2+e^{-2B}dz^2).
$$

Use the same balanced material clock and pointer as [Wave](../Wave/README.md). The determinant stays $-t^2e^{4\sigma}$. Each of $\theta,B$ obeys $f_{tt}+f_t/t=f_{xx}$. For indices in the longitudinal plane, the new Ricci tensor differs from the old expression by $-2B_{,\mu}B_{,\nu}$. The transverse equations impose the wave equation for $B$. Consequently, with $E(f)=t(f_t^2+f_x^2)/2$ and $P(f)=tf_tf_x$,

$$
\sigma_t=\frac1{4t}+\kappa E(\theta)+2 E(B),\qquad
\sigma_x=\kappa P(\theta)+2 P(B).
$$

The [symbolic calculation](check.py) builds all connection and curvature components independently from the metric and substitutes these equations. Integrated total momentum must vanish. The signal lift is periodic.

Start with $B=0$, $\kappa=r^2$. For any $`0<2\lambda^2<r^2`$, take instead

$$
B=\lambda\theta,\qquad \kappa=r^2-2\lambda^2 .
$$

Choose one real lift for this preparation. A change by a whole turn amounts to choosing a different constant transverse aspect ratio in the twin. Both longitudinal constraints agree exactly at every point. With the same normalization of $\sigma$, the local scalar, its signed pointer, the clock, the longitudinal acceleration and every spatial average of the signal agree. Yet the share of the constraint attributed to matter differs and the two transverse lengths have ratio proportional to $e^{2B}$. The physical scalar energy normalization changes. One cannot infer that normalization or the absence of gravitational polarization from perfect passive agreement.

For example choose $\lambda=r/2$. Half of the original signal contribution is now carried by the transverse metric mode. A local comparison of two marked transverse rods at different times can detect a change $2\Delta B$ in their log length ratio where the mode varies. It cannot detect a variation at a permanent node. Independent calibration of $\kappa$ would also rule out this particular pair.

## An intervention with a measurable consequence

Prepare three solutions from the same data with the same freely specified transverse wave. In the scalar alone add $m\log t$ for $m=0,+k,-k$, $k>0$. This is a homogeneous initial velocity offset, requiring preparation over the whole slice. It preserves the global constraint because $\int\theta_x dx=0$. Recompute $\sigma$ in every run. Only the freely chosen polarization data are held fixed, never the metric response that the constraints require.

At the station let $D_m(a,b)=\Delta\sigma_m-\tfrac14\log(b/a)$ be the corrected log ratio from [Clock](../Clock/README.md). Then **for arbitrary base waves**,

$$
D_m=D_0+\kappa m[\theta(b,0)-\theta(a,0)]+\frac{\kappa m^2}2\log(b/a).
$$

The added energy is included. Subtraction gives

$$
\boxed{\kappa=\frac{D_k+D_{-k}-2D_0}{k^2\log(b/a)}},\qquad
\boxed{\Delta\theta=\frac{D_k-D_{-k}}{2\kappa k}} .
$$

The first identity measures the scalar coupling, the second measures a lifted phase change. A continuous history of the second gives $\theta_t$ on the station. Differentiation can amplify noise. For the spatial derivative define $Z_m=N_m A_{x,m}$ from the lapse and signed comoving acceleration **in the same run**. The spatial constraint gives

$$
\boxed{\theta_x(t,0)=\frac{Z_k-Z_{-k}}{2\kappa k}} .
$$

The unknown baseline gradient, the stress of the unchanged transverse mode and the dependence on the baseline temporal slope have canceled from the coefficient of the response. The formula works at nodes and at instants of zero baseline velocity. It needs matched time, orientation and independent preparation. It does not require the pilot to dominate the unknown signal.

The two derivative traces determine the scalar on a midpoint slice up to an additive constant over a full $2\pi$ time window by the difference-energy proof in [Clock](../Clock/README.md). That estimate uses only the wave equation and therefore remains valid. In the baseline experiment the leftover

```math
D_0-\kappa\int_a^b E(\theta)(t,0)\,dt=2\int_a^b E(B)(t,0)\,dt
```

bounds the polarization energy by the same theorem. For a full window a zero residual forces $B$ to be constant in this two-wave class. A positive residual leaves at least the symmetry $B\mapsto-B$ and the transverse integration constant. Unmodelled matter can supply a residual too.

## A number and its failure mode

Set $a=6-\pi$, $b=6+\pi$, $k=3$, $r=1/4096$. For the unpolarized model the second difference is approximately $6.23651159\times10^{-7}$. For the equal-share twin it is $3.11825580\times10^{-7}$. A known per-run total error in $D_m$ below $3.8978\times10^{-8}$ makes the two worst-case intervals disjoint, since the difference uses coefficients $(1,1,-2)$. This requires accurate timing, gain, repetitions and control of preparation differences. It is a theoretical discrimination threshold.

If the twin instead receives $B_m=\lambda(\theta+m\log t)$ in every run, the passive degeneracy holds separately in all three runs. The intervention now measures the combined response. Even the wrong interpretation can pass perfectly if the preparation silently changes both fields. The additional input doing the work is the ability to perturb one field independently. That remains an experimental question.

The identities are conditional on the specified Einstein equations, symmetry and two-wave content. They do not imply the field content of our universe. Lean checks the quadratic identities, error budget, signal inversion and coupled-control failure. Integration of the constraints, reconstruction and the interpretation of the intervention are written arguments.

## One universe and three patches

There is a way to measure the coupling **inside one solution**. It needs three matching local backgrounds instead of a reset of the entire spacetime. It recovers the calibration identity over a short interval. It does not provide the three alternative long histories of one observer.

Use the remote profile of [Wave](../Wave/README.md) with zero initial velocity, or its equal-share twin. Put three stations at $x=-1,0,1$. The initial signal and transverse wave vanish in $|x|<\pi/2$ modulo the period. For each station define a translated even cutoff $g$ of the distance to the station. It equals one through distance $7/20$ and zero from $9/20$ onward. Between them use $1-10z^3+15z^4-6z^5$, where $z$ varies linearly from zero to one. This joins with two continuous derivatives.

Add $-3g$, zero and $+3g$ respectively to **initial scalar velocity alone**, keeping the original spatial displacement. The supports are disjoint and contained in the quiet region since $1+9/20<\pi/2$. The product $\theta_t\theta_x$ on the initial slice is unchanged pointwise. Thus the spatial constraint is unchanged. The initial $\sigma_t$ changes according to the energy constraint. There is no assignment of uncharged stress to the pilot.

Each station reads from $t=1$ to $t=13/10$. Its backward cone intersects the initial slice only within distance $3/10$ of that station. Inside the cone the scalar agrees exactly with $m\log t$ by uniqueness, leaving a safety margin $1/20$ before the taper. Polarization stays zero there. The material ratio $Q_m$ of [Clock](../Clock/README.md) therefore has $\log Q_m=\kappa m^2\log(13/10)/2$. The stations can retain these local ratios and compare them later since the longitudinal null speed is one and area time continues indefinitely. The physical cost and noise of that later exchange are not included.

For $S=\log(Q_+Q_-/Q_0^2)$ the dimensionless bounded comparison is

```math
\frac{Q_+Q_--Q_0^2}{Q_+Q_-+Q_0^2}
=\tanh\!\left(\frac S2\right)
=\tanh\!\left(\frac{9\kappa}2\log(13/10)\right).
```

The two hypotheses predict $S$ approximately **0.00000014074316** and **0.00000007037158**. They have exactly the same passive records before the pilots are added to their initial data. An absolute error below $8.79\times10^{-9}$ in each local corrected log ratio keeps their worst-case intervals disjoint. As in the global comparison, a deliberately correlated polarization pilot makes them agree again.

A [440-mode calculation](results.txt) evolves the localized velocity lobes and the distant displacement on the entire ring. It integrates the energy at all three stations with discrepancy below $10^{-13}$ in $S$ for both shares. Fourier truncation has leakage outside the cone. The exact exclusion of distant influences follows from the continuum energy argument, independently of the simulation.

This tests a specific conversion between an injected field velocity and a measured clock response. Preparing the initial profiles, knowing that they excite the same scalar with the stated normalization, and excluding transverse contamination are real assumptions. A causal laboratory production and readout mechanism remains to be supplied.
