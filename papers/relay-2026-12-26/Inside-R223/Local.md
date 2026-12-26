# Reading the dispersion with a short-range receiver

**Daniel John Murray · The Bounded Observer · R223 · Analytical draft for review**

[Guide](README.md) · [Checks](local.py)

## 1 · A different experiment for the same mathematical question

Can a local receiver tell which momenta travelled to it? Give a freely moving packet a finite internal record prepared **at the source**. One component is the packet itself. The others are its spatial derivatives. A small detector far away samples those components coherently on arrival. Their ratios give the momentum that travelled at the source-to-detector velocity. Vary that velocity slightly between runs. The curvature of the resulting momentum map decides the cubic and common-geometry tests in *R222 Motion*.

Here is a model with a fixed compact source, a fixed-range positive interaction, a finite positive-energy clock and a one-bit receiver. The Hamiltonian is constant in time. No return kick, intermediate control, long-range coupling, label-dependent energy adjustment or arrival-time supply of a fresh quantum state is used. The same preparations work for the square-root band and the explicit failing band. The cost is real. The click probability per launch falls as $T^{-d}$ at fixed aperture, the clock has order $T$ levels, and many launches are needed. We reconstruct the **coefficients** of the R222 tests. We do not reproduce their high-visibility echo. Section 8 removes even the assumption that internal labels survive the flight.

The construction uses the classical preparation settings of R222 *Separate*, the autonomous clock question of *Reference* and the recoil question of *Recoil*. The clock is a finite Fourier sum. The propagation calculation is elementary stationary phase. Neither technique is claimed as new. The point here is the error in a ratio of **local records** after the entire detector interaction. We give the estimates because merely finding a stationary ray does not justify differentiating measured ratios.

## 2 · Source and statement

Take $d=2$ or $3$ and the smooth, strictly convex, positive-Hessian, bounded-speed bands $E$ on all momentum space of Motion, with $E$ bounded below and five continuous derivatives. For the tail estimates assume additionally that derivatives through order four grow at most polynomially. Shift the common energy floor to zero. Set $\hbar=1$. Use affine coordinates for position and their dual momentum coordinates. Fix a compact patch of velocities inside the gradient image. On this patch write

$$
 p(v)=(\nabla E)^{-1}(v),\qquad L(v)=p(v)\cdot v-E(p(v)).
$$

Inject one particle in the normalized state

```math
 \Psi=(f,D_1 f,\ldots,D_d f)/Z,\qquad D_j=-i\partial_{x_j},
 \qquad Z^2=\|f\|^2+\sum_j\|D_j f\|^2.
```

All $d+1$ labels propagate under the **same** $E(D)$. Momentum is in fixed laboratory units. The preparation is a known vector-valued wavefunction in a fixed compact region. There is no measurement of launch momentum. Use smooth compactly supported $f$ with Fourier transform nonzero at the relevant momenta. This need not encode any band information. For instance, take a smooth compact bump $a$ of integral one, $a_n(x)=2^{nd}a(2^nx)$ and sum $`2^{-n^2}a_n*\tilde a_n`$ for $n\ge1$, with $\tilde a_n(x)=\overline{a_n(-x)}$. Every derivative series converges uniformly, the support stays compact and the Fourier sum is strictly positive, since each term is nonnegative and the transforms of $a_n$ approach a nonzero constant pointwise.

At the receiver choose one unit label vector $\ell$ before each run. Let $P_\ell(T,v)$ be the probability of reading one on its bit at time $T$ after a launch at time zero. For the fixed station centred at $Tv$ constructed below, with $\ell_0=e_0$ and $\ell_{j\pm}=(e_0\pm e_j)/\sqrt2$, we obtain uniformly on the patch

$$
 P_0\asymp T^{-d},\quad P_{j\pm}=O(T^{-d}),\qquad
 \boxed{\frac{P_{j+}-P_{j-}}{2P_0}=p_j(v)+O(T^{-1}).} \tag{1}
$$

The constants can depend on the patch, source, band and detector. In particular a nearly dark source can be very expensive. There is **one physical detector setting per launch**, with identical hardware and different local label projections. Lost particles remain in the denominator when estimating each probability.

## 3 · Free arrival and the extra power of time

Let $u_j(x,t)$ denote the free components, including $1/Z$. For $t$ large and $w=x/t$ in a slightly larger compact patch,

