# The clock rate is a momentum. What happens to the size of space?

**Daniel John Murray · The Bounded Observer · R236 · Reduced quantization audit**

[Guide](README.md) · [Calculation](reduction.py) · [Results](reduction.txt)

Fixing the area of two directions as time still leaves a physical degree of freedom on a compact torus. The longitudinal size and the slope of the area clock are conjugate. A sharp clock slope permits a conditional matter evolution and an expansion *increment*. It cannot specify an absolute quantum size. We give a normalizable replacement, an information bound on its spread and a failure of the ordinary mean volume for one natural measurement.

## 1 · Keep the lapse until after variation

Use $8\pi G=c=1$, signature $+---$, periods $1,1,2\pi$ for $x,y,z$ and coordinate volume $V=2\pi$. For now take

$$
 ds^2=e^{2\sigma(\lambda)}(\ell^2d\lambda^2-dz^2)-T(\lambda)(dx^2+dy^2).
$$

The proper lapse is $e^\sigma\ell$. A scalar doublet $q(\lambda)(\cos Nz,\sin Nz)$ has spatially constant squared amplitude. Its time and space derivatives are orthogonal in field space, so the momentum flux vanishes. Use a comoving conserved carrier with density $n=e^{-\sigma}/T$ and energy per proper volume $n^2 e$, $e=e_0+\kappa q^2/2$, $e_0>0$, $\kappa\ge0$. The two constants may label conserved internal actions. Additional independent doublets contribute additively. The comoving label equation is consistent here because $e$ is homogeneous and the carrier enthalpy one-form $2en U^\flat$ is proportional to a function of time times $d\lambda$. This would need a fresh check for a single standing real mode.

Dropping the gravitational time boundary term, the Lagrangian per coordinate volume in a fixed action sector is

$$
 L=-\frac{\dot T\dot\sigma+\dot T^2/(4T)}{\ell}
       +\frac{T\dot q^2}{2\ell}
       -\ell\left(\frac{TN^2q^2}2+\frac eT\right).
$$

Indeed the two transverse expansion rates are $\dot T/(2T e^\sigma\ell)$ and the longitudinal one is $\dot\sigma/(e^\sigma\ell)$. The gravitational kinetic term is minus the sum of their three pair products times lapse and volume density. An angle conjugate to a retained carrier action contributes its canonical one-form.

Denote momenta per coordinate volume by $\pi$. Define $b=-\pi_\sigma=\dot T/\ell$, $\pi_T=-(\dot\sigma+\dot T/(2T))/\ell$, $\pi_q=T\dot q/\ell$. The lapse imposes

$$
 C=b\pi_T+\frac{b^2}{4T}+h(T)=0,\qquad
 h(T)=\frac{\pi_q^2}{2T}+\frac{TN^2q^2}2+\frac eT.
$$

The cyclic coordinate $\sigma$ makes $b$ conserved. Choose the expanding branch $b>0$. With $t=T$ the conformal lapse becomes $\ell=1/b$, and the reduced Hamiltonian per coordinate volume is

$$
 H_b(t)=-\pi_T=\frac b{4t}+\frac{h(t)}b .
$$

Consequently

$$
 q''+q'/t+(N^2+\kappa/t^2)q/b^2=0,\qquad
 \sigma'=-\partial_b H_b=-1/(4t)+h(t)/b^2.
$$

In the partial derivative hold canonical matter data fixed. The positive sign of $b/(4t)$ gives $\sigma'=-1/(4t)$ in the empty limit. Using $\sigma+\tfrac12\log t$ as coordinate instead changes that Hamiltonian term to $-b/(4t)$. Returning to $\sigma$ must undo the shift. Once the torus periods and unit of area have been fixed, setting both $\ell=1$ and $T=t$ selects $b=1$ physically. A time relabelling alone cannot impose both.

