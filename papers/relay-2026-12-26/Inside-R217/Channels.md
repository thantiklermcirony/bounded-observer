# How much can a noisy observer learn from one field?

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Operational theorem](Budget.md) · [Finite windows](Tube.md) · [Steady records](Steady.md) · [Binding](Binding.md)

## Part I · A bound independent of the choice of detector

### 1 · State the access and noise assumptions first

Let a bit be equally likely to be positive or negative. It specifies two deterministic histories $s_+,s_-$ on an observation region $\mathcal D$. These can be the real components of one complex field, or a larger vector including its first derivatives when a corresponding bound is available. Use the squared norm with the stated spacetime volume and component calibration. For clarity put

$$
 S_\pm=\int_{\mathcal D}|s_\pm|^2 .
$$

The observer may choose sensors and regions using the entire earlier transcript and independent randomization. Each request $j$ returns a finite real vector. **At a common earlier history** the two conditional laws are Gaussian with means $m_{\pm,j}$ and the same positive definite covariance $\Sigma_j$. Both gains and covariance may depend on earlier answers. Write $\mu_{\pm,j}=\Sigma_j^{-1/2}m_{\pm,j}$. Require

```math
 \|\mu_{+,j}-\mu_{-,j}\|^2
 \le g_j^2\int_{D_j}|s_+-s_-|^2,\qquad
 \sum_j g_j^2{\bf1}_{D_j}(z)\le G\quad\text{for almost every }z\in\mathcal D. \tag{1}
```

Here $D_j\subset\mathcal D$ is the requested region. The cumulative inequality holds along every allowed history. This is a bound on sensitivity relative to the noise. It permits nonlinear responses satisfying that bound, finite apertures, arbitrary overlap, parallel sensors, adaptive stopping and unlimited computation on the transcript. A vector sensor has one bound on its entire whitened output. Repeating a measurement with independent noise spends more sensitivity on the same region. A joint measurement on disjoint parts can use each part once. The prior, control policy, common timing window and side information must not disclose the bit.

If allowed inputs are a family of possible signals, a uniform Lipschitz bound on the whitened mean over that family suffices. Each protocol below can only use the stated channel. No sign-specific outside controller, active injection into the fields or access to a second field is granted.

### 2 · Exact Gaussian comparison for an adaptive history

Let $\Phi_{\rm N}$ denote the standard normal distribution function. For any such protocol,

$$
 \boxed{\ P_{\rm success}\le\Phi_{\rm N}(\sqrt B),\qquad
 B=\frac G4\int_{\mathcal D}|s_+-s_-|^2
 \le\frac G2(S_++S_-).\ } \tag{2}
$$

The first bound is sharp for known deterministic histories with full access to the indicated region. Take a single scalar projection onto their normalized difference, multiply by $\sqrt G$, add unit Gaussian noise and threshold halfway between its means. This may require a known template and collection of the whole record before deciding.

**Proof.** Whiten the next conditional answer, subtract the midpoint of the two possible means, and rotate the result onto their difference. The informative coordinate is a normal of variance one and mean $\pm d_j$, with $`d_j=\|\mu_{+,j}-\mu_{-,j}\|/2`$. The orthogonal coordinates are independent unit normals. When $d_j=0$ all coordinates can be simulated directly. The transformations at that step depend only on the protocol, the two hypotheses and the common earlier answers. By (1) the sum of $d_j^2$ along any path is at most $B$.

Start with a **single** normal random variable of mean $\pm B$ and variance $B$. We will simulate the whole transcript from this variable and randomness independent of the sign. Suppose the remaining variable $Z$ conditional on the previous simulation and the sign has mean $\pm R$ and variance $R$, with a normal law. Put $p=d_j^2\le R$. For $p>0$ draw a fresh unit normal $\xi$ and form

```math
 Z_1=(p/R)Z+\sqrt{p(1-p/R)}\,\xi,\qquad Z_2=Z-Z_1 .
```

