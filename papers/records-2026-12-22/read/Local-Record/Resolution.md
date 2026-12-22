[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Resolution.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The exact noise at a shrinking boundary

[Guide](README.md) · [Simpler proof and application](Aperture.md) · [Four-dimensional example](Lift.md) · [Checks](../../collection/Local-Record/aperture.py)

How fast can a window close before even a change in the conserved momentum disappears? At the transition the limiting experiment is a classical one with a Gaussian error. The error comes from short wavelengths, even when the initial field state is non-Gaussian. The operational claim is about a pair of fixed states and the best decision on a **single** late region. It is not a simultaneous assertion for repeated measurements of one history.

## 1. Statement

Retain the interval and conventions of [Aperture](Aperture.md). Let the free action for each receiving field after $T>0$ have weight $W(t)^2$, with $W=1$ or $W=\sqrt t$ common to all. Thus $\partial_t(W^2\phi_t)=W^2\phi_{xx}$. Write
$$
 H(t)=\int_T^t\frac{ds}{W(s)^2}
   =t-T\ \text{or}\ \log(t/T),\qquad
 B(t)=W(t)H(t).
$$
The constant spatial coefficient is $Q+H(t)P$ with $P=W^2\phi_{0,t}$. Use the ordinary Schrödinger representation for these finitely many zero pairs and the free oscillator representation at $T$ for the nonconstant modes of $y=W\phi$ with conjugate $y_t$. The $W'$ boundary change is included. The states are fixed and normal and $\mu_\pm$ are the joint laws of $P$.

Allow an equal-time interval of width $w=w(t)\to0$ at position $`x_*(t)`$, or a local spacetime algebra containing the corresponding Cauchy tests with causal footprint contained within $Cw$ of $`x_*`$ at that time. Constants in the width do not matter. Take $`x_*`$ at the centre or within a fixed multiple of $w$ of it, including an endpoint if appropriate. Put

```math
 N=\lfloor1/w\rfloor,\quad
 D_t^2=\sum_{n=1}^{N}\frac{u_n(x_*)^2}{n},\qquad
 \lambda_t=\frac{\sqrt\pi D_t}{B(t)} .
```

Along any sequence with $\lambda_t\to\lambda\in[0,\infty]$, the best contrast tends to

```math
 \boxed{\displaystyle
 \begin{cases}
 \|\,\mu_+*\mathcal N(0,\lambda^2 I/2)-
        \mu_-*\mathcal N(0,\lambda^2 I/2)\,\|_{\rm TV},&\lambda<\infty,\\
 0,&\lambda=\infty .
 \end{cases}} \tag{2}
```

At zero the Gaussian is a point mass. For a fixed interior point $\pi D_t^2=\log(1/w)+O(1)$, while at a reflecting endpoint the leading coefficient doubles. Indeed $`\pi D_t^2=\sum(1+\cos(2nx_*))/n`$. Summation by parts controls the cosine sum for fixed interior $`x_*`$. Also $D_t\to\infty$ uniformly in the point. For example each odd $n\le N/2$ and its double contribute at least a positive constant times $1/n$ because $\cos^2 z+\cos^2(2z)/2$ has no zero. In particular (2) specifies the transition even for a moving centre. The result at a fixed interior position and $W=1$ is the comparison of $\log(1/w)$ with $(t-T)^2$. With $W=\sqrt t$ replace that square by $t\log^2(t/T)$.

## 2. Isolating a single short-wavelength variable

Here are details justifying the use of a fixed oscillator space at arbitrarily late times. The modes of $y$ obey $y_n''+(n^2+V)y_n=0$ with $V=0$ or $1/(4t^2)$. In the rotating free frame of frequency $n$, the generator on the scaled pair $`(\sqrt n\,y_n,y_n'/\sqrt n)`$ has norm at most $|V|/n$. From any time $s$ to any later time the interaction propagator differs from the identity by at most $\exp(\int_s^\infty |V|/n)-1=O(1/(ns))$ for $s\ge T$ in the nontrivial case. Thus at $t$ one can use freely rotated nonconstant pairs in a fixed outgoing state with error tending to zero in trace norm for **any** fixed normal initial state. To see this, each finite matrix has a symplectic limit. The negative-frequency coefficients have square-summable tails uniformly. Choose the phase of each one-oscillator implementer for positive vacuum overlap. This overlap is $(1+|\beta|^2)^{-1/4}$ from the normalized squeezed vacuum, whose coefficients follow from the transformed annihilation equation. The product of the tail overlaps tends uniformly to one. On finite occupation vectors convergence and convergence of adjoints follow from finite-mode continuity and that tail estimate. Density gives strong convergence of the product unitaries and adjoints, and finite-rank approximation gives trace-norm convergence of states. The zero modes have their exact evolution and can stay entangled with these other modes. Their momentum law is unchanged.

We work in this outgoing representation, removing the ordinary free phase by using

```math
 q_n(t)=\sqrt n\,y_n(t),\quad p_n(t)=y_n'(t)/\sqrt n
```

as freely rotated unit oscillator pairs on the original nonconstant modes at time $t$. Here and below a rotation on each such pair is implicit. The time dependence only changes the oscillator basis used in the proof. Define one unit oscillator per field by using the same real coefficients for $q_n(t)$ and $p_n(t)$,

```math
 c_n=\frac{u_n(x_*)}{\sqrt n D_t}\quad(1\le n\le N),\qquad c_n=0\quad(n>N).
```

Each fixed coefficient tends to zero, including after free rotation. The collective single-particle vector has norm one and escapes weakly to zero.

Adjoin a unit oscillator in its vacuum for each field, with coordinates $`(Q_*,P_*)`$. Swap it with this collective mode by the unitary permuting the two oscillator factors. The swap is asymptotically invisible on the given states tensored with these vacua. Indeed on a state with finitely many quanta in fixed modes, the probability of any particle in the collective mode tends to zero by the bound from its number expectation. The swap fixes the joint vacuum in the two affected factors. Approximate general normal states in trace norm. Consequently the weak limits of the **swapped effects** can be tested in the original outgoing states times these extra vacua. This is a device for proving a bound. The observer is never given a separate copy of the short-wavelength oscillator.

## 3. What all available effects commute with in the limit

We show that if $\lambda<\infty$, every subsequential weak limit of swapped effects is a bounded function of

```math
 L=P+\lambda Q_* .
```

For $\lambda=\infty$ the corresponding variable is just $`Q_*`$. The proof is by constructing commuting Weyl displacements. Work per field. Consider any displacement of the initial zero variables $(\delta Q,\delta P)$, finitely many ordinary modes, and auxiliary variables $`(\delta Q_*,\delta P_*)`$ with

```math
 \delta P+\lambda\delta Q_*=0
 \quad\text{or, at infinity,}\quad \delta Q_*=0 .
```

Before the swap this means the auxiliary displacement is implemented on the collective mode. The fixed finite nonconstant displacement can be applied directly to the ordinary modes before swapping, since its projection on the swapped mode tends to zero. The auxiliary position displacement contributes $`\delta Q_* D_t`$ to $`y(x_*)`$ and the auxiliary momentum displacement contributes to $y_t$ only.

Make a vanishing adjustment to the displacement so the **total** $y$ shift is exactly zero at $`x_*`$. With $a_t$ the bounded finite-mode value there, the central value is

```math
 W(\delta Q+H\delta P)/\sqrt\pi+\delta Q_*D_t+a_t .
```

For finite $\lambda$, set $`\delta P_t=-\lambda_t\delta Q_*-\delta Q/H-\sqrt\pi a_t/B`$, which tends to the desired $\delta P$. At infinity keep $\delta P$ and solve for $`\delta Q_{*,t}`$, which tends to zero. The unscaled zero-mode contribution to $y_t$ is $[W'(\delta Q+H\delta P_t)+\delta P_t/W]/\sqrt\pi$, bounded in both cases. All these displacements have bounded parameters.

Let $U,V$ be the resulting field and velocity shifts of $y$ at time $t$. The finite-frequency components have bounded derivatives. On a distance $O(w)$ from $`x_*`$ the collective position profile has derivative bounded by $C N/D_t$ since it is the sum of $`u_n(x_*)u_n(x)/(nD_t)`$. Its velocity profile from shifting $`P_*`$ is a sum with denominator $D_t$ and has the same bound in magnitude. Therefore
$$
 |U|=O(w+1/D_t),\quad |U_x|+|V|=O(1+N/D_t)
$$
there. Choose a cutoff supported on a slightly larger interval of length $O(w)$ equal to one on the footprint with derivative $O(1/w)$. Cut off $U,V$ and balance each integral to zero with a bump on a disjoint adjacent interval of comparable length. The balancing bumps can point inwards at an endpoint. Call the corrections $U_c,V_c$ and put $e=w+1/D_t$. They satisfy

```math
 \|U_c\|_2=O(e\sqrt w),\quad
 \|\partial_xU_c\|_2+\|V_c\|_2=O(e/\sqrt w),\qquad
 \left\|\int_0^x V_c(z)\,dz\right\|_2=O(e\sqrt w).
```

The primitive estimate uses the zero integral and the short support of both lobes. By Cauchy–Schwarz and cosine Parseval,

```math
 \sum n |(U_c)_n|^2 \le \|U_c\|_2\|\partial_x U_c\|_2,\qquad
 \sum |(V_c)_n|^2/n\le\|V_c\|_2\left\|\int_0^x V_c\right\|_2.
```

Both are $O(e^2)$. There is no uniform correction to amplify under backward evolution. Subtract these small displacements. The resulting Cauchy shifts vanish on the footprint and their Weyl operators commute exactly with all the local effects. This uses only the causal Cauchy algebra at that time. The scattering approximation was applied to the states, not to propagation outside the footprint. After swapping back the commuting Weyl operators tend strongly with their adjoints to the chosen fixed displacement.

Pass to bounded weak limits as in [Aperture §2](Aperture.md). Commuting with the ordinary finite modes removes the entire nonconstant oscillator factor. For finite $\lambda$ take the joint representation in $p=P$ and $`z=Q_*`$. All phase multiplications are allowed by the displacement condition, so the effect is multiplication by a function of $(p,z)$. Translations along $(-\lambda v,v)$ leave it invariant for every $v$, making it a function of $p+\lambda z$. At infinity unrestricted shifts in the physical zero pair leave a function of $z$ alone. The vacuum distribution of $z$ has variance $1/2$ per component independently of the original state. This proves the upper bounds in (2).

## 4. Achievability and examples

Use the field average of [Aperture §3](Aperture.md) with normalization $\sqrt\pi/H$ on $\phi$, equivalently $\sqrt\pi/B$ on $y$. Its nonconstant part differs from the indicated collective position times $\lambda_t$ by a test of squared norm $O(B^{-2})$. In fact

```math
 \sum_{n\le N}\frac{|(f_t)_n-u_n(x_*)|^2}{n}
  +\sum_{n>N}\frac{|(f_t)_n|^2}{n}=O(1).
```

For the first term use the spatial derivative bound $C n w$ on the difference. For the tail use integration by parts as in Aperture. For finite $\lambda$ the swapped Weyl tests thus converge strongly to those of $`P+\lambda Q_*`$. The vanishing term $Q/H$ in the zero pair has no effect on this conclusion. Weak convergence of outcome laws and continuous decision tests give the reverse bound. At infinity the upper bound already gives the answer.

For derivative-only access, the obstruction of Aperture extends to $W=\sqrt t$. To commute with local derivatives, the position correction need only leave a locally constant shift of $\phi$ with zero velocity. For each finite original displacement use the cutoff method of §3 on $`U-U(x_*)`$ and $`V-(W'/W)U(x_*)`$ without swapping. These two functions have bounded first derivative of the first and bounded values of the second, since $\delta P/W$ is bounded. Subtract corrections balanced to zero integral. Their norm tends to zero. Every limit commutes with every original displacement. For either $W$ and any shrinking footprint, the limiting derivative-only contrast is zero. This covers a fixed range of local derivatives of the actual field, not differentiation after adding a position-sensitive coupling.

**Example with a known answer.** For momenta with distributions $\mathcal N(\pm 1,1/2)$, equal priors and fixed interior centre the limiting success is
$$
 \Phi_{\rm N}\left(\frac{\sqrt2}{\sqrt{1+c}}\right),\qquad
 c=\lim\frac{\log(1/w)}{B^2}.
$$
Here $\Phi_{\rm N}$ is the standard normal distribution function. At an endpoint replace $c$ by $2c$. At $c=0$ success is about 92.14%. At $c=1$ the interior prediction is about 84.13%. At $c=\infty$ it is 50%. The exact logarithmic rule is for these one-dimensional mode weights and the stated representation. It is not inferred from spatial curvature. The [numerical checks](../../collection/Local-Record/aperture.py) compare the coefficient of the logarithm with direct finite-window sums. They also test low and high frequencies independently of the limiting proof.

**Finite cost of access is separate.** These are suprema over local measurement effects. For a Gaussian resolution of variance $v$ on $\sqrt\pi\phi(f_t)/H$, the momentum kick of the usual unitary pointer of momentum variance $1/(4v)$ increases the instantaneous expected free field energy by $\pi\int f_t^2/(8v B^2)$. This follows by translating the conjugate momentum and using its kinetic weight $W^{-2}$. It can diverge at fixed accuracy as $w$ shrinks. The bound on distinguishability does not grant a free apparatus, nor is this particular cost a lower bound for every instrument.

## 5. Relation to the gravitating clock

After both gates of [Lift](Lift.md) the free scalar weight is $W^2=t$. For the classical symmetric solution, the spatial integral of each field's final weighted energy stays bounded by the estimates for the free means and decaying nonconstant modes in that paper. The constraints imply at most linear growth of $\sup_x\sigma$ after the gates. In particular any shrinking laboratory interval with $\log(1/w)=O(t)$ is subcritical. A calibrated position read then resolves exactly the final momentum distribution in the asymptotic sense of (2). Classical output slopes in $\log t$ are proportional to those momenta. This explains **which** quantity a successful nonlinear quantum writer would have to change. The four-field nonlinear dynamics has not been quantized here, and the classical inequalities on those slopes do not imply quantum separation of the two distributions.

An indefinitely operating internal observer requires more. If the origin of a free field is operationally unavailable, the derivative result applies, and one cannot replace it by an absolute reading. A comparison accumulated from an earlier clock mark, as in Lift, has access to an earlier event. The late single-region theorem does not exclude such a comparison or an ongoing interaction that records the result before the aperture shrinks.

## Related work and boundary of the claim

For the time-dependent canonical field and established unitarity questions see [Corichi, Cortez and Mena Marugán](https://arxiv.org/abs/gr-qc/0603006). The influence of uniform modes on detectors in cavities has been studied by [Martín-Martínez and Louko](https://arxiv.org/abs/1404.5621). In particular, spatial differentiation removes a constant spatial component exactly, while time differentiation can retain dependence on its momentum at finite resolution, as discussed by [Martín-Martínez, Membrere and Teixidó-Bonfill](https://arxiv.org/abs/2611.00309). Our derivative-only assertion concerns a shrinking **whole spacetime footprint** at late times. It does not assert absence of the uniform momentum in a fixed-duration velocity measurement. Equation (2) is a proposed mathematical result for review. We have not established priority or experimental validation.