$$
 u_0(tw,t)=t^{-d/2} e^{itL(w)}
 \left(\frac{e^{-i\pi d/4}\widehat f(p(w))}
 {Z\sqrt{\det E''(p(w))}}+o(1)\right),\qquad
 u_j(tw,t)-p_j(w)u_0(tw,t)=O(t^{-d/2-1}). \tag{2}
$$

Use the unitary Fourier transform. The second estimate requires more than cancellation in the leading term of the first. Here are details.

* In momentum $P$ the phase is $\phi=w\cdot P-E(P)$. In a fixed small ball about $p=p(w)$, write $P-p=-B(P)^{-1}\nabla\phi$ where $`B(P)=\int_0^1 E''(p+s(P-p))\,ds`$. The inverse is uniformly bounded there. Outside the ball the gradient of the phase stays bounded away from zero even at infinity. Indeed along each ray from $p$, the radial derivative of $E(P)-w\cdot P$ is increasing and is uniformly positive already at the ball boundary. With a smooth partition, three integrations by parts in the exterior using $\nabla\phi/|\nabla\phi|^2$ give $O(t^{-3})$ by rapid amplitude decay and the polynomial growth assumption.
* A smooth localized amplitude with two bounded derivatives in the ball gives $O(t^{-d/2})$. The inner radius $t^{-1/2}$ costs this by volume. On dyadic annuli of radius $r$ outside that core, rescale by $r$ and integrate by parts twice, giving $O(r^d(tr^2)^{-2})$. The rescaled phase divided by $r^2$ after subtracting its central value has bounded derivatives through order three and gradient bounded away from zero on the annulus. The bounds sum for $d<4$. The part beyond $R t^{-1/2}$ costs $O(R^{d-4}t^{-d/2})$ with smooth cutoffs. Rescaling the core and then sending $R$ to infinity gives the first formula by the oscillatory Gaussian integral with Hessian $-E''(p)$. All estimates are uniform over the compact patch.
* The label difference inserts $P_j-p_j$ into the amplitude. Substitute the gradient identity and integrate by parts once on the local cutoff. This gives $1/t$ times a localized amplitude with two bounded derivatives, since $E$ is $C^5$. The preceding estimate applies. The exterior $O(t^{-3})$ is small enough in both dimensions.

Write $s=t-T$, $z=x-Tv$. For $|z|\le R_0$ fixed and $-cT\le s\le0$ with small fixed $c>0$, the free local field has size $O(T^{-d/2})$ and

$$
 u_j(x,t)-p_j(v)u_0(x,t)
 =O\big(T^{-d/2-1}(1+|s|)\big). \tag{3}
$$

Indeed $p(x/t)-p(v)=O((|z|+|s|)/T)$. For bounded $s,z$, the leading field of component zero is $T^{-d/2}e^{iTL(v)}$ times the nonzero coefficient in (2) times $e^{ip(v)\cdot z-isE(p(v))}$, with uniform little-oh error at that scale. This follows from $\nabla L=p$. The phase $TL(v)$ will drop out.

## 4 · A finite clock carried by the receiver

Fix a frequency scale $\Omega>0$ independent of $T$. Take $M=\lceil4T\Omega/(2\pi)\rceil$, clock levels $\omega_j=2\pi j/(4T)$, $j=0,\ldots,M$, and a unit vector $\chi$ with squared components proportional to $W(j/M)$ for a fixed nonnegative nonzero smooth bump supported in $(0,1)$. Let $C$ denote the diagonal clock Hamiltonian. Initialize it at launch in $e^{iTC}\chi$. Its free state at time $T+s$ is $\chi_s=e^{-isC}\chi$. For $|s|\le T$,

$$
 F_T(s)=\langle\chi,\chi_s\rangle,\qquad
 |F_T(s)|\le K_n(1+\Omega|s|)^{-n}
 \quad\text{for every fixed integer }n\ge1. \tag{4}
$$

Indeed the normalized weights extended by zero have $`n`$th finite differences of summed absolute value $O(M^{-n})$, by the derivative bounds on $W$ and the Riemann sum normalization. Multiply the Fourier sum by $(1-e^{-2\pi i s/(4T)})^n$ and use the differences. The trivial bound one controls the origin. Also $|F_T(s)|\ge1/2$ for $|s|\le c_0/\Omega$ with fixed small $c_0$ by the maximum frequency. All clock energies stay bounded as $T$ grows. The initial phase and the level spacing require a calibrated duration. The clock is allowed to trigger during the read window. It need not be measured, stopped or reset at its centre.

