[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Interval.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The best error exponent inside an observation window

[Guide](README.md) · [Local overlap](LocalTest.md) · [Finite reader](Pass.md) · [Calculation](../../collection/Chronological/interval.py) · [Output](../../collection/Chronological/interval.txt)

**Question.** How well can *any* instrument distinguish two opposite light pulses if it can use everything inside an interval and nothing outside? The overlap of the resulting outcome laws was optimized in [LocalTest](LocalTest.md). Overlap and decision error differ. Here we determine the exact leading exponential rate of the optimal error and give finite bounds within a polynomial factor. This part grants arbitrary effects of the interval algebra. It omits the apparatus budget.

## 1. A distance set by both boundaries

Use the same input current $C(x)$ in the interval $J=(a,b)$, in units where $x=u/L$. Define
$$
 z(x)=\log\frac{x-a}{b-x},\qquad
 W(x)=\frac{(x-a)(b-x)}{b-a},\qquad
 F(z)=W(x)C(x).
$$
Here $dx=W dz$, so $F dz=C dx$. The difference $z(x)-z(y)$ is a log cross-ratio. Its absolute value is the Hilbert distance on an interval in the convention without the factor $1/2$. It is invariant under increasing fractional linear coordinate changes when the two endpoints transform as well. In particular, equal coordinate steps in $x$ become longer near either edge. The interval is one-dimensional, so this does not imply negative spatial curvature of our universe.

Define $M_\lambda$ for $\lambda>0$ by either equivalent expression,

```math
 M_\lambda =
 \frac{1}{\pi\hbar}\int_0^\infty
      |\tilde F(k)|^2\frac{\tanh(\pi k/\lambda)}k\,dk
 =\frac{1}{\pi\hbar}\iint_{J^2} C(x) C(y)
      \log\coth\frac{\lambda|z(x)-z(y)|}{4}\,dx\,dy .
```

We use $\tilde F(k)=\int F(z)e^{ikz}dz$. The kernel at $\lambda=1$ expands as $2\sum_{n\ge0}e^{-(n+1/2)|z|}/(2n+1)$. Its transform is $2\sum_{n\ge0}((n+1/2)^2+k^2)^{-1}=\pi\tanh(\pi k)/k$. The sum follows by logarithmic differentiation of the product for $\cosh(\pi k)$, or by the elementary Green function of $-\partial_x^2+k^2$ on a circle of length $2\pi$ with antiperiodic boundary. Dilation gives the other kernels. For $C\in L^2(J)$ both representations pass by continuity because $`\|F\|_2^2=\int W C^2dx`$.

Here $M_1=N_J$ from [the overlap theorem](LocalTest.md). The best single linear quadrature gives success $\Phi(2\sqrt{M_1})$. For a signal amplified by a factor $t>0$, let $\epsilon_J(t)$ be the smallest equal-prior error among all interval effects. Put
$$
 E=4M_2,\qquad K=\frac{8\pi}{\hbar}\int_J W C^2dx .
$$
Then
$$
 \boxed{\quad\frac{e^{-t^2 E}}4\sqrt{\frac{2\pi}{\pi^2+8t^2 E}}
 \ \le\ \epsilon_J(t)\ \le\ \frac{e^{-t^2 E}}2 .\quad} \tag{1}
$$
In particular $-\log\epsilon_J(t)/t^2\to E$. This is a strong-signal limit for fixed acquisition interval and shape, with unrestricted processing. It also applies to the restriction of an open write with the return pulse outside the interval.

The inequalities $2M_1\le E\le4M_1$ and $E\le K/4$ follow pointwise from the hyperbolic tangent. The optimal Gaussian threshold has rate $2M_1$. Thus the possible improvement of an unrestricted local measurement depends on the signal spectrum in $z$. Slow variation in $z$ gives little gain. At high $z$ frequencies the exponent ratio approaches two. The relevant frequency is conjugate to the log cross-ratio coordinate.

## 2. Relative modular spectrum for a closed interior pulse

We spell out the mathematical inputs. Use the Fock vacuum of the chiral current, the interval von Neumann algebra and the Weyl normalization in [Local](../Finite-Memory/Local.md). The vacuum is cyclic and separating. The modular group on test functions translates $h(z)$ to $h(z+2\pi s)$ at parameter $s$ by [Garbarz and Palau, equations 37 and 41](https://arxiv.org/pdf/2209.00035#page=9). This geometric action is a substantive assumption about the quantum field. The log coordinate has not been imposed as a physical metric.

Take $C$ smooth, supported strictly inside $J$, with zero total mass. By a common displacement compare the vacuum with the shift $2t C$. The implementing Weyl unitary $U$ is supported inside $J$ since the primitive vanishes outside. For the relative modular operator of this vector state against the vacuum,

```math
 \Delta_{\nu|\Omega}=U\Delta_\Omega U^* .
```

Indeed on the Tomita core $A\Omega$ the antilinear relative map sends $A\Omega$ to $`A^*U\Omega`$, which is $`S_\Omega U^* A\Omega`$. Choosing a different representative by a commutant unitary leaves the squared absolute value unchanged. Write $\Delta=\Delta_{\nu|\Omega}$ and let $X=-\log\Delta$ have spectral law under the vacuum. Then

```math
 \mathbb E e^{-is X}=\langle U^*\Omega,\Delta_\Omega^{is}U^*\Omega\rangle.
```

The right side is the overlap of a coherent vector and its modular translate. It has an elementary frequency decomposition.

In the $z$ coordinate the vacuum two-point distribution is $-\hbar/[16\pi\sinh^2((z-z'-i0)/2)]$. This follows by substituting $x(z)$ in $-\hbar/[4\pi(x-y-i0)^2]$ with both Jacobian factors. Its positive and negative frequency weights for $k>0$ are $\hbar k(1+n_k)/(4\pi)$ and $\hbar k n_k/(4\pi)$ with $n_k=(e^{2\pi k}-1)^{-1}$. To check, expand $n_k$ geometrically and integrate $k e^{-ak}$ term by term with a regulator. The sum of the second-order poles at $2\pi i\mathbb Z$ equals $1/(4\sinh^2(z/2))$, obtained by differentiating the partial fractions for $\coth$. Equivalently the weight ratio is fixed by modular thermal balance and the difference by the current commutator.

For the shift $2tC$ the modulus of the Fourier transformed Weyl exponent smear is $4t|\tilde F(k)|/(\hbar k)$ since one integrates the current once. A coherent vector of one-particle amplitude $v$ has overlap $`\exp(\langle v,Vv\rangle-\|v\|^2)`$ with its image under a one-particle unitary $V$ lifted to Fock space. This follows by summing the exponential vector series. Translation gives phases $e^{\mp2\pi iks}$. Thus $X$ has the law of independent Poisson sums of jumps $+2\pi k$ and $-2\pi k$ with intensity measures
$$
 d\nu_+= (1+n_k) dB,\qquad d\nu_-=n_k dB,\qquad
 dB=\frac{4t^2}{\pi\hbar}|\tilde F(k)|^2\frac{dk}{k}.
$$
Both are finite for the closed smooth pulse since $\tilde F(0)=0$. The sign convention is also fixed by $\mathbb E e^{-X}=1$. As a normalization check $\mathbb E X=t^2 K$ by Parseval.

## 3. From the spectrum to the best decision

At half tilt, the Poisson moment formula gives

```math
 Z=\mathbb E e^{-X/2}
 =\exp[-\int \tanh(\pi k/2)\,dB]=e^{-t^2 E}.
```

Under the probability tilt $e^{-X/2}/Z$, the two jump intensities coincide, each $dB/(2\sinh(\pi k))$. The tilted characteristic function is real and positive,

```math
 \varphi(s)=\exp\left[\int\frac{\cos(2\pi k s)-1}{\sinh(\pi k)}\,dB\right]
 \ge e^{-V s^2/2},
 \qquad V=\int\frac{(2\pi k)^2}{\sinh(\pi k)}dB\le8t^2E.
```

The last estimate uses $\sinh x\tanh(x/2)=2\sinh^2(x/2)\ge x^2/2$.

[Jakšić, Ogata, Pillet and Seiringer, Theorem 6.1](https://arxiv.org/pdf/1109.3804#page=36) bounds the sum of optimal errors from below by $\mathbb E[1/(1+e^X)]$ and from above by $Z$. Divide by two for equal priors. The lower bound becomes $Z/4$ times the tilted expectation of $\mathrm{sech}(X/2)$. The Fourier identity
$$
 \mathrm{sech}(x/2)=\int_{\mathbb R}\mathrm{sech}(\pi s)e^{isx}ds
$$
follows by substituting $v=e^{2\pi s}$ and integrating $v^{z-1}/(1+v)$ at $z=1/2+ix/(2\pi)$. Since $\cosh a\le e^{a^2/2}$, this expectation is at least $\int e^{-(\pi^2+V)s^2/2}ds$. That proves (1). It also bounds the finite-amplitude correction to the leading exponent by a logarithm.

## 4. Removing the zero-integral condition

The data of a local experiment need not close inside the viewing window. Smooth compact functions of $z$ with zero integral are dense in $L^2(dz)$. First truncate and smooth, then subtract a wide smooth unit-mass bump multiplied by the unwanted integral, taking its width large enough that its squared norm is negligible. Pull back each approximation $F_n$ as $C_n=F_n/W$ to get closed smooth pulses with interior support. The individual preparations may cost arbitrarily large energy.

For the fixed target amplitude, measurement probabilities of the restricted coherent inputs converge uniformly over all effects. Indeed the [relative-entropy decision bound](LocalTest.md) applied to their difference, which has weighted squared norm $`t^2\|F_n-F\|_2^2`$, bounds every binary divergence by $`2\pi t^2\|F_n-F\|_2^2/\hbar`$. Pinsker's inequality for two probabilities proves uniform convergence. Both candidate states can be represented by full-line closed pulses using exterior compensation. Since $E$ is continuous in $L^2(dz)$, (1) passes to the limit for each $t$. No infinite-energy completion has to be built by the observer.

## 5. A check with a spatially uniform write in the window

For $J=(0,1)$ and $C=1$ take $\hbar=1$. Then $F=1/(4\cosh^2(z/2))$, $\tilde F(k)=\pi k/\sinh(\pi k)$ and $M_1=\pi/8$. In the exponent kernel $M_2$ the logarithm becomes $\log((x+y-2xy)/|x-y|)$. Set $u=2x-1$, $v=2y-1$. Under the uniform measure on $(-1,1)^2$, the mean of $\log|u-v|$ is $\log 2-3/2$ and the mean of $\log(1-uv)$ is $-\sum_{n\ge1}1/[2n(2n+1)^2]=\log2+\pi^2/8-2$, by partial fractions. Hence
$$
 E=\pi/2-2/\pi\simeq0.934177,\qquad 2M_1=\pi/4\simeq0.785398.
$$
The [calculation](../../collection/Chronological/interval.py) compares independent forms. The local supremal error exponent differs from both the best single quadrature and the full-state overlap bound.

The result concerns a single specified quantum field and all effects in a time interval. It does not select that field, imply negative curvature of the physical background or give the circuitry, response time or stress of the optimal test. [Pass](Pass.md) shows why a finite device with restricted gates can have a different scaling even with access to the same interval.
