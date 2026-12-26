# Can charged pairs reveal their threshold through a ladder of resonances?

**Daniel John Murray · The Bounded Observer · R202 · 26 December 2026**

[Guide](README.md) · [Numerical checks](coulomb.py) · [Replay](coulomb.txt)

An attractive electric force can produce infinitely many closely spaced levels below a pair threshold. If the levels are stable and visible as positive spectral lines, each line constrains the threshold. Even when decay spreads them into the surrounding continuum, the way the signal varies between successive levels can still force the same conclusion. The proviso is that the instrument sees a particular dependence on the Coulomb phase. We derive that dependence for a class of coupled responses and show how two individual probes can miss it.

## 1 · The required local measurement

Use a common signal cone and write $P=(E,k)$, $s=E^2-|k|^2>0$ with $E>0$. Work on a connected open momentum patch with pair energy $B(k)>0$, and let $g(k)=B(k)^2-|k|^2$ be positive and $C^1$. The question is whether $g$ must be constant.

As in R201, use the following input for the **total** spectrum of each local Hermitian probe and the real linear combinations we test. Assume a tempered vacuum two-point measure with the polynomial representation in [Gaier and Yngvason, §2, equations 1–3](https://arxiv.org/pdf/math-ph/9910032#page=3). With $E_s(k)=\sqrt{s+|k|^2}$ it takes the form

```math
 d\mu=\frac{M((E_s(k),k),s)}{2E_s(k)}\,d^3k\,d\rho(s),
```

where the shell weights are nonnegative and polynomial in four-momentum for almost every shell of the positive measure $\rho$. We use two consequences. At fixed $s$ the conditional weight is absolutely continuous in $k$. Also, for Lebesgue-almost every positive $s$, the density of the absolutely continuous part per $`dE\,d^3k`$ has a representative analytic in $k$, given by $`\rho'_{\rm ac}(s)M((E_s(k),k),s)`$. No smoothness in $s$ is required. The local-probe, translation, positivity and spectral hypotheses behind the representation are substantive. Selecting only charged final states can invalidate it.

**Stable lines.** Suppose for infinitely many levels the full measure dominates a positive sheet $`a_n(k)\,d^3k\,\delta_{g_n(k)}(ds)`$ with $a_n>0$ almost everywhere, $g_n$ positive and $C^1$, and $g_n\to g$ pointwise. Each $g_n$ is constant. Otherwise some directional derivative is nonzero throughout a small box. At any fixed $s$, the part of the graph in that box has zero spatial volume, by strict monotonicity on each parallel segment. The representation gives the graph zero measure, contradicting domination. The limit $g$ is therefore constant. No spectral gap or isolated lowest line is needed. The argument would already constrain each stable line separately.

The leading attractive Coulomb model has binding energies $-m\alpha^2/(4n^2)$ and contact weights proportional to $n^{-3}$, as in [Melnikov, Vainshtein and Voloshin, equation 3](https://arxiv.org/pdf/1402.5690#page=1). A genuine decay width spoils the positive sheet assumption. For instance [Asai, Jinnouchi and Kobayashi](https://arxiv.org/abs/hep-ex/0308031) measured a nonzero intrinsic decay rate for orthopositronium. Their measurement does not test the threshold argument below.

## 2 · A phase that returns infinitely often

Use units with $\hbar=1$. In the equal-mass nonrelativistic Coulomb problem let the relative energy be $\epsilon<0$, $R=m\alpha^2/4$ and $\nu=\sqrt{R/(-\epsilon)}$. Divide the coincident Green function by $m^2\alpha/(4\pi)$. In [the same calculation, equation 23](https://arxiv.org/pdf/1402.5690#page=4), put the wave number equal to $i m\alpha/(2\nu)$. With subtraction length $r_0$ the resulting real expression off the poles is

$$
 G=-\frac1{2\nu}+\log\nu-\log(m\alpha r_0/2)
          -\sum_{j\ge1}\frac{\nu}{j(\nu-j)}.
$$

The series is $\psi(1-\nu)+\gamma_{\rm E}$ in terms of the digamma function and Euler's constant. The [reflection identity](https://dlmf.nist.gov/5.5#E4) and [large-argument expansion](https://dlmf.nist.gov/5.11#E2) give

$$
 G=h-\pi\cot(\pi\nu)+\frac{1}{12\nu^2}+O(\nu^{-4}),\qquad
 h=-\log(m\alpha r_0/2)-\gamma_{\rm E}.
$$

As $\nu$ runs through each successive unit interval the leading term takes every real value. The distance in energy between neighboring poles shrinks like $2R/n^3$. A fixed shift in $\nu$ changes the positions while leaving the range of the leading term intact.

**Extension being tested.** Assume this local form for the relative dynamics on approaching the unknown pair threshold from below, with a finite real offset $h$ and nonzero coefficient of the cotangent. Permit continuous variation in these coefficients with finite limiting values and a finite real phase shift. At fixed $s$ use a negative detuning going continuously to zero as $E_s(k)$ rises to $B(k)$ from below, for example $\epsilon=E_s(k)-B(k)$. Allow $R$ to vary continuously with positive limit. Then the phase before reduction modulo one tends continuously to infinity. This transfers a feature of the internal Coulomb problem to a moving pair without prescribing $B(k)$. An interacting field theory would have to justify this transfer.

## 3 · A width need not erase the signal

Take $d$ probe amplitudes. Let $T=X-iY$ with $X,Y$ Hermitian and $Y\ge0$, and let $w$ be a nonzero complex column. Assume the total response near the threshold from below is a continuous background plus

$$
 W=(T-G w w^\dagger)^{-1}.
$$

The measured density for a real unit vector $f$ is the imaginary part of the corresponding scalar response in a fixed normalization. This model follows by eliminating a single Coulomb contact amplitude $a$ from $Tu-wa=f$, $a=G w^\dagger u$. It permits mixing and damping in the remaining channels. Require continuous coefficients approaching finite limits at the threshold, with $T$ invertible there. Terms tending to zero along each fixed interior phase are harmless. We use pointwise representatives agreeing with the indicated response on the open regions away from poles, as follows from almost-everywhere agreement with continuous readings there.

Write $A=T^{-1}$, $C=w^\dagger A w$, $`v=\mathrm{Im}\,C`$ and $L=A w w^\dagger A$. Require $v>0$ at the limit. In fact $`\mathrm{Im}\,A=A^\dagger Y A`$, so the test asks for loss along the coupled direction. Likewise $`\mathrm{Im}\,W=W^\dagger YW\ge0`$ for real finite $G$ where $W$ exists. Rank-one inversion gives

$$
 W=A+\frac{L}{z-C},\qquad z=1/G.
$$

Use continuous limiting values at zero and infinity. For the limiting coefficients, the complex number $1/(z-C)$ as $z$ runs through the extended real line traces a circle of center $i/(2v)$ and radius $1/(2v)$. Hence the limiting peak-to-trough variation of the measured density for probe $f$ is

$$
 D_f=\frac{|f^T L f|}{v}.
$$

This is a statement about subsequential limits. Any finite nonzero target $G$ can be obtained in the limit along a sequence of interior phases. The remaining points follow by taking closures. A common continuous background contributes only its limiting value. Even complex interference in $f^T L f$ merely rotates the circle.

**A finite list of real probes suffices.** Take the $d$ coordinate vectors and the two normalized sums and differences $(e_i\pm e_j)/\sqrt2$ per unordered pair. Among these $d^2$ choices one satisfies

```math
 D_f\ \ge\ \frac{\|L\|_F}{\sqrt2\,d\,v}
       \ \ge\ \frac{1}{\sqrt2\,d\,\|T\|_2},
```

where $`\|\cdot\|_F`$ is the Frobenius norm and $`\|\cdot\|_2`$ the operator norm. To see this, put $H=\max_f |f^TLf|$. Each entry of $L+L^T$ has absolute value at most $2H$ by subtracting the two mixed readings as complex amplitudes. For a rank-one matrix $L=ab^T$,

```math
 \|L+L^T\|_F^2=2\|L\|_F^2+2|a^\dagger b|^2.
```

This gives the first bound. The second follows from $`\|L\|_F=\|Aw\|\|A^\dagger w\|`$, $`v\le\|Aw\|\|w\|`$ and $`\|A^\dagger w\|\ge\|w\|/\|T\|_2`$. No access to complex amplitudes is needed to observe the variation. With calibrated $C$ and phase law, three equally spaced points on the image circle already give a projected spread at least $3D_f/4$ by the minimum width of an inscribed equilateral triangle. The phase origin can avoid exceptional points. This bound concerns limiting values. A finite run needs bounds on convergence, calibration and resolution.

For a failure of separate readings take

```math
 A=i\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad w=(1,1)^T.
```

The imaginary part of $A$ is positive definite and $C=i$. Both diagonal variations vanish while both real mixtures have variation $1/2$.

**Consequence for the threshold.** If $g$ were nonconstant, some short spatial segment would have strictly increasing $g$ with nonzero derivative. Choose $s$ inside its range where all the finitely many total densities are analytic in $k$. Approach the crossing on the side $`s<g(k)`$. The varying Coulomb phase forces distinct limiting values for at least one probe, contradicting continuity on this fixed-$`s`$ slice. Thus $g$ is constant wherever the assumptions hold on a connected open patch. The result is

$$
 B(k)=\sqrt{M^2+|k|^2},\qquad M>0.
$$

The argument only needs the response model near the transverse crossings that would arise if $g$ varied. An ordinary threshold can have infinitely rapid oscillations **in $s$** without a contradiction. If $B$ is the actual minimum summed energy of separated constituents, this provides the ordinary joint threshold required by R201's positive-average argument. Identifying the limit with that minimum is an additional step.

## 4 · What can survive shifts, damping and averaging?

A more general sufficient condition uses $q=\exp(2\pi i\nu)$, since $-\cot(\pi\nu)=i(1+q)/(1-q)$. Suppose one limiting probe amplitude is a nonconstant holomorphic function $F(q)$ on the open unit disk with continuous extension to its boundary. A finite limiting complex phase shift $\delta+i\eta$ with $\eta\ge0$ replaces the unit circle by a circle of radius $e^{-2\pi\eta}>0$. The imaginary part cannot be constant around this circle. Otherwise the harmonic maximum and minimum principles would make it constant inside, forcing $F$ constant by holomorphy. This variant allows more general interference while retaining the same contradiction. Nontrivial dependence of a measured amplitude on this single phase is essential. A diverging loss $\eta\to\infty$ collapses the circle. Several independent rapid phases require another argument.

For example, normalize $G=i(1+q)/(1-q)$, $T=-i$, $w=1$. Then $W=i(1-q)/2$ has variation $e^{-2\pi\eta}$. At $\eta=2$ that is only about $0.00000349$. Uniform averaging over a full phase removes the oscillation exactly. With real $G=-\pi\cot(\pi\nu)$ and $w=a>0$, the scalar reading is $1/(1+a^4 G^2)$. Its half-height occurs at fractional phase $\arctan(\pi a^2)/\pi$ near each pole. Thus weak coupling makes the required sampling arbitrarily fine despite nonzero limiting contrast.

**Repulsion behaves differently.** Reversing the Coulomb sign in the contact continuum factor of [Melnikov, Vainshtein and Voloshin, equation 8](https://arxiv.org/pdf/1402.5690#page=2) gives, up to positive normalization and a scaled positive excess $\Delta$, the shape $1/(\exp(1/\sqrt{\Delta})-1)$. Continuing it by zero below threshold gives a smooth function with every derivative zero at the origin, because exponential decay dominates every inverse power. It is positive above onset and fails real analyticity at zero. An analytic background and a genuine one-sided additive excess would permit the R201 identity argument. A smooth background alone can conceal the excess by subtracting it from a larger smooth positive signal. [The coupled response argument](Opening.md) gives a different test for such a flat opening if the old inverse has an analytic continuation and the isolated new continuum has distinct boundary values. Direct observation of like charges by a local neutral probe also requires accounting for charge balance.

## 5 · Scope and checks

[The replay](coulomb.txt) compares the Green function expansion to the direct series, checks 160 passive matrices, verifies the two-probe failure, measures the effect of damping and evaluates the repulsive tail. It also uses a synthetic moving onset $s^3 e^{2r}=1$ in the rapidity coordinate $r$, with detuning $s^3e^{2r}-1$ and $R=1$. On $s=1$ the interval from phase $256$ to $256.5$ spans just $2.97\times10^{-8}$ in rapidity. The large limiting contrast is compatible with severe experimental limitations.

This argument is analytical with numerical tests. The Coulomb Green function is a near-threshold model. Decay into photons, other singular channels, screening, mixing of several partial waves, vanishing probe couplings or finite instrumental bins can invalidate the single-phase identification. Establishing that a specific local observable in a charged field theory retains this dependence requires a separate derivation. Neither the ideal pole ladder nor the synthetic response is evidence of a new measured energy law.
