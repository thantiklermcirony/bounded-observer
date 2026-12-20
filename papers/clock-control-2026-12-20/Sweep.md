# How much energy can a weakening pulse send out?

[Guide](One-Axis-Is-Not-Enough.pdf) · [Tensor selection](TensorChoice.md) · [What the light measurement fixes](LightTest.md) · [Checks](Sweep.py) · [Results](Sweep.txt) · [Lean](LightCone.lean)

Suppose a pulse sweeps across the face of a device at the wave speed. Make its ripples finer while reducing every change in density, current and pressure to zero. Must the emitted energy also tend to zero?

**In the field family of TensorChoice, that continuity requirement selects exactly one frequency dependence.** It selects equal weights for the two circular polarizations as well. The remaining overall constant can be found from the static response. This replaces an assumed ceiling on the number of derivatives by an assumption about the response to physical stress. It does not derive either assumption from bounded observation.

The word *energy* below means the quadratic coefficient for a calibrated linear source. In a free Gaussian field with linear driving it is the exact emitted energy above the vacuum. For a general system it is a small-signal quantity. Finite total energy in a nonlinear, saturating apparatus does not by itself bound this coefficient.

## 1. Start at the remaining ambiguity

Use the hypotheses and the exact compact zero-variance condition of [TensorChoice, sections 1 to 3](TensorChoice.md). A stationary positive-frequency two-point law on one massless cone, proper rotations and a causal mean commutator have left the following matrix on symmetric tensors, with $r=|k|$,
$$
 M(k)=r^4[A(r^2)\Pi(k)+ir B(r^2)J(k)],\qquad A(r^2)\ge r|B(r^2)|.
$$
Here $\Pi$ projects onto the transverse traceless plane. $J$ is the real skew rotation there, extended by zero. Both $A$ and $B$ are real polynomials with **no specified degree bound**. The compact control in TensorChoice selects the plane. Nothing here replaces that null assumption.

A real symmetric potential $F_{ij}(t,x)$ defines the conserved signed stress
$$
 S^{00}=\partial_i\partial_j F_{ij},\qquad
 S^{0i}=-\partial_t\partial_j F_{ij},\qquad
 S^{ij}=\partial_t^2 F_{ij}.
$$
Conservation follows by commuting derivatives. Take the matched interaction to be the pairing of $F$ with the tensor observable. Any common conversion constant can be included in $M$. Under the spectral convention of TensorChoice the energy coefficient in units $\hbar=c=1$ is

```math
 \mathcal W(F)=\frac12\int\widehat F(r,k)^*M(k)\widehat F(r,k)
                           \frac{d^3k}{(2\pi)^3}. \tag{1}
```

Our Fourier phase is $e^{i\omega t-ik\cdot x}$. Indeed to first order in the source amplitude the excited vector is $iE(F)|0\rangle$. The initial Hamiltonian kills the vacuum after subtracting its ground energy. At second order in the mean energy only the excited vector paired with itself remains. The factor $r$ of excitation energy cancels $1/r$ in the spectral measure. This uses a ground state, the time generator with the stated spectrum, and differentiability of the driven path in the energy form norm. Equivalently use (1) as a spectral diagnostic if no such implementation is given.

**The criterion.** Work on fixed compact spacetime support, in particular a time interval of length $L$. Require continuity at the zero stress in the ordinary square-integral norm of the stress components, over all smooth compact real potentials supported there. It suffices that the accessible set contain the sequence in section 2 and that this continuity hold on it. The reference region for the construction contains a time interval and a spatial ball with nonempty interiors. One may rescale the example to fit. The criterion concerns the signed change from a common background.

If $A=g$ is constant, positivity at arbitrarily high frequency gives $B=0$. Conversely for this law $M=g r^4\Pi$,

```math
 \mathcal W(F)\le\frac{gL}{2}
       \int dt\,d^3x\sum_{ij}|S^{ij}(t,x)|^2 . \tag{2}
```

Indeed $-r^2\widehat F(r,k)=\widehat S^{ij}(r,k)$ componentwise. Drop the projection using its norm one, apply Cauchy–Schwarz to the time integral at each $k$ and then spatial Plancherel. This gives the requested continuity even without a bound on the spatial frequencies. The zero field is included until a nonzero gain is specified.

## 2. A travelling pulse that detects higher powers

Use dimensionless units and a real nonnegative smooth function $w$ of integral one supported within $|t|\le1$, $|x|\le1$. Choose it as the normalized autocorrelation of a nonnegative bump of half those widths, so its Fourier transform is real and nonnegative. For frequency $\Omega\ge1$ choose