Conditionally these are jointly Gaussian with means $\pm p,\pm(R-p)$, variances $p,R-p$ and covariance zero. Supply $Z_1/\sqrt p$ along the informative direction. Simulate the orthogonal coordinates independently and invert the transformations. Keep $Z_2$ with remaining budget $R-p$. A zero-cost request leaves the budget unchanged. If $R=0$ all remaining requests have zero cost. The procedure holds inductively on every step, including any stopping choice. The same recursion defines the law of a countable transcript since all finite prefixes agree.

Processing this one starting variable cannot improve the best decision based on it. Thresholding it at zero succeeds with probability $\Phi_{\rm N}(\sqrt B)$ for $B>0$, by directly comparing the normal densities. At $B=0$ the success is one half. The final inequality follows from the squared triangle estimate. This proves (2). If an unknown preparation parameter is independent of the bit, one can grant the observer its value, apply a uniform bound conditionally and then average.

There is also a noise model independent of any probability law. If each input history may be perturbed in its own $L^2$ ball of radius $e$ and $`\|s_+-s_-\|_2\le2e`$, the common midpoint is admissible for both. A decision from that input, even with adaptive queries, cannot guarantee success above one half for both signs. This concerns a common perturbation to the offered record, as distinct from fresh independent noise at every query.

**A wider class of channels.** One can replace the Gaussian assumption and (1)'s first inequality by a condition on each conditional output law. With densities $p_+,p_-$ in a common measure, define its affinity $H_j=\int\sqrt{p_+p_-}$. Require $H_j\ge\exp(-g_j^2\int_{D_j}|s_+-s_-|^2)$ at every common history. Keep the cumulative gain bound in (1). Then the affinity of the whole transcript is at least $\exp(-G\int_{\mathcal D}|s_+-s_-|^2)$. Indeed use the normalized conditional densities $\sqrt{p_+p_-}/H_j$ to define an auxiliary random history. The joint affinity of the first $m$ answers is the expectation under this history of the product of the first $m$ conditional affinities. Every path satisfies the lower bound. Cauchy–Schwarz applied to the difference and sum of the square roots of the two joint densities bounds total variation by $\sqrt{1-H^2}$ for joint affinity $H$. Consequently

$$
 P_{\rm success}\le
 \tfrac12\left(1+\sqrt{1-\exp(-2G\int_{\mathcal D}|s_+-s_-|^2)}\right).
$$

This holds for every finite prefix and thus every decision on a countable transcript, by approximating its decision event in the mixture of the two laws with finite-prefix events. A stopped protocol can be padded with identical zero-gain outputs. This covers discrete and continuous laws with the stated regularity. An arbitrarily sensitive discontinuous detector can violate it.

### 3 · Consequences for clock and signal tests

For the mixed steady profiles of [Steady](Steady.md) let the hypotheses be a state and its complex conjugate. Both have the same duration and charge magnitude. Give the observer the fast field, even with first derivatives, over $n$ full turns. At an exposed boundary $a=\tau_1^2\downarrow0$ with $\tau_2^2$ bounded below, (2) gives

```math
 P_{\rm success}\le
 \Phi_{\rm N}\!\left(\sqrt{C G n(\sqrt a\,q^2+a q)}\right). \tag{3}
```

This permits the entire spatial slice at each time. If a target success $1-\epsilon>1/2$ is fixed, the expression inside the outer square root must reach $[\Phi_{\rm N}^{-1}(1-\epsilon)]^2$ or more. For fixed $G,n$ this requires $q$ at least of order $a^{-1/4}$ as $a\to0$. This is a necessary lower bound. For fixed positive $q$, the product $G n$ must grow at least as $a^{-1/2}$. Waiting one whole turn already takes order $a^{-1/2}$ in the lab. A finite fixed count of turns does not buy enough sensitivity when the charge and sensor budget are bounded.

In the [example with attraction in the slow field alone](Halo.md) the fast field has integrated squared amplitude of order $a$ on each spatial slice at fixed binding charge. Thus the full-space squared amplitude over one turn is of order $\sqrt a$. When the coherent spatial template is known and all of it is accessible, the four-quadrature construction of §5 applies with conjugate spatial profiles. Its squared signal strength over one turn has this same order. A fixed target error then costs gain $G$ of order $a^{-1/2}$, matching the power in (3) at fixed charge. The full-space calculation gives no uniform finite aperture requirement.

