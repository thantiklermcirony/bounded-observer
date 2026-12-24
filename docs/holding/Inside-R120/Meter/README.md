[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Meter/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# An internal measurement with two records and no external switch

**Daniel John Murray · Bounded Observer R120 · 25 December 2026 · Research draft**

[Guide](../README.md) · [Recovering the gravitational coupling](../Bridge/README.md) · [When the reference scales too](Scale.md) · [A packet in an expanding universe](../Record/README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean)

## Result

R119 split a rotor at one chosen clock reading and recombined it at another. The two unitary contacts had been specified by hand. Here the relative phase and the two final records come from one smooth, generally covariant kinetic action. The apparatus, its angular references and the clock all gravitate. A reversal of the scalar clock is a possible outcome and is counted.

There is an inverse result in a restricted class. Take one freely propagating channel and one with an unknown real, short-range potential. Prepare their equal sum and ask for the probability of their difference. Require a clock coming from the left to pass without reflection at every positive momentum and that this *single probability* distinguish all such momenta. **These demands select one well up to position and width.** They also imply the existence of exactly one localized mode. No explicit gate or clock reading appears in the action.

The one-dimensional scattering theory is established mathematics. The application below lies in the choice of internal records, the operational selection criterion, its realization by a kinetic metric, and the tests of what remains when the reference changes. There is no priority claim. This construction changes the R119 apparatus. It solves the scale-reading task with a different response function. It does not implement an arbitrary pair of ideal quantum gates.

## 1. Start at the desired observation

Set $\hbar=1$. In an expanding homogeneous model let $x$ label volume and $r$ be a second, matter clock. The two correlated outcomes are $|00\rangle,|11\rangle$. Define
$$
 |\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2,\qquad \Pi=|-\rangle\langle-| .
$$
Choose the phase of $|11\rangle$ once. In this sector take the expanding branch

```math
 i\partial_x\Psi=\sqrt H\,\Psi,\qquad H=-\partial_r^2+b^2+W(r)\Pi,\quad H>0.
```

We construct it below. Both channels have the same asymptotic dispersion $\omega(p)=\sqrt{p^2+b^2}$. At fixed $\omega$, only the minus component scatters. Let $t(p)$ and $\rho(p)$ be its transmission and reflection amplitudes for incidence from the left. The incident $|00\rangle$ is the equal sum of the two components. The transmitted state has amplitudes $(1+t)/2,(1-t)/2$ in the record basis. The reflected wave has amplitudes $\rho/2,-\rho/2$. Consequently

```math
 \begin{aligned}
 P(\text{reflection})&=|\rho|^2/2,\\
 P(11,\text{ transmitted})&=|1-t|^2/4,\\
 P(11)&=(1-\mathrm{Re}\, t)/2,\qquad P(01)+P(10)=0 .
 \end{aligned} \tag{1}
```

The last line uses flux conservation and counts both directions. A reflected clock contributes to the record. For packets, integrate the asymptotic probabilities against the normalized incident momentum law. The time-dependent records in the [packet paper](../Record/README.md) also cover coherent interference before the asymptotic limit.

## 2. A selection theorem

Assume $W$ is a real smooth exponentially decreasing potential, with finitely many negative eigenvalues of $-\partial_r^2+W$. Include the zero potential among the candidates. Require

1. No reflected power for any incident $p>0$.
2. Two different positive momenta always give different values of the last probability $P(11)$ in (1).

Then for some $\lambda>0$ and $R\in\mathbb R$ the only solution is
$$
 \boxed{W(r)=-2\lambda^2\mathrm{sech}^2[\lambda(r-R)]}
 \quad\text{with}\quad b^2>\lambda^2
$$
for strictly positive $H$. For the explicit kinetic geometry below we use the stronger $b^2>2\lambda^2$ and reserve part of the gap for the reference coordinates.

**Proof.** By the first condition the minus channel is reflectionless. The standard inverse scattering result for real, short-range reflectionless potentials gives simple bound energies $-\lambda_j^2$ with $\lambda_j>0$, transmission
$$
 t(p)=\prod_{j=1}^m\frac{p+i\lambda_j}{p-i\lambda_j}
$$
and reconstruction from those energies and positive norming constants. See [Hryniv, Melnyk and Mykytyuk, equation (1.1) and section 5](https://arxiv.org/pdf/2006.12782). Their scattering coefficient $a$ is $1/t$ here. The continuous phase chosen to vanish at $p=\infty$ is $2\sum_j\arctan(\lambda_j/p)$. As $p$ decreases to zero it sweeps from zero to $m\pi$, strictly if $m>0$. The cosine loses injectivity on every such interval longer than $\pi$. With no poles the probability is constant. Hence $m=1$. In the one-pole determinant formula

```math
 W=-2\partial_r^2\log(1+c\,e^{-2\lambda r}),\qquad c>0 ,
```

changing $c$ only translates the center. The normalizable mode is proportional to $\mathrm{sech}[\lambda(r-R)]$, at squared frequency $b^2-\lambda^2$. A normalized incident solution of unit incoming amplitude is
$$
 u_p(r)=e^{ipr}\frac{p+i\lambda\tanh[\lambda(r-R)]}{p-i\lambda}.
$$
Differentiation verifies the equation and both limits. This also proves sufficiency, since
$$
 \boxed{P(11\mid p)=\frac{\lambda^2}{p^2+\lambda^2},\qquad
       p=\lambda\sqrt{\frac{1-P(11)}{P(11)}} .} \tag{2}
$$
The bound mode is orthogonal to the scattering input. A time-independent well need not capture incoming particles. A prepopulated bound mode would change the experiment.

**What is actually identified?** Equation (2) concerns a probability measured in repeated preparations. One trial produces one bit and a second copy of that bit. In a distributed preparation the plateau is the average of (2). At fixed calibration, replacing every $p$ by $\gamma p$ for $\gamma>1$ decreases that average strictly. One setting cannot determine an arbitrary distribution. Jointly changing the unit $\lambda$ and $p$ by the same factor preserves (2).

**Counterexamples to stronger conclusions.** With both channels free to scatter, multiply the two transmissions by a common reflectionless factor. For example use distinct poles $\lambda,\mu$ in one and $\mu$ alone in the other. Their relative phase and the two late record probabilities are unchanged. The common group delay can be detected by timed packets. If only a band of momenta must be distinguished, several poles can work on that band. If reflection is allowed, positive barriers also produce informative probabilities. Thus the selection is conditional on the reference channel, observable, and full-range specification.

## 3. Obtain the channels from one classical action

Use ordinary Einstein gravity with zero cosmological constant and kinetic scalar fields in four spacetime dimensions, with signature $(-,+,+,+)$. Introduce a real scalar $r$ and four periodic fields $\Phi=(\theta_1,\theta_2,\chi_1,\chi_2)$ of period $2\pi$. Use

```math
 S=\int\!d^4 z\,\sqrt{-g}\left[\frac{{\cal R}}{2\kappa}
 -\frac12 g^{\mu\nu}\left(\partial_\mu r\,\partial_\nu r+
  \partial_\mu\Phi^T K(r)^{-1}\partial_\nu\Phi\right)\right].
```

Here $K$ is the inverse angular kinetic metric. The following realization works for a family of profiles, so the selection in section 2 can be made within the family. Pick $B,d,D>0$ with $B+W>0$ and $`4D<B(B+W)`$ everywhere. Write

```math
 A=B/2+W/4,\quad c=\sqrt{B(B+W)/4-D},\quad
 K=\begin{pmatrix}
 A+c & -W/4&0&0\\
 -W/4&A-c&0&0\\
 0&0&d&0\\
 0&0&0&d
 \end{pmatrix}.
```

The upper block has positive trace and determinant $D$. Thus all kinetic energies are positive in a local inertial frame. Its two angular reference partners have kinetic cost $d$ each in the first harmonic. The full determinant $Dd^2$ is independent of $r$. This avoids an extra first derivative from the volume form in the chosen quantum ordering. There are many such realizations. For (2) use $B=3\lambda^2,\ d=\lambda^2/2,\ D=\lambda^4/2$, so $b^2=B+2d=4\lambda^2$.

All five matter fields share the spacetime propagation cone at the principal, classical level. The kinetic metric is invertible and only multiplies the common spacetime wave operator at highest derivative order. Its variation supplies lower-order interactions. Constancy of the propagation cone alone would not select $W$.

Use a spatially flat homogeneous three-torus of unit coordinate volume and discard inhomogeneous modes. Put $V=a_{\rm FRW}^3$ and $`x=\sqrt{2/(3\kappa)}\log(V/V_*)`$. The lapse equation multiplied by $2V$ becomes
$$
 -p_x^2+p_r^2+P_\Phi^TK(r)P_\Phi=0 .
$$
The step is valid at $V>0$. We quantize this rescaled constraint with flat ordering in $x$ and the scalar Laplace–Beltrami ordering. The matter kinetic metric is $dr^2+d\Phi^T K^{-1}d\Phi$ with constant volume density, so its negative Laplacian is simply $-\partial_r^2-\sum K_{ij}\partial_{\Phi_i}\partial_{\Phi_j}$. Choose the expanding frequency branch $p_x=-\sqrt H$ and the slice norm described [here](../Record/README.md). This ordering and the homogeneous reduction are assumptions. No quantization of general inhomogeneous gravity is claimed.

### What carries the record?

Set $\alpha_i=\theta_i-\chi_i$. Work with normalized angular Haar measure. Each local blank is $\sqrt2\cos(n\alpha_i)$ and each flag $\sqrt2\sin(n\alpha_i)$, for a positive integer $n$. Their charges within each pair sum to zero. No absolute angular origin is used. Choose the overall phase of the double flag negative, so that
$$
 |00\rangle=2\cos(n\alpha_1)\cos(n\alpha_2),\quad
 |11\rangle=-2\sin(n\alpha_1)\sin(n\alpha_2),\quad
 |\pm\rangle=\sqrt2\cos[n(\alpha_1\pm\alpha_2)].
$$
The two equal-sign Fourier charges $(n,n,-n,-n)$ and their negatives have squared cost $n^2 b^2$. Opposite signs $(n,-n,-n,n)$ and their negatives have cost $n^2(b^2+W)$. Every charge is conserved. Hence on the selected two-dimensional space the squared generator is **exactly**
$$
 H_n=-\partial_r^2+n^2b^2+n^2W(r)\Pi .
$$
There is no coupling to higher harmonics or mismatched flags. The interaction modifies relative phases and can reverse $p_r$. The total frequency and all compact momenta remain accounted for. A stationary preparation in one Fourier channel alone would show no interference.

One record can be read by testing parity under exchanging $\theta_i$ and $\chi_i$ in that pair. The two tests commute. Their outcomes agree with probability one. Even without a parity projection, the local configuration contrast obeys
$$
 \langle\cos(2n\alpha_i)\rangle=\tfrac12-P(11).
$$
The other pair removes the off-diagonal terms on tracing it away. Integrating the squared sine and cosine gives the two values $\mp1/2$. Thus statistical information is present even in ordinary relative-angle measurements. The two flags do not constitute two independent samples. Neither irreversible amplification nor a unique experienced outcome follows from this unitary construction.

### How long can the record last?

Outside a finite-range interaction the equal-charge sectors in use are exactly degenerate. A freely propagating outgoing packet retains its relative record under the free dynamics. For the exact well the tails never vanish identically. The [finite-slice analysis](../Record/README.md) bounds the approach to the final reading. Returning the packet to the well, dephasing the angular pairs, changing the Hamiltonian or starting with the wrong charge distribution can defeat the memory.

## 4. One family, two kinds of experiment

The submanifold with constant $\Phi$ and only $r$ varying is an exact free scalar sector, including spatially varying $r$. This is the scalar used for the earlier canonical gravity test in R57. Holding the angles constant sends their currents and their source in the $r$ equation to zero. The present action also permits the gravitating charge sectors above. Hence the material needed for that free-scalar test and for this scale experiment can coexist in one action. The two experiments use different initial preparations.

The pulse test in the [gravity paper](../Inverse/README.md) uses additional reference fields and controllable loads. Those can be included by adding their kinetic sectors to this action. A joint use requires the added stress to be modeled. One may freeze the compact sector for a classical gravity trial. In the homogeneous quantum sector a zero Fourier momentum contributes no kinetic energy. Spatial winding numbers required for the gravity trial are different initial data. Switching winding sectors in the middle of an experiment has not been assumed.

This is a compatibility result. The choice of periodic coordinates, free channel, relative-angle preparation, calibration and admissible experiments still need physical justification. In particular the requirement that the observer can make *some* useful record is far weaker than reflectionless, injective readout on an entire half-line. [The scale test](Scale.md) analyzes what happens when the calibrating momentum participates in the rescaling.