Take a real smooth function $0\le g\le1$ of fixed compact support, not identically zero. On the receiver's bit use $G=(I-\sigma_x)/2$. Starting in bit zero, evolve for time $T$ with

```math
 H_\ell=E(D)+C+
 \kappa\,g(X-Tv)\otimes|\ell\rangle\langle\ell|
              \otimes|\chi\rangle\langle\chi|\otimes G . \tag{5}
```

Here $Tv$ is the specified fixed location of this run. Tensor identities are suppressed. The interaction is bounded positive, of fixed norm at most $\kappa$, and zero outside the detector. The full generator is self-adjoint, bounded below and constant in time. Total energy is conserved during a run and its mean is bounded uniformly in $T$. The support for this version of the detector supplies a spatial reference. Section 6 considers recoil. The timer is a local internal degree of freedom of the station, with a growing number of levels. There is no assumption that its dispersion is the band under test.

## 5 · What the real detector records

Only the scalar incident wave $\ell^\dagger\Psi$ in the coupled label enters the click channel. On this channel let $\mathcal A$ map an initial scalar wave to the entire final bit-one amplitude, retaining all other degrees of freedom. The same linear map is used in every setting. Put $A_j=\mathcal A\Psi_j$. By Duhamel's formula the only source for the clicked amplitude is the interaction applied to the free incoming state, propagated from that insertion to the read by the **full** unitary and projected onto bit one. In particular, writing $g_Y=g(X-Tv)$,

```math
 \|A_j-p_j(v) A_0\|
 \le\kappa\!\int_{-T}^{0}|F_T(s)|
 \,\|g_Y[u_j(\cdot,T+s)-p_j(v)u_0(\cdot,T+s)]\|\,ds
 =O(T^{-d/2-1}).
```

Use (3) near the end and bounded free norms for $s<-cT$, where (4) beats any inverse power after integration. Likewise $`\|A_0\|=O(T^{-d/2})`$. Thus even strong scattering at the detector acts on the same leading vector for every label. It remains to rule out a dark detector.

**A working window exists.** Choose sufficiently large fixed $\Omega$ and a small fixed $\kappa>0$. For the first-order insertion replace the subsequent full propagator by the free one. The norm error in $A_0$ is bounded by

```math
 \kappa^2\int_{-T}^0 |s|\,|F_T(s)|\,\|g_Y u_0(\cdot,T+s)\|\,ds
 \le O(\kappa^2 T^{-d/2}\Omega^{-2})+o(T^{-d/2}).
```

This uses the interval $|s|$ after the insertion, so the error does not grow like $\kappa^2T^2$. To lower-bound the first-order norm take its inner product with the normalized output test vector having clock $\chi$ and spatial wave $`h_p(z)=g(z)e^{ip\cdot z}/\|g\|_2`$ in detector coordinates. This vector is used only in the proof. Write $p=p(v)$. Apart from the nonzero coefficient and carrier phase in (2), the matrix element is

```math
 \frac{i\kappa}{2}T^{-d/2}
 \int_{-T}^{0} |F_T(s)|^2\, b_p(s)\,ds+o(T^{-d/2}),
 \qquad
 b_p(s)=\langle h_p,e^{is(E(D)-E(p))}g(z)e^{ip\cdot z}\rangle .
```

Indeed the outgoing free clock contributes the conjugate of $F_T(s)$ and $\langle1|G|0\rangle=-1/2$. Restriction to bounded $s$ uses the plane-wave limit in section 3. The remaining tails are uniformly controlled by (4) and the same local estimates. Now $`b_p(0)=\|g\|_2>0`$ and $|b_p(s)-b_p(0)|\le K|s|$ uniformly by the smooth spatial envelope and the bounded-speed band. The integral of $|F_T|^2$ over the displayed interval is at least a constant times $1/\Omega$, while the error from replacing $b_p(s)$ by $b_p(0)$ is $O(\Omega^{-2})$. First choosing $\Omega$ and then $\kappa$ proves $`\|A_0\|\gtrsim T^{-d/2}`$ for sufficiently large $T$.