```math
 Q=e_2e_2^{\mathsf T},\qquad
 F_\Omega=Q\,w(t,x)\,\Omega^{-5/2}\cos\big(\Omega(t-x_1)\big).
```

No derivative in the stress acts more than twice. The largest stress components are $O(\Omega^{-1/2})$ uniformly and in square norm. In particular the pulse is transverse to its direction of travel. Its density uses only $\partial_2^2$, its current $\partial_t\partial_2$, and its pressure two time derivatives. Both signs admit the same positive resting background. For example on the support take the density larger than the maximum of $|S^{00}|+2|S^{02}|+|S^{22}|$ over all frequencies and positions, with zero resting pressure and flux. This suffices for future causal energy flux for each timelike test velocity by the triangle inequality. It establishes room at the stress level. No specific material that can generate the whole family has been constructed.

For $k$ in the ball $|k-\Omega e_1|\le1/4$ we have $|r-\Omega|\le1/4$, $r\ge3\Omega/4$ and $|\hat k_2|\le1/3$. The resonant Fourier factor $\widehat w(r-\Omega,k-\Omega e_1)$ is at least $7/8$, since the phase has magnitude at most $1/2$ and $\cos y\ge1-y^2/2$. The opposite sideband cannot subtract. Also
$$
 Q:\Pi Q=\tfrac12(1-\hat k_2^2)^2\ge32/81,\qquad Q:JQ=0 .
$$
The normalized volume of that ball is $1/(384\pi^2)$. Keep only its nonnegative contribution to (1), including the factor $1/2$ in each cosine amplitude, to obtain

```math
 \mathcal W(F_\Omega)\ \ge\
 \frac{49}{4096\cdot384\pi^2\,\Omega}
 \inf_{|r-\Omega|\le1/4} A(r^2)
 \ \ge\ \frac{\inf_{|r-\Omega|\le1/4}A(r^2)}{320000\,\Omega}. \tag{3}
```

Any nonconstant polynomial nonnegative on the positive half-line has a positive leading coefficient. For degree $d\ge1$ the right side grows at least as a positive constant times $\Omega^{2d-1}$. Thus the stress vanishes and the emitted energy coefficient diverges. Even requiring boundedness on this single weakening sequence rules out all those laws.

There is an equivalent route with $\Omega^{-2}$ in the potential. The stresses are uniformly bounded. Equation (3) then loses the denominator $\Omega$. A uniform energy ceiling forces $A$ to be bounded in the tail because a nonconstant nonnegative polynomial is eventually increasing. [LightCone.lean](LightCone.lean) checks the polynomial implication by induction on a nested expansion, the numerical patch factor and the projection bound. The spectral and continuum steps are written arguments.

### A criterion with a binary readout

The same selection can be stated without assigning energy to a pulse. Let $v(F)$ be its centred variance, given by (1) with one additional factor $1/r$. On the same momentum patch $r\le 5\Omega/4$, hence

```math
 v(F_\Omega)\ge \frac{\inf_{|r-\Omega|\le1/4}A(r^2)}{400000\,\Omega^2}.
```

For a nonconstant admissible polynomial even this lower bound stays away from zero for all sufficiently large $\Omega$. Conversely if $A=g$ and the fixed spatial region has volume $V$, then for every $\kappa>0$

```math
 v(F)\le \frac{gL}{2}
 \left(\frac1\kappa+\frac{V\kappa^2}{4\pi^2}\right)
 \sum_{ij}\|S^{ij}\|_2^2 .
```

Above $\kappa$ use (2) divided by $\kappa$. Below it bound the squared spacetime Fourier transform of the stress by $LV$ times its square integral and use the integral of $1/r$ over the momentum ball with measure $d^3k/(2\pi)^3$. Thus continuity of the variance at zero stress is equivalent to the same constant law. This argument does not need differentiability in the energy form norm.

Assume an interferometer reads the magnitude of $\langle e^{ibX}\rangle$ for $X=E(F)$ and a fixed $b\ne0$ by repeated binary measurements at two phases. Under Gaussian statistics that magnitude tends to one on the weakening sweep **if and only if** $A$ is constant. This uses the visibility formula in [TensorChoice](TensorChoice.md).