For the circular hyperbolic model replace a linear spatial term by $`t N^2 \sinh^2(\sqrt2\,q)/4`$ for the normalized radial variable $q$. All the zero-mode formulas below require only that $h$ be independent of $b,\sigma$. Quantizing a signed radial amplitude after restricting the angular field to a prescribed winding is a choice of reduced model. It bypasses the measure and angular sectors of an unreduced sigma model. Canonical torus reductions have a long history, e.g. [Corichi, Cortez and Mena Marugán](https://arxiv.org/abs/gr-qc/0603006). Here only finitely many matter and shape amplitudes are retained.

## 2 · Quantize the remaining pair

Set $\varepsilon=\hbar/V$. Use $L^2(\mathbb R_+,db;\mathcal H_{\rm int})$ with matter momentum $-i\varepsilon\partial_q$ and any included finite detector sectors. Evolution is

$$
 i\varepsilon\partial_t\Psi_b=H_b(t)\Psi_b,\qquad
 \Psi_b(t)=U_b(t,1)\Psi_b(1).
$$

This is a reduced inner product. In the constraint ordering $b(-i\varepsilon\partial_T)+b^2/(4T)+h(T)$, division by $b$ gives exactly the same equation. A current normalization weighted by $b$ is related to this representation by multiplication by $\sqrt b$, which must also transform derivative operators. This agreement does not settle other orderings or any omitted constraints of the full theory.

There is a simple sign check. In this representation $\sigma=-i\varepsilon\partial_b$ on compactly supported smooth vectors, so $[\sigma,b]=-i\varepsilon$. On $b>0$ the derivative has unequal deficiency indices, since precisely one of the two exponential deficiency solutions is square integrable at infinity. It has no self-adjoint extension there. Two precise ways to state results are available.

1. Use $D=(b\sigma+\sigma b)/2=-i\varepsilon(b\partial_b+1/2)$. The map $\Psi(b)\mapsto e^{u/2}\Psi(e^u)$ with $u=\log b$ turns it into the self-adjoint momentum on the whole line. $D$ represents $b\sigma$.
2. For a measurement of log size, extend the wavefunction by zero to negative $b$, Fourier transform with kernel $e^{-isb/\varepsilon}/\sqrt{2\pi\varepsilon}$ and use the squared norm as the outcome density for $s$. This is a normalized positive operator-valued measure, or POVM, the compression of a full-line spectral measurement. See [Egusquiza and Muga](https://arxiv.org/abs/quant-ph/9905023) for the related half-line construction. On the zero-boundary Sobolev domain its first moment and second-moment quadratic form are those of the derivative and its norm squared.

Neither construction uses a normalizable state supported at a single $b$. In a fixed fibre define $U_b(t)=U_b(t,1)$ and the log-size response

```math
 S_b(t)=-i\varepsilon U_b(t)^\dagger\partial_b U_b(t)
 =-\frac{\log t}{4}+\frac1{b^2}\int_1^t U_b(s)^\dagger h(s)U_b(s)\,ds .
```

This follows by differentiating the Schrödinger equation. Thus $D_H(t)=D+bS_b(t)$ on the common test domain. For log size the corresponding first-moment identity is $\sigma_H(t)=\sigma+S_b(t)$. The response is an operator on internal states. For linear modes it is a real symmetric quadratic and scalar with the usual self-adjoint realization. The expression alone is neither an absolute initial size nor the random difference of two invasive measurements.

### Domain of the evolution

On compact intervals $1\le t\le2$, $`0<b_-\le b\le b_+`$, the oscillator and hyperbolic Hamiltonians have common positive closed form domain, consisting of states with one square-integrable derivative in each amplitude and finite potential form. The coefficients are smooth and uniformly comparable there. The smooth-form propagator theorem gives unitary evolution preserving operator domains, see [Kisyński's theorem as stated in Theorem 3.10](https://arxiv.org/pdf/2112.11063#page=13). For fixed $s$, the operator domain is independent of $b$ since $H_b(s)$ is an affine rescaling of $h(s)$. Duhamel's formula for two nearby $b$ values has difference quotient of the Hamiltonians $1/(4s)-h(s)/(b(b+\delta))$. Applied to a strong solution at $b$, this gives the displayed derivative by strong continuity and dominated convergence. The same formula without dividing by $\delta$ gives strong continuity first on domain vectors and then by density. The formulas for packets below assume finite integrals of these derivatives.

For clarity, a compactly supported packet with a smooth rapidly decreasing internal vector in the common operator domain, for example a Gaussian, meets this last condition for the stated potentials. Write $h(s)=-a(s)\Delta+W_s$. On test vectors

```math
 \|h\phi\|^2=a^2\|\Delta\phi\|^2+\|W_s\phi\|^2+
 2a\int W_s|\nabla\phi|^2-a\int(\Delta W_s)|\phi|^2 .
```

Since $|\Delta W_s|\le C(1+W_s)$, the last term can absorb at most half the potential norm squared plus a constant times $`\|\phi\|^2`$. This gives a common graph norm and $`\|(h(s')-h(s))\phi\|\le C|s'-s|(\|h(s)\phi\|+\|\phi\|)`$. Smooth cutoffs and local elliptic regularity extend this estimate to the operator domain. Frozen-time unitary steps preserve the current graph norm. Multiplying the successive bounds $1+C|\Delta s|$ therefore bounds the graph norm uniformly in $b$ on the interval. The steps converge strongly by comparison with the strong solution, integrating their Hamiltonian difference along that solution. Weak lower semicontinuity carries the bound to the exact evolution. This domain argument alone gives no uniform high-frequency approximation.

## 3 · A finite slope packet and its geometry

Take $\Psi_b(1)=f(b)e^{is_0 b/\varepsilon}\phi$ with $f$ real, normalized, compactly supported away from zero and of Sobolev class $H^1$. The internal unit vector $\phi$ is independent of $b$. Let $E_f$ denote averaging with $f^2db$ and let angular brackets refer to $\phi$. Then for every real target $`s_*`$,

```math
 \begin{aligned}
 E[(s-s_*)^2]_t
 &=\varepsilon^2\int |f'|^2 db+
 E_f\langle (s_0+S_b-s_*)^2\rangle,\\
 \langle (D_H(t)-b_0 s_*)^2\rangle_{\rm packet}
 &=\varepsilon^2\int |bf'+f/2|^2db+
 E_f\langle (b(s_0+S_b)-b_0s_*)^2\rangle.
 \end{aligned}
```

The first line uses the log-size POVM. In both lines the cross term vanishes because the expectation of $S_b$ is real. Squares of unbounded operators here mean squared norms on the stated domains. The first result contains both a spread of conditional *means* and the true conditional operator variance. Replacing the stress by its expectation would remove the latter.

One explicit packet takes $f=w^{-1/2}\cos(\pi(b-b_0)/(2w))$ on $`|b-b_0|\le w<b_0`$, zero elsewhere. Then

$$
 (\Delta b)^2=w^2(1/3-2/\pi^2),\qquad
 \int|f'|^2=\frac{\pi^2}{4w^2},\qquad
 \int|bf'+f/2|^2=\frac{\pi^2 b_0^2}{4w^2}+\frac{\pi^2}{12}+\frac14 .
$$

For a separate illustration, narrower in momentum than the $w=N^{-1}$ packet used in [Record](Record.md), take $b_0=1$, $\varepsilon=N^{-2}$ and $w=N^{-3/2}$. The initial log-size standard deviation is $\pi/(2\sqrt N)$. Taking $w\to0$ at fixed $\varepsilon$ would instead destroy localization. In the joint scaling, conditional root mean square log-increment errors $O(N^{-1/2})$ uniform over the packet suffice to retain $O(N^{-1/2})$ log-size and affine errors for bounded target sizes. This is a transfer criterion. It requires a separate control of the mode evolution and the detector.

**An exact scalar check.** In the homogeneous carrier sector with no wave coordinates, $h=e_0/t$ and $S_b=(e_0/b^2-1/4)\log t$. For $`s_*=s_0+(e_0/b_0^2-1/4)\log t`$ the conditional error is bounded by $2e_0(\log t)w/(b_0-w)^3$. For another solvable packet take $f(b)\propto b^m e^{-ab}$ with $m\ge2$, $a=(2m+1)/2$. Then $E_f b=1$, $E_f b^{-j}=(2a)^j(2m-j)!/(2m)!$ for $0\le j\le2m$, and

```math
 \mathrm{Var}_t(s)=
 \frac{\varepsilon^2 a^2}{2m-1}
 + (e_0\log t)^2\mathrm{Var}_f(b^{-2}).
```

## 4 · Information in a record has a geometrical cost

A probe of the internal state $\phi_b=U_b(t)\phi$ with outcomes $j$ has probabilities $p_j(b)=\langle\phi_b,E_j\phi_b\rangle$ for fixed positive effects summing to identity. Let $F_b=\sum_{p_j>0} (p_j')^2/p_j$. After removing the phase component, $\partial_b\phi_b$ has norm $\Delta_\phi S_b/\varepsilon$. Applying Cauchy–Schwarz to each effect and summing gives $F_b\le4(\Delta_\phi S_b)^2/\varepsilon^2$. Thus

```math
 \boxed{\displaystyle
 \mathrm{Var}_t(s)\ \ge\
 \frac{\varepsilon^2}{4(\Delta b)^2}+\frac{\varepsilon^2}4 E_f F_b .}
```

The first term uses $2\int(b-E_f b)ff'=-1$. A register that records the value of $b$ precisely forces extra log-size dispersion. This constrains sensitivity to the **clock slope**. Discriminating other matter labels at fixed slope need not pay this particular term. More generally, a measurement insensitive to $b$ can transfer its fixed-fibre predictions to a packet. If $\Delta_\phi S_b\le M$ on its support, the change of any outcome probability from its value at $b_0$ is at most $M E_f|b-b_0|/\varepsilon$ for the connected cosine packet. This follows by integrating the phase-removed state speed, or using $|p'|\le\sqrt{p(1-p) F_b}$ for the binary test. For that packet $E_f|b-b_0|=w(1/2-2/\pi^2)$. For example, if $M=O(N^{-1/2})$ and $\varepsilon=N^{-2}$, choosing $w=N^{-7/4}$ makes both this bound and the initial log-size deviation $O(N^{-1/4})$. At $w=N^{-3/2}$ the bound on outcome changes need not vanish. Direct analysis of the particular readout may then be stronger.

A second limit concerns the instantaneous log rate $R=-1/(4t)+h(t)/b^2$ in the Schrödinger picture. On compact smooth test packets $[\sigma,R]=2i\varepsilon h(t)/b^3$, so

```math
 \Delta_t s\,\Delta_t R\ge\varepsilon\langle h(t)/b^3\rangle_t
 \ge\frac{\varepsilon e_0}{t\,\langle b\rangle_t^3}.
```

The proof uses the imaginary part of the inner product of the two centred vectors and Jensen's inequality. For sector-dependent $e_0$ use a common positive lower bound. This is a spread inequality for two separate readouts. No joint sharp measurement is presumed. The affine form gives $`\Delta_t D\,\Delta_t R\ge\varepsilon\langle h(t)/b^2\rangle_t`$ by the same argument.

## 5 · A severe tail problem with volume

Even excellent control of the log does **not** imply a finite mean proper volume. For the half-line Fourier POVM above, every nonzero state has

$$
 E[\exp(\lambda s)]=\infty\quad\text{for every real nonzero }\lambda.
$$

In particular the mean of the induced volume reading $Vt e^s$ diverges. Here is a short proof. Take any nonzero scalar component of the Fourier transform, called $g(s)$. Its inverse transform is supported on $b\ge0$. If the positive exponential square moment were finite, $G(s)=g(s)/(1+i s/\varepsilon)$ would be integrable and integrable with some positive exponential weight by Cauchy–Schwarz. Its inverse transform still vanishes for $b<0$, since the multiplier is the transform, up to normalization, of $e^{-b}$ on $b\ge0$. The inverse integral with kernel $e^{ibs/\varepsilon}$ is continuous up to the real line and holomorphic in a strip just below it. It vanishes on an open real interval. Schwarz reflection and the identity theorem force it to vanish identically, contradicting the choice of component. A negative exponential gives the strip above the line. A mixed state follows by positive decomposition. For the explicit gamma packet the initial density has a power tail proportional to $(a^2+s^2/\varepsilon^2)^{-m-1}$ when $s_0=0$.

This obstruction belongs to the positive branch and this absolute-size measurement. It is distinct from other volume domain problems, for example [Kamiński's analysis of cosmological volume](https://arxiv.org/abs/1906.07554). It does not predict a physically infinite universe. The log and the affine variable give meaningful concentration tests. An actual bounded measurement can report whether a length falls within a factor $e^\delta$ of a predicted value. For the log measurement, the failure probability is bounded by the first mean square error in section 3 divided by $\delta^2$. Neither this probability nor a regulated mean warrants an unqualified assertion about the expectation of the metric.

The [calculation](reduction.py) checks the constraint and packet moments. For the linear mode let $M$ map $(q,\pi_q)$ from the initial time to $t$, $K$ be the Hessian of $h$ in these coordinates, and $J$ the canonical matrix with $J_{12}=1$. Differentiating $M'=JKM/b$ gives $`M^T J\partial_b M=\int_1^t M(s)^TK(s)M(s)\,ds/b^2`$. This is the quadratic part of the generator identity tested against a separate finite difference of the propagator.

This reduced model leaves the physical choice of measurement, omitted gravitational and matter modes, and the implementation of the clock controls open.