Finally $`P_0=\|A_0\|^2`$ and $`P_{j\pm}=\|A_0\pm A_j\|^2/2`$. Subtraction gives (1) directly. The apparatus never measures the plane-wave phase, the incoming momentum, the clock state or an unobserved launch parameter. It reads one bit.

## 6 · A mobile receiver with exact total momentum conservation

Replace $g(X-Tv)$ by $g(X-Y)$, add the receiver kinetic energy $J(D_Y)$, and carry the clock and bit on that receiver. The interaction has fixed physical range in $X-Y$ and now commutes with simultaneous translations. Energy and total momentum are both conserved. Choose a normalized smooth compact packet $r$ and supply the receiver **at launch** with wavefunction

$$
 e^{iTJ(D_Y)} r(Y-Tv).
$$

Its free position envelope at the read is $r(Y-Tv)$. This is a focused initial condition with $T$-independent energy expectation. Preparing it generally requires an aperture growing with $T$ and knowledge of $J$. A calibrated quadratic receiver suffices. One can instead use $J=E$ if that focusing operation is independently available. The latter choice does not explain how to focus an unknown band.

For completeness let $J$ be a nonnegative real band with derivatives through order three of at most polynomial growth. Put $y=Y-Tv$, $r_s=e^{-isJ(D_y)}r$. Fourier differentiation gives $`\||y|^3 r_s\|\le K(1+|s|)^3`$. In the integrals of section 5 the incident field is now multiplied by $r_s(y)$ and $g(z-y)$. For $|y|\le c'T$ and $|s|\le cT$, take both constants small. Equation (3) still holds with an extra $|y|$ inside its parentheses. Integrating over $z,y$ costs at most a polynomial in $1+|s|$ times the same power of $T$, because the allowed $z$ at each $y$ have fixed volume. Outside that region in $y$ the full free target norm and the tail bound $K T^{-3}(1+|s|)^3$ suffice. This is smaller in $T$ than $T^{-d/2-1}$ for $d=2,3$. The clock controls all the polynomial factors and the early times.

For the lower bound use the normalized two-body test vector $`g(z-y)e^{ip\cdot z}r(y)/\|g\|_2`$. The integrand $b_p(s)$ now uses the free operator $E(D_z)+J(D_y)-E(p)$ and the incident factor $g(z-y)e^{ip\cdot z}r_s(y)$. Its value at zero is unchanged and its difference from that value is again $O(|s|)$ by unitarity, the finite derivative norms at zero and $`\|r_s-r\|\le |s|\|J(D_y)r\|`$. The bounded-$`s`$ plane-wave limit follows first on bounded $y$, then by the stated moment bound and the local estimates. Hence (1) holds here too. The final bit is read on the receiver. We have assumed that its internal record is accessible.

## 7 · Which part of the physics does this decide?

The free labels retain their source relation to momentum. The receiver estimates $p(v)=\nabla L(v)$, directly in dual coordinates. Let $A=E''(p(v))$ and $B=L''(v)$. Differentiate $\nabla E(p(v))=v$ twice to get

$$
 B=A^{-1},\qquad D^3L(v)[u,u,u]=-D^3E(p(v))[Bu,Bu,Bu].
$$

Consequently $D^3E[k,k,k]$ is a linear form times $k^TAk$ exactly when $D^3L[u,u,u]$ is a linear form times $u^TBu$. Indeed take $k=Bu$. Likewise two Hessians at a common velocity are proportional exactly when their inverses are proportional. These are the two algebraic questions in Motion. The sign of the cubic reverses on passing to the dual description. No Euclidean metric is needed to declare the two tests equivalent.

For a direction $u$ sample (1) at $v,v+\delta u,v-\delta u$. Write $\tilde p$ for its population ratio. Then

$$
 \frac{\tilde p(v+\delta u)-\tilde p(v-\delta u)}{2\delta}
 =Bu+O(\delta^2+1/(T\delta)),
$$

$$
 u^T\frac{\tilde p(v+\delta u)+\tilde p(v-\delta u)-2\tilde p(v)}{\delta^2}
 =D^3L[u,u,u]+O(\delta^2+1/(T\delta^2)).
$$