Gaussian statistics can be weakened. Assume the centred fourth moment is at most $K$ times the variance squared uniformly on the sweep, and allow rescaling its strength downwards. Require visibility to tend to one for every such vanishing-stress sequence. If the variance stays above some $c>0$, rescale each pulse to variance $c$, taking $c$ smaller if necessary. The stresses still vanish. For two independent draws from the centred spectral distribution of the rescaled reading, the difference has variance $2c$ and fourth moment at most $(2K+6)c^2$. Applying $\cos x\le1-x^2/2+x^4/24$ to the difference gives
$$
 |\langle e^{ibX}\rangle|^2\le 1-b^2 c+(K+3)b^4 c^2/12 < 1
$$
for sufficiently small fixed $c$. This contradicts the required continuity. Conversely vanishing variance forces the magnitude to one by the lower cosine bound. Without tail control rare large readings can carry finite variance while approaching perfect visibility. A binary output alone supplies no fourth-moment bound.

## 3. A single bounded pulse with a sharp edge

Here is the same distinction without a growing number of oscillations. Choose a smooth radial compact $W$ with integral one and set
$$
 F=Q W(x)b_3(t-x_1).
$$
The threefold unit-box convolution $b_3$ is continuously differentiable with bounded piecewise constant second derivative. All stress components above are bounded functions. They have jumps and satisfy conservation as distributions. A nonnegative smooth temporal averaging kernel of unit mass and width tending to zero gives smooth approximations, all on one common compact region with a common stress bound.

On the mass shell the Fourier modulus is

```math
 |\mathrm{sinc}(r/2)|^3\,|\widehat W(k-r e_1)|.
```

The angular integral of its spatial factor squared times $Q:\Pi Q$ is bounded above and below by positive constants times $r^{-2}$ for large $r$. Indeed put $u=|k-r e_1|$. The azimuthally integrated sphere measure is $`2\pi u\,du/r^2`$ for $0\le u\le2r$. The upper bound uses rapid decay of $\widehat W$. The lower uses a fixed interval near zero where the transform stays away from zero and the transverse projection stays positive. Thus for nonzero $A$ of degree $d$ the high-frequency variance and energy tails are comparable, respectively, to

```math
 \int^\infty r^{2d-3}\sin^6(r/2)\,dr,\qquad
 \int^\infty r^{2d-2}\sin^6(r/2)\,dr .
```

Near zero both integrals of the actual spectrum are finite. Both tails converge exactly for $d=0$ as seen by restricting each period to a subinterval where the sine is bounded away from zero. For the smoothed pulses the extra squared filter is at most one and converges pointwise to one. Dominated convergence applies in the finite case and Fatou's lemma gives divergence in the other cases. A Gaussian visibility at fixed nonzero strength remains positive in the first limit and tends to zero in the others.

The wave speed matters. For a strictly slower sweep $b_3(t-x_1/v)$ with fixed $`0<v<1`$, the spatial argument stays at distance at least $r(1/v-1)$ from zero. The same smooth spatial envelope then suppresses every fixed polynomial. A fixed smooth temporal filter of nonzero width and compact support can do the same. Treating a sequence of sharper controls as one exactly realizable switch would import an unearned capability.

## 4. What this closes and what it costs

The steps can now be read in order.

1. Under a positive massless spectrum, rotations and commutator causality, the compact null of TensorChoice restricts the measurable response to the transverse traceless plane and a polynomial family.
2. Continuity of the emitted energy coefficient at zero stress on a fixed region forces $M=g r^4\Pi$. The explicit estimate (2) proves the converse. Alternatively require finite limiting variance for the specified swept quadratic spline.
3. A calibrated nonzero static plateau fixes $g$ by [TensorChoice, section 5](TensorChoice.md). Connecting that wave to a universal stress response still requires assumptions such as those in [LightTest](LightTest.md).

**A failure to retain.** The law $A(s)=1+[s(s-1)(s-4)]^2$ agrees with unit strength at three squared frequencies including zero. At $\Omega=16$ its energy for the smooth sweep has a lower bound above 43 million in the chosen units by (3). The [script](Sweep.py) gives more examples. This is a deliberately extreme countermodel. Without a known coefficient floor, any fixed upper frequency and nonzero experimental tolerance permit a sufficiently small higher-derivative correction. The general finite-list obstruction in TensorChoice still applies to smooth controls.

An observer with finite bandwidth need not be able to prepare this sequence. A source may recoil, stop tracking its command, saturate or have to pay additional preparation costs. A uniform bound on a **quadratic response coefficient** is stronger than energy conservation for a single finite battery. The new result is an equivalence under stated inputs. It identifies precisely which extension of access would eliminate the frequency ambiguity, and why ordinary finite measurements alone cannot certify that extension.