For more general time histories the bound applies whenever one has the corresponding integrated signal estimates. In particular the [finite-window calculation](Tube.md) can be substituted directly for field values on its specified observation regions. If one sector is weak, its independent readout fails under (1). A decoder given all sectors simultaneously could use a stronger sector instead.

Both signal bounds depend on the chosen units. Near an exposed boundary, changing to the fast field's comoving wave coordinates has bounded operator and inverse norms as shown in [Steady §4](Steady.md). Near a common boundary this need not hold. The following construction avoids a spurious loss from imposing a fixed lab duration even when a clock turns increasingly slowly.

## Part II · A successful detector in common geometry

### 4 · Obtain a pair whose rest shape is unchanged

Take the mixed theory of [Steady §2](Steady.md) with both $G_i=G_0$ and both $\alpha_i=\alpha$. Choose a common velocity $b$ in the open cone. Put

$$
 w=b-\alpha,\quad V_0=G_0^{-1/2}w,\quad
 \delta=1-|V_0|^2,\quad \lambda=\sqrt\delta,\quad
 H=G_0-ww^T,\quad d=\sqrt{\det G_0}.
$$

Let $P_\parallel$ project onto $V_0$ (zero at $V_0=0$), $P_\perp=I-P_\parallel$ and
$L=G_0^{1/2}(P_\perp+\lambda P_\parallel)$. Then $LL^T=H$, $\det L=d\lambda$ and $L^{-1}w=V_0/\lambda$.

In normalized rest coordinates take a fixed positive charge $q_0$ large enough for a bound minimizer. The equal-field compact trial with both momenta equal to $i$ times their fields beats the free cost per charge for sufficiently broad envelopes. The negative self-attraction gains volume and the gradient costs only length. The [binding argument](Binding.md) gives existence. At rest one can take nonnegative real spatial profiles $f_i$ and momenta $i\nu f_i$, with $\nu=q_0/\int(f_1^2+f_2^2)>0$. Indeed at fixed profiles the kinetic energy is minimized by that common rotation, and replacing the profiles by their moduli does not increase the gradient or alignment cost. Neither profile vanishes identically since, in the equation of a vanishing component, the linear mixing would force the other to vanish too. The profiles are continuous by the elliptic equations with $L^2$ right sides and the three-dimensional $H^2$ embedding. They are strictly positive since $(-\Delta+2)f_i$ equals $\nu^2 f_i+f_j$ plus a nonnegative attractive force, and the Green kernel is strictly positive.

For any $b$ set $q=d q_0$, $\omega=\lambda\nu$ and $\zeta=L^{-1}(X-bt)$. The two possible rotation signs $\sigma=\pm1$ with an unknown common phase $\varphi$ have fields

$$
 \phi_{i,\sigma}(t,X)=e^{i\varphi} f_i(\zeta)
                e^{i\sigma(\omega t-\nu V_0\cdot\zeta)} . \tag{4}
$$

To verify this transport, fix the total squared field mass $M$ in the lab. Use the square completion of [Steady §2](Steady.md) with signed multiplier $\sigma\delta q/M$ and both fields carrying the same spatial phase ramp $-\sigma\delta q H^{-1}w/M$. Their alignment energy is unchanged. Taking moduli after removing the ramp gives the minimum over nonnegative amplitudes $u_i$ of

```math
 \tfrac12\sum_i\int|\nabla u_i|_H^2+\int V(u_1,u_2)+\frac{\delta q^2}{2M}.
```

The momentum square is zero at $\pi_i=i\sigma(\delta q/M)\phi_i-w\cdot\nabla\phi_i$, giving the required signed charge. Changing variables by $L$ divides the cost by $d\lambda$ to give the normalized rest functional with charge $q_0=q/d$, independently of $b$. Thus (4) is a minimizing motion with the stated rate and ramp. Over the lab duration $T=2\pi/\omega$ the product of duration and moving energy is $2\pi d$ times the normalized rest minimum divided by $\nu$. It is finite and independent of velocity.

### 5 · Read the sign with four quadratures in one vector observation