Here $p$ is $C^4$. A fixed list of coordinate directions and their sums with repetitions reconstructs the tensors by polarization. One may then evaluate the seven three-dimensional balances in the measured metric. For instance in a measured orthonormal frame the coefficients of $u_i^3$ determine the only candidate linear factor, after which all mixed coefficients are checks. Proportionality of two positive matrices can likewise be tested by dividing each by the same chosen positive linear functional of that matrix, such as its coordinate trace. The truth of equality after this normalization is independent of axes.

Taking $T\delta^2\to\infty$ suffices. The R222 choice $T=\delta^{-7/2}$ is permitted. These tests estimate a fixed nonzero discrepancy consistently. For finite samples a threshold requires quantitative error bounds. One explicit asymptotic design is $n=\lceil T^d\delta^{-4}\log(1/\delta)\rceil$ independent launches per setting as $\delta\to0$. Bernoulli variances are $O(T^{-d}/n)$ for the sample frequencies. Divide by the reference probability of order $T^{-d}$ and use Chebyshev's inequality. For any fixed finite list of settings the resulting ratio errors are $o_{\Pr}(\delta^2)$ and the reference counts are nonzero with probability tending to one. This is a sufficient cost for this protocol, **not an optimality bound**. The sample burden in three dimensions is severe.

On a connected velocity patch, integration determines $L$ up to an additive constant and hence recovers $E(p(v))=p(v)\cdot v-L(v)$ up to a constant. The local tests alone cannot verify the global hypotheses of the square-root classification. Changing a band outside the sampled range can preserve the limiting ratios there. Conversely a failure of the derivative record's preparation or preservation can mimic a failure of a dispersion. The label transfer itself must be checked. A spatially short-range interaction does not make a general Fourier multiplier $E(D)$ a causal field equation. A finite internal clock with calibrated levels, known derivative preparation, detector read time and either a fixed support or a focused receiver remain physical inputs.

### A cheaper route to the transverse comparisons

The matrix called $B$ in [Stability](Stability.md) is a different normalization. Denote its record by $R$ here. The local receiver supplies it **without energy measurements or second differences of the ratios**,

$$
 R(p(v))=(\det B(v))^{-1/(d+2)} B(v),\qquad B(v)=D p(v).
$$

Use the first central difference above and symmetrize. On a compact patch with eigenvalues bounded away from zero, the normalization has bounded first derivative. Hence its population error is $O(\delta^2+1/(T\delta))$. There is also error in locating the transverse direction. For a fixed finite list of distinct momentum settings separated by at least $\rho>0$, replacing each $p$ by its ratio perturbs the orthogonal projector onto the annihilator of $p'-p$ by $O(1/(T\rho))$ in fixed coordinates, by normalizing that displacement. Thus the compressed matrix of the transverse difference has total error

$$
 O\big(\delta^2+1/(T\delta)+1/(T\rho)\big).
$$

For consistency on a fixed list it suffices that $T\delta\to\infty$ and that each sample ratio error be $o_{\Pr}(\delta)$. The same variance argument now needs only $\lceil T^d\delta^{-2}\log(1/\delta)\rceil$ launches per setting. Use (1) to locate the comparisons. Applying the full survey bounds in Stability additionally requires its stated arrangement of momentum settings, calibration and coverage. This receiver does not guarantee any of those conditions.

## 8 · Remove the travelling label and the derivative preparation

There are two ways to keep the record at the source. The detector can use the **same scalar interaction for every launch**. First, for setting $\ell$ prepare the normalized scalar input proportional to $\ell^\dagger\Psi$. Multiply the observed click probability by the known preparation norm squared $`\|\ell^\dagger\Psi\|^2`$. The result is exactly $P_\ell$ by section 5. This version needs no travelling tag.

Second, prepare two copies of the same normalized source shape in coherent spatial superposition inside the launch region. For a fixed displacement $a$ put $f_a(x)=f(x-a)$, now using $`\|f\|=1`$. Take the support radius small enough that the copies are disjoint. The settings are $f$ alone and

$$
 (f+e^{i\varphi}f_a)/\sqrt2,\qquad
 \varphi=0,\ \pi,\ -\pi/2,\ \pi/2 .
$$

Write $`Q_*`$ and $Q_\varphi$ for their click probabilities. The scalar detector map of section 5 satisfies

```math
 \|\mathcal A f_a-e^{-ip(v)\cdot a}\mathcal A f\|=O(T^{-d/2-1}).
```

