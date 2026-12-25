# Can an accelerated observer detect a second wave speed?

**The Bounded Observer · R170 · A test using an unresolved vacuum correlation**

[Overview](README.md) · [Scope](Checks.md) · [Replay](acceleration.py) · [Output](acceleration.txt)

A detector hears several fields at once. It cannot separate them, it has no ruler for proper time and we do not prescribe a hyperbolic trajectory. Can it accelerate along a line while the correlations between pairs of its readings depend only on the gap between its clock marks?

**Result.** In the scale-invariant spectral class below, a stationary accelerated record forces the effective squared interval along that line to be a quadratic form. This holds even if the path and the clock rate are chosen together in the most favorable way. Six suitably chosen lines then force the entire observed spectrum onto **one** quadratic cone in three space dimensions. Five lines can fail. The lines may use different clocks.

The price is substantial. The spectrum must have positive weight and a prescribed radial scaling. The line proof uses regularity near an extreme projected slowness. The observations must cover all relevant modes. Stationarity under acceleration is a physical hypothesis. Finite memory by itself does not imply it.

## 1. Start with an observable

Use a translation-invariant two-point function of a fixed Hermitian probe in a reference state. Assume a positive-frequency spectral measure in the supplied affine coordinates of time and position. Write frequency as $\omega>0$ and wave covector as $k=\omega z$. The covector $z$ is called slowness because it has dimensions of time per length. Assume the measure coupled to the probe is

```math
c\,\omega\, d\omega\,d\mu(z),\qquad c>0,
```

with $\mu$ a compactly supported probability measure. Require zero in the interior of its convex hull. Different polarizations, including a continuum of them, can contribute to $\mu$. Chemical shifts, massive dispersion, frequency-dependent coupling, unknown state changes and a finite frequency cutoff can violate this exact scaling. A scaling-limit argument requires control of convergence of the measured correlations at the relevant settings.

A concrete source is a massless free scalar in three spatial dimensions. With dispersion $\omega^2=k^T G k$ for a positive form $G$, the measure $d^3k/(2\omega)$ has this scaling. Its angular part is a uniform sphere carried through $G^{-1/2}$. Several independent scalars with different $G$ and fixed linear coupling give a positive mixture. We also allow angular distributions with no such assumed ellipsoid decomposition.

Take separated events whose difference $(T,X)$ satisfies $T-z(X)>0$ for every point of the spectral support. Integrating $\omega\exp[-\epsilon\omega-i\omega(T-z(X))]$ over positive frequencies and sending $\epsilon$ to zero gives

$$
W(T,X)=-c\int\frac{d\mu(z)}{(T-z(X))^2},\qquad
N(T,X)=\sqrt{\frac{-c}{W(T,X)}}.
\tag{1}
$$

This formula is away from coincidence and from characteristic singularities. The overall scale is determined by $W(1,0)$ in the chosen coordinate units. No length, boost, rotation group or common propagation law has been specified. $N$ is positive and homogeneous of degree one on these separations.

**What would be measured?** One route uses repeated preparations of a two-level detector with its coupling active in two short, disjoint windows. Subtract the excitation probabilities when the second coupling has opposite signs in the two runs. At leading order in coupling $\lambda$, this difference is

```math
4\lambda^2\mathrm{Re}\,\int d\tau\,d\tau'\,
 \chi_1(\tau)\chi_2(\tau')e^{-i\Omega(\tau-\tau')}
 W(x(\tau)-x(\tau')) .
```