Take a bounded region $D$ in $\zeta$ coordinates with $\int_D f_i^2>0$. The full observation window is $0\le t\le T$ with $X=bt+L\zeta$, $\zeta\in D$. Take the whole window for sampling, or use just the middle half $T/4\le t\le3T/4$ if a round-trip constraint is imposed. Write $I$ for the sampled time interval, of length $|I|=\beta T$ where $\beta=1$ or $1/2$.

For the round-trip case take $D$ inside the ball $|\zeta|\le\pi/(4\nu)$. The common cone in coordinates $s=\lambda t-V_0\cdot\zeta,\zeta$ is the unit-speed cone, by direct substitution in the wave form. The start and end events at the centre have times $0,2\pi/\nu$ in $s$. Every event of the middle half in $D$ has $s\ge|\zeta|$ and $2\pi/\nu-s\ge|\zeta|$, so lies in the causal diamond. This accommodates the geometric timing of access. Actual control and comparison devices are still assumed.

In the **lab spacetime** norm of the sampled domain, the squared signal for either sign is

```math
 A_i^2=\int_I\!\int_{bt+LD}|\phi_{i,\sigma}|^2\,dX\,dt
       =\beta\frac{2\pi d}{\nu}\int_D f_i^2\,d\zeta .
```

Both this value and the spacetime volume are independent of $b$. Spatial contraction and the longer lab period cancel exactly. The phase shift $-\nu V_0\cdot\zeta$ is fixed at each site and is retained in the templates.

Let $h_\pm$ be (4) at $\varphi=0$ divided by $A_i$ on the sampled domain, with field $i$ fixed. Their complex inner product is zero because the time integral of $e^{2i\omega t}$ vanishes over either sampling interval. With the real inner product $\mathrm{Re}\int\bar h s$, the four functions $h_+,ih_+,h_-,ih_-$ are orthonormal. Project the record onto these four functions and add independent real Gaussian errors of variance $\sigma_{\rm n}^2$ in the four coordinates. This is **one vector observation**, with operator norm one before whitening, so it consumes cumulative squared gain $G=1/\sigma_{\rm n}^2$ by Bessel's inequality. There is no factor of four. To read both fields separately one can use the direct sum of their projections with the same bound in the direct-sum input norm.

Choose the sign whose two whitened coordinates have the larger sum of squares. The true pair has a mean vector of length $\mu=A_i/\sigma_{\rm n}$ at unknown angle $\varphi$ and independent unit normal noise. The other pair has zero mean and independent unit normal noise. The squared norm of the latter exceeds $r^2$ with probability $\exp(-r^2/2)$ by radial integration. Averaging at the random radius of the true pair gives

$$
 P_{\rm error}=\mathbb E e^{-|Z+m|^2/2}
 =\tfrac12 e^{-\mu^2/4},\qquad Z\sim N(0,I_2),\quad |m|=\mu .
$$

The last identity follows by completing the square in the two-dimensional Gaussian integral. The result is independent of the sign, unknown phase and velocity. For any desired single-field error $\epsilon\in(0,1/2)$ one finite fixed gain $G\ge4\log(1/(2\epsilon))/A_i^2$ suffices for the entire open cone. Reducing individual targets to half the desired joint error suffices for a joint guarantee by the union bound.

### 6 · What the criterion asks of an observer

The experiment assumes a common internal orientation convention, a calibrated timing and spatial template, access to the prepared state and the ability to retain and combine quadrature readings. An unknown constant phase cancels. An unknown reflection interchanging the two signs does not. The observer need not know the bit or its initial phase. Calibration of the velocity, shape and frequency still matters.

The [steady bound](Steady.md) and the construction above give a conditional distinction. In the two-field mixed theory a fixed charge, finite gain and fixed number of turns can support **independent** noisy sign readings of both sectors throughout a common cone. If the cones differ, near some exposed patch at least one such reading becomes uninformative under the stated steady-state and access assumptions. Finite memory alone does not entail (1) or the requirement that both sectors can serve as separate witnesses.

A noiseless comparison, diverging sensor gain, an increasing number of turns, active probes drawing energy from another field and side information about the sign can all change the test. The finite gain refers to signal sensitivity relative to noise. It does not by itself bound the energy of manufacturing a detector, its clock stability, its spatial resolution or the time required to process the outputs. No autonomous observation apparatus or universal quantum limit is derived here.