Indeed the local amplitude in section 3 now contains $e^{-iP\cdot a}-e^{-ip(w)\cdot a}$. Integrate the derivative of the exponential along the segment from $p(w)$ to $P$ to factor out $P-p(w)$, and apply exactly the same gradient argument. Changing $w$ back to $v$ costs the same as in (3). Polarization gives

```math
 Z_a(v)=\frac{Q_0-Q_\pi+i(Q_{-\pi/2}-Q_{\pi/2})}{2Q_*}
       =e^{-ip(v)\cdot a}+O(T^{-1}).
```

One displacement leaves an absolute phase ambiguity. For the derivatives we need only

$$
 -\arg\big(Z_a(v\pm\delta u)\overline{Z_a(v)}\big)
 =a\cdot[p(v\pm\delta u)-p(v)]+O(T^{-1}).
$$

The principal argument is unambiguous for sufficiently small $\delta$ and large $T$ by continuity on the compact patch. Use $d$ linearly independent displacements to invert the resulting linear system. The first and second differences of section 7 require just those increments. Thus phase control **inside a fixed source region**, a classical setting record, a scalar free carrier and a local click suffice for both derivative criteria. This avoids assuming the very common propagation law of distinct internal states that one may want to test. It still assumes a coherently prepared single band. Detector locations for nearby velocities may be changed between runs. No detector needs the source phase setting.

## 9 · A cost that survives changing the readout

For a fixed-aperture receiver in this model the same argument bounds the **whole joint state** relative to the no-interaction state by $C T^{-d/2}$ in norm. In section 5 simply omit the bit projection in Duhamel's formula. This applies also to any bounded local interaction whose norm on the free incoming product is bounded by a constant times the local particle norm times the integrable clock envelope (4). Consider two possible bands with the same prepared receiver and the same uncoupled receiver evolution, and $n$ independent launches. Only receiver records are available. For each band, the squared overlap with its no-interaction state per launch is at least $1-C^2T^{-d}$. Products multiply overlaps. The pure-state trace distance is at most $\sqrt{n}C T^{-d/2}$, since $1-(1-x)^n\le nx$. Discarding the carriers can only reduce this distance. Both uncoupled receiver states are identical. The triangle inequality therefore bounds any difference of receiver-only outcome probabilities by

```math
 \min\{1,\,2C\sqrt{n/T^d}\}.
```

This permits a collective final measurement of the stored receiver records. A nonvanishing distinction requires order at least $T^d$ independent launches in this class. For a fixed pair of bands with different $p(v)$ on a common interior ray, (1) attains that order at fixed confidence by taking a sufficiently large constant times $T^d$ launches per setting. The additional $\delta^{-4}$ in section 7 pertains to shrinking differences. This argument gives no such lower bound on that factor, or on a detector array, an unrestricted long interaction, coherent recycling, or measurements of the outgoing carrier.

## 10 · Numerical checks

[The script](local.py) checks finite Fourier clock tails and inversion of the two explicit bands. In two dimensions the inverse cubic balance at $p=(1,0)$ is approximately zero for the square root and $-0.4025384$ for the extra square root of Motion, with the predicted sign reversal. It also evolves a periodic approximation to (5) for $E=\sqrt{1+|p|^2}$, $v=(1/2,0)$, a Gaussian source, nine receiver sites, clock scale $3$ and coupling $1/2$. The $192$ by $192$ grid has spacing $1/2$. These are numerical choices, including a Gaussian in place of the compact source of the theorem.

The code uses midpoint interaction kicks. On the active eigenvector of $G$ each kick adds $(e^{-i\kappa g\Delta t}-1)$ times the incoming clock projection. Propagating and summing these injections with the free spatial kernel times $F_T$ keeps the complete history of repeated scattering on this grid, as in the return expansion of *R222 Feedback*. The clicked amplitude has half the norm of the accumulated difference. The script calculates its Gram matrix, including all cross terms. With step $1/4$, as $T$ increases from $12$ to $24$ to $48$, the ratio estimates are about $0.724$, $0.641$, $0.603$ against $1/\sqrt3\approx0.577$. At $T=48$ doubling the step changes the estimate by about $0.00011$. The remaining discrepancy is visible. These are illustrations with periodic boundaries and discretization error, not continuum error certificates or experimental data.