The two self terms cancel. Choose the detector phase or compare two phases to recover the correlation. A weak-coupling limit followed by narrowing normalized pulses at fixed nonzero separation gives the point comparison under the ideal model. See [de Ramón, Garay and Martín-Martínez on two-point measurement](https://arxiv.org/abs/1807.00013). Finite windows average the kernel. The limits here do not guarantee finite detector power or negligible recoil. For a positive normalized averaging window there is a simple error estimate. Suppose $T-z(X)\ge d>0$ at the nominal chord and all displacements within the averaging windows change each denominator before squaring by at most $`\eta<d`$. The normalized kernel $-W/c$ changes by at most $2\eta/(d-\eta)^3$. If the mean offset vanishes for each $z$, Taylor expansion gives the smaller quadratic-order bound $3\eta^2/(d-\eta)^4$. Phase errors and finite-coupling corrections are additional. An unchanged detector click rate at one energy gap is a much weaker input than stationarity of the kernel.

[Letaw's stationary world lines](https://doi.org/10.1103/PhysRevD.23.1709) use an existing Minkowski interval. [Campo and Obadia, equations 80–81](https://arxiv.org/pdf/1003.0112#page=10) exhibit loss of stationarity for a mismatched field speed on a prescribed hyperbola. Here the interval and trajectory are both unknown. The question is whether **any** choice of accelerating trajectory and clock along a given line could make all the short-lag comparisons stationary.

## 2. One line fixes an entire projected distribution

Let $n$ be a fixed spatial direction. Set $Z=z(n)$ and let its support have extremes $`l<0<r`$. Write

```math
F(s)=\mathbb E(1-sZ)^{-2},\qquad Q(s)=1/F(s),\qquad
f(s)=\sqrt{Q(s)},\qquad 1/l<s<1/r.
```

Thus $N(T,nX)=T f(X/T)$. The functions are real analytic on this interval. No analytic path assumption will be needed. For the line theorem assume **one regular edge**. At either $l$ or $r$ the projected measure has a density in a one-sided neighborhood with finite strictly positive limit and no endpoint atom. Finite positive mixtures of uniform distributions on intervals satisfy this when intervals have nonzero width. Section 6 explains a failure with singular edges.

**Theorem.** Suppose a $C^5$ path $x(\tau)=(t(\tau),n y(\tau))$ with $t'>0$ has varying slope $s=y'/t'$ in the interval above. Suppose that for all sufficiently small positive $h$ the value of $W(x(\tau+h/2)-x(\tau-h/2))$ depends only on $h$ on an open accelerating segment. Then

$$
Q(s)=(1-ms)^2-3\sigma^2 s^2,\qquad m=\mathbb E Z,\qquad \sigma^2=\mathrm{Var}(Z).
\tag{2}
$$

The entire projection $Z$ is uniform on $[m-\sqrt3\sigma,m+\sqrt3\sigma]$. Conversely this uniform law admits an accelerating path with stationary correlations. The proof uses just the constant, quadratic and quartic terms of the normalized chord in $h$ at each center.

### Proof

Write $V=(\dot t,\dot y)$ and restrict $N$ to this plane. Dots denote derivatives in the detector parameter and primes on scalar functions of $s$ denote slope derivatives. The normalized chord begins with $N(V)$, so this is constant. Rescale the clock once to make it one. Then

$$
V=(1,s)/f(s).
$$

With weights proportional to $(1-sZ)^{-2}$, one has

```math
f''(s)=-3 f(s)\mathrm{Var}_s\!\left(\frac{Z}{1-sZ}\right)<0.
```

This follows by differentiating $F$ twice. On a subinterval with $\dot s\ne0$, the pair $V,\dot V$ is a basis. Decompose $\ddot V=\kappa V+\alpha\dot V$. Homogeneity and $N(V)=1$ give $DN_V(V)=1$, $DN_V(\dot V)=0$, $D^2N_V(V,\cdot)=0$ and

$$
\kappa=-D^2N_V(\dot V,\dot V)=-\frac{f''(s)}{f(s)}\dot s^2>0 .
$$

The expansion of the normalized chord is

```math
N\!\left(\frac{x(\tau+h/2)-x(\tau-h/2)}{h}\right)
=N\left(V+\frac{h^2}{24}\ddot V+\frac{h^4}{1920}V^{(4)}+o(h^4)\right).
```

The quadratic coefficient $\kappa/24$ is constant. With $\kappa$ now constant, the component of $V^{(4)}$ along $V$ is $\kappa(\kappa+2\dot\alpha+\alpha^2)$. Also $D^2N_V(\ddot V,\ddot V)=-\kappa\alpha^2$. Hence the quartic coefficient equals

$$
\frac{\kappa}{1920}\left(\kappa+2\dot\alpha-\tfrac23\alpha^2\right).
$$

It follows that $b=3\dot\alpha-\alpha^2$ is constant.

The crucial step is to use the edge of the spectrum without sending the detector there. Define

$$
P(s)=-f^3 f''=\tfrac14(Q')^2-\tfrac12 Q Q''>0 .
$$

The preceding formulas imply

```math
\dot s^2=\kappa\,Q^2/P,\qquad
\alpha=\frac{d}{d\tau}\log|\det(V,\dot V)|
       =-\tfrac12\frac{d}{d\tau}\log P .
```

The determinant here is $\dot s/Q$. Continue the parameter mathematically by integrating $d\tau/ds=\pm\sqrt{P/\kappa}/Q$ with the same sign. The expression for $b$ in this parameter is real analytic in $s$. Since it is constant on an open interval, it stays constant throughout the common slope interval. Therefore $g=P^{1/6}$ satisfies

$$
\ddot g=-(b/9)g .
$$

At the regular edge put $\delta$ equal to distance in slope to the corresponding endpoint. For example at $r$, write $Z=r-u$ so the denominator before squaring is $r\delta+su$. The integrals for $F,F',F''$ are dominated by the edge. Changing variables $u=\delta v$ gives asymptotes $C/\delta,C/\delta^2,2C/\delta^3$ with the same $C>0$. At the other edge the middle sign reverses. Bounded density near the endpoint supplies domination after scaling. The integral outside that neighborhood stays bounded. Consequently $Q\sim\delta/C$, $|Q'|\to 1/C$, $Q Q''\to0$ and $P\to1/(4C^2)$.

The continued clock parameter goes to infinity in magnitude since $\sqrt P/Q$ diverges as a positive constant divided by $\delta$. The positive function $g$ tends to a finite, strictly positive limit there. The constant-coefficient equation allows this only for $b=0$ with $g$ constant. Thus $P'= -Q Q'''/2=0$, and $Q$ is quadratic on the whole interval. Evaluating its first two derivatives at zero gives (2).

The uniform distribution on the interval in the theorem has exactly this $F$, by direct integration. The Taylor coefficients of $F$ at zero are $(j+1)\mathbb E Z^j$. Equality of all moments implies equality of these compactly supported laws, by uniform polynomial approximation. Conversely for that uniform law $N^2=(T-lX)(T-rX)$. Choose the derivatives of $t-l y$ and $t-r y$ to be $\exp(a\tau)$ and $\exp(-a\tau)$ respectively, $a>0$. Their chord product is $4\sinh^2(ah/2)/a^2$ independent of the midpoint. This proves both directions.

An affine change of spatial coordinates or an unknown monotone clock assignment before choosing the stationary chart supplies no escape from this argument. The proof does assume a fixed probe observable with the same weights and calibrated coupling in every window. The continuation establishes an identity for a model function. It does not require a physical detector covering arbitrarily high velocities. Inference by continuation from noisy data would be ill-conditioned.

## 3. Six directions select one cone

Write $m=\mathbb E z$ and $C=3\mathrm{Cov}(z)$, now a covector and a positive definite form on **displacements**. They can be obtained independently from the first and second derivatives at zero of $-W(1,X)/c$. Specifically $`F'_n(0)=2m(n)`$ and $`F''_n(0)=6\mathbb E z(n)^2`$. These calibrations use the spectral law of the detector. They do not prescribe a speed. Normalize the coordinates so that $C$ is the identity and write $R=C^{-1/2}(z-m)$ in matrix notation. In these units $\mathbb E|R|^2=1$.

Take one line for each antipodal pair of vertices of a regular icosahedron **in the calibrated coordinates**. With $\phi=(1+\sqrt5)/2$, a list of unit vectors $u_i$ is

$$
(0,1,\pm\phi),\qquad(1,\pm\phi,0),\qquad(\pm\phi,0,1),
\quad\text{each divided by }\sqrt{1+\phi^2}.
$$

Use physical displacements $n_i=C^{-1/2}u_i$ in the original basis. The fourth-moment identity is

$$
\sum_{i=1}^6(u_i\cdot R)^4=\frac65 |R|^4.
$$

Expanding verifies it. The numerator has pure fourth-power coefficient $2(1+\phi^4)$ and mixed-square coefficient $12\phi^2$. This quadrature is a standard feature of the spherical design, see [Reznick on spherical 5-designs](https://www.sciencedirect.com/science/article/pii/002437959500101V).

If the line theorem holds on all six, every centered projection $u_i\cdot R$ is uniform on $[-1,1]$ and has fourth moment $1/5$. Consequently

$$
\boxed{\mathbb E\big(|R|^2-1\big)^2=
\frac56\sum_i\mathbb E(u_i\cdot R)^4-1=0.}
\tag{3}
$$

The integrand is nonnegative and continuous. It vanishes on the entire measured support. Thus **every visible spectral component** satisfies

$$
(k-\omega m)^T C^{-1}(k-\omega m)=\omega^2.
\tag{4}
$$

Since zero is interior to the convex hull of the support, $\gamma=1-m^TC^{-1}m>0$. On every nonzero momentum ray this equation gives the following positive frequency for each $k$.

$$
\omega=w(k)+\sqrt{k^T G k},\qquad
w=-C^{-1}m/\gamma,\qquad
G=C^{-1}/\gamma+(C^{-1}m)(C^{-1}m)^T/\gamma^2 .
$$

Coverage of every ray is needed to infer the full wave surface. Different positive-weight, continuous branches covering the same ray must agree there. The conclusion concerns spectral support. Angular weights, multiplicities, interactions and inaccessible modes remain undetermined.

**Connection to moving cost.** If these same frequencies and momenta are the additive transfers, and all rays occur, the velocities satisfying $\omega-u(k)\ge0$ for every mode form exactly the shifted ellipsoid $(u-w)^T G^{-1}(u-w)\le1$. This follows by maximizing a linear functional on the $G$-unit sphere. Every supporting direction is attained. Thus the same measured law supplies both the energy boundary and the characteristic velocity in this sector, without starting from a free choice of the R169 static trace excess. Extra transfers can shrink the admissible family. The correlation test has not established access to equilibria at every limiting velocity.

**Sharp number of lines after mean and covariance calibration.** Given any five tested directions in normalized coordinates choose a nonzero symmetric matrix $D$ with $u_i^TDu_i=0$ on each. There are six independent entries. Scale $D$ so $I\pm D$ are positive definite. Mix equal amounts of two uniform spheres transformed by $(I+D)^{1/2}$ and $(I-D)^{1/2}$. The normalized mean and covariance are unchanged. All five full projection laws coincide with those of the reference sphere. The two slowness surfaces differ. This is realizable with two anisotropic free scalar fields and adjusted constant couplings. It also defeats adaptive selection of five lines based solely on those calibrations and prior successful line readings.

For the five icosahedral lines omitting $v$, use $D=vv^T-I/5$. Since $(v\cdot u_i)^2=1/5$ for the others, they pass. Along $v$ the fourth moment is $41/125$, giving $\mathbb E(|R|^2-1)^2=8/75$. The count refers to full line tests in addition to the independent calibration. It is not a count of experimental shots.

## 4. A quantitative substitute for exact stationarity

For each calibrated line put $Y_i=u_i\cdot R$ and use the two separations $(T,X)=(1\pm h m(n_i),\pm h n_i)$, chosen strictly inside the common domain. Equation (1) gives two positive-time comparisons whose mean enters the estimate.

$$
J_i=\tfrac12\mathbb E\big[(1-hY_i)^{-2}+(1+hY_i)^{-2}\big],\qquad
L_i=(J_i-1-h^2)/h^4.
$$

Here $\mathbb E Y_i^2=1/3$. By the even power series,

$$
5\mathbb E Y_i^4\le L_i
\le \frac{5-3y}{(1-y)^2}\mathbb E Y_i^4,\qquad y=h^2 M^2<1
$$

if $|Y_i|\le M$. The upper inequality sums the tail with $\mathbb E Y_i^{4+2j}\le M^{2j}\mathbb E Y_i^4$. The lower inequality needs only the domain condition. Thus twelve values give bounds on (3). For common absolute measurement uncertainty $\epsilon$ in each $J_i$, increase and decrease each $L_i$ by $\epsilon/h^4$. Errors in the means, covariance calibration and separations must be handled separately. The resulting upper bound on (3), divided by $\delta^2$, bounds the **coupled spectral weight** for which $`\big|\,|R|^2-1\,\big|\ge\delta`$. It cannot exclude a mode of arbitrarily small weight.

[The synthetic example](acceleration.txt) takes $h=0.1$, $M=2$, $\epsilon=10^{-7}$. Equal speeds give a variance interval from zero to 0.01111 after rounding out. Equal rest contributions from speeds 1 and 3 give an interval inside 0.5757 to 0.6708 with actual variance 0.64. These precisions are illustrative. A detector reading a single location without any method of comparing separated events need not implement these chords.

## 5. Five finite chords with no angular calibration in a narrower class

For independent anisotropic massless scalars as in Section 1, each projected slowness law is uniform on an interval. Along a chosen line assume all these intervals contain zero strictly. Then $F$ is a positive mixture of terms

$$
\frac1{(1-a s)(1+b s)}
=\frac{a}{a+b}\frac1{1-a s}
+\frac{b}{a+b}\frac1{1+b s},\qquad a,b>0 .
$$

Write this as $F(s)=\int (1-z s)^{-1}d\nu(z)$, with $\nu$ the resulting measure of endpoints, distinct from the original projection law. Measure $Q_j=1/F(s_j)$ at five increasing slopes in the common interval. Define $c_j=1/\prod_{k\ne j}(s_j-s_k)$, and let $P$ be the polynomial of degree at most two through positions 1, 3 and 5 of this table, counting from one. Put $p(z)=z^2P(1/z)$ with its continuous value at zero. Then

```math
\boxed{
-\sum_{j=1}^5 c_j Q_j
=\int \frac{p(z)^2\,d\nu(z)}{\prod_{j=1}^5(1-s_j z)}
 +\sum_{j\in\{2,4\}}|c_j|\frac{(P(s_j)-Q_j)^2}{Q_j}.}
\tag{5}
```

To see this, take the fourth divided difference of $P(s)^2/(1-zs)$. Division leaves a cubic polynomial that drops out, and a remainder giving $p(z)^2/\prod(1-s_j z)$ by partial fractions. Integrate and use $P^2/Q=2P-Q+(P-Q)^2/Q$. The interpolation residual is zero at the three positive coefficients. This proves (5).

Both terms are nonnegative. For zero defect, the endpoint measure is supported on the roots of $p$. There must be one positive and one negative root since both signs occur. Consequently every positively weighted component shares **both** endpoints. Conversely if they share the endpoints, $Q$ is quadratic and the defect vanishes. This uses five calibrated two-event correlations per line, with no resolution of individual fields. It can be applied directly to chords of an accelerated trajectory when their coordinate differences are independently known. Unlike the stationarity argument, it requires those coordinate differences.

Take equal rest weights and speeds 1 and 3. The correlation in this case is

$$
F(s)=\tfrac12/(1-s^2)+\tfrac12/(1-s^2/9).
$$

At $s=-1/2,-1/4,0,1/4,1/2$ the defect is exactly $1024/4309$. Omit zero and the four remaining values of the inverse correlation match the false single law $(4325-2705s^2)/4309$. An independent normalization at zero would itself be the missing fifth reading. The defect calculation is linear in the measured $Q_j$, making $\sum |c_j|\delta_j$ an absolute error allowance given errors $\delta_j$ on those values and exact slopes.

## 6. What can hide a difference?

**Singular edges.** Without edge control, even perfect accelerating stationarity along a line can fail to force a quadratic interval. For $0<\lambda<2$ take $Z=2U-1$, where $U$ has the beta distribution with parameters $\lambda,2-\lambda$. Its transform is

$$
F(s)=(1-s)^{-\lambda}(1+s)^{-(2-\lambda)}.
$$

This follows by substituting $v=U/(1-U)$ in its defining integral and rescaling $v$ by $(1-s)/(1+s)$. For $\lambda\ne1$, neither edge has finite strictly positive density. Take $(t-y)'=\exp[-(2-\lambda)\tau]$ and $(t+y)'=\exp(\lambda\tau)$. The squared chord interval is $(\Delta t-\Delta y)^\lambda(\Delta t+\Delta y)^{2-\lambda}$. The two midpoint factors cancel at **all** lags even though the interval is not quadratic. This is an obstruction on a single projection. A compact three-dimensional spectral law with that projection can be made by adding two independent bounded, centered transverse components. No local field dynamics is asserted for this general positive spectral example.

**Other limits.** A track at constant velocity gives stationarity for any spectrum here. A detector blind to another branch gives no constraint on it. Angle-dependent or changing couplings can invalidate the five-chord reduction. A different state or a nonlinear clock-dependent gain can imitate drift. A change in an unmeasured part of the spectrum might change the fastest signal while leaving all observed values unchanged. Even a complete success does not show that acceleration is thermally harmless, that the entire apparatus obeys the same dynamics, or that all physical observers can construct such tracks. A global thermal interpretation would require additional conditions on the analytic correlation and the detector.

[The replay](acceleration.py) checks polynomial identities, exact positive decompositions, the mixed-speed example, the five-line ambiguity and finite error bounds. It includes numerical comparisons of the exceptional stationary trajectories. The differential and spectral implications are written proofs. No laboratory data or Lean formalization is claimed.
