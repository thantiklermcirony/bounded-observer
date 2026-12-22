[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Radial.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A joint quantum evolution that restores the missing fluctuations

[Guide](README.md) · [Mean model](Model.md) · [Counting limits](Limit.md) · [Tangent calculation](../../collection/Quantum-Initial/radial.py) · [Results](../../collection/Quantum-Initial/radial.txt)

**Comparison.** Give the homogeneous scale factor a conjugate momentum and evolve it together with the field. The central trajectory still follows the earlier expansion. The mean model's independent bit counts no longer follow. In one specified large-$`N`$ limit the field decision succeeds about **68.4%** of the time, compared with **94.0%** under independent mean evolution. The best quantum input measurement could achieve **86.3%**. These are theoretical probabilities for the same limiting pair and a particular readout. The finite $N=100$ value for the joint evolution has not been computed.

This is one possible dynamics on a reduced configuration space. It assumes the Einstein action, an ideal matter time variable and a choice of quantization. It keeps a single gravitational degree of freedom. It does not establish a unique quantum gravity law or implement an arbitrary local observer.

## 1. Time and normalization

Use $N$ six-mode groups, $\epsilon=1$, $g=N\kappa_N=3/4$ as in [Model](Model.md). For this comparison use a pressureless dust time variable with homogeneous constraint momentum entering linearly. Solving the constraint $p_{\rm dust}+\mathcal H=0$ and choosing dust proper time yields a physical Hamiltonian $\mathcal H$ in this convention. For background on the choice of time see [Husain and Pawłowski](https://arxiv.org/abs/1306.4995). We quantize after symmetry reduction and choosing time. This ideal clock replaces the qubit clock ensemble in the field-only comparison. Its energy is tied to the constraint, with the same *leading* dust density as before. No independent positive-energy spectral projection is imposed.

Divide the generator by $N\mathcal V$ and use reduced Planck parameter $\eta=1/N$. For the flat homogeneous spatial metric, integrating the gravitational term by parts gives Lagrangian $-3a\dot a^2/g$ in these units, so $P=-6a\dot a/g$. The reduced equation is $i\eta\partial_t\Psi=\widehat{\mathcal H}\Psi$. On $m=6N$ real coordinates take $p_i=-2i\partial_{q_i}$. The formal generator is
$$
 \widehat{\mathcal H}=
 \mathrm{Op}^W_\eta[-gP^2/(12a)]
 +\frac1{4N}\sum_{i=1}^m (p_i^2/a^3+a q_i^2).
$$
Here $P$ is quantized as $-i\eta\partial_a$. This selects a Weyl ordering. The following local construction specifies how to avoid making unsupported claims about singular endpoints.

## 2. Exact reduction and a regulated model

The initial product in (2) of [Model](Model.md) is radial in $q$. Evolution preserves this sector. Write $r=|q|/\sqrt{6N}$ and absorb $r^{(m-1)/2}$ and a constant into the radial wave function to use measure $`da\,dr`$. The Euclidean radial Laplacian then becomes
$$
 \frac{1}{6N}\left(\partial_r^2-\frac{(m-1)(m-3)}{4r^2}\right).
$$
The resulting interior symbol with canonical pairs $(a,P),(r,J)$ is
$$
 \mathcal H_N=-\frac{gP^2}{12a}+\frac{J^2}{6a^3}+\frac32 ar^2
     +\frac{3/2-\eta+\eta^2/8}{a^3r^2}. \tag{1}
$$
The inverse-square term arises from the measure of the oscillator coordinates. It is present even when the field mean is zero.

For a precise **regulated** unitary model take a real smooth compact phase-space cutoff equal to one on an open tube around the central trajectory through time eight, zero away from the positive quadrant in the base variables. Quantize the product with (1) on the full plane and compress to the quadrant by zero extension and restriction. At fixed $N$ this is a bounded self-adjoint operator, since the compact smooth Weyl symbol gives a Hilbert–Schmidt operator and compression preserves self-adjointness here. Use its unitary exponential. This prescription changes the generator outside the tube. The limit below is local and independent of the choice among such cutoffs. No uniqueness of a global unregulated self-adjoint extension is assumed.

At $\eta=0$ the central trajectory starts at $(1,-6/g,1,0)$ with energy $-1$. Its dust contribution is $a^{-3}$. For the field covariances set
$$
 C_{11}=r^2,\qquad C_{12}=rJ/3,\qquad C_{22}=J^2/9+1/r^2 .
$$
These have unit determinant. Hamilton's equations give
$$
 \dot a=-gP/(6a),\quad \dot r=J/(3a^3),\quad
 \dot J=-3ar+3/(a^3r^3),\quad
 \dot P=-gP^2/(12a^2)+J^2/(2a^4)-3r^2/2+9/(2a^4r^2).
$$
Substituting $X=C_{11}/a^2,\ Y=C_{22}/a^6,\ Z=C_{12}/a^4$ and the conserved energy recovers (1) of Model. In particular $\dot C_{11}=2C_{12}/a^3$ and $\dot C_{12}=C_{22}/a^3-a C_{11}$. The central solution remains in a compact interior tube on the specified finite interval. The expanding finite-moment solution has decreasing positive $H$ by the constraint, $1\le a\le e^t$, and bounded second moments by (1) of Model. The canonical determinant then bounds $r$ away from zero. The central branch therefore has no endpoint singularity on this interval.

## 3. Fluctuations on that trajectory

Take $z=\pm u/\sqrt N$ with $u=1/2$ and oscillator position variance $\sqrt{1+u^2/N}$. For geometry choose a common pure Gaussian, centered at the indicated point with width $w/\sqrt N$ in $a$ and $1/(2w\sqrt N)$ in $P$ before restriction. Multiply by a fixed smooth bump supported in the interior of the positive axis, equal to one near $a=1$, and renormalize. The norm change is exponentially small. The quoted widths are those of the full-line packet, so no self-adjoint half-line momentum is required. The initial dust energy has relative spread of order $1/\sqrt N$ on this branch. The probability of negative dust energy tends to zero by its limiting positive mean and vanishing variance. This construction does not require the qubit phase measurement.

Rescale displacements from the central trajectory by $\sqrt N$. The initial limiting packet in canonical coordinates has means $(0,0,0,\pm3u)$ and symmetrized covariance
$$
                 \Sigma_0=\mathrm{diag}(w^2,1/(4w^2),1/12,3).
$$
To check the last pair, the initial radial amplitude is proportional to
$r^{(6N-1)/2}\exp[-6Nr^2/(4\sqrt{1+u^2/N})]$ and the phase is $\pm6N u r^2/(4\sqrt N\sqrt{1+u^2/N})$. Substitute $r=1+\xi/\sqrt N$. After removing a constant phase the amplitude tends to a Gaussian proportional to $e^{-3\xi^2}$ with phase $\pm3u\xi$. The log amplitude has a uniform negative second derivative in the rescaled variable for large $N$, so Gaussian domination after centering at its maximum gives norm convergence. The overlap of the two limiting packets squared is $e^{-3u^2}$, as in the full input pair.

Let $\mathbb J$ be the canonical symplectic matrix, and let $M(t)$ solve

```math
           \dot M=\mathbb J\,\mathcal H_0''(t)M,\qquad M(0)=I .
```

Here $\mathcal H_0$ denotes (1) at $\eta=0$. In the large-$`N`$ limit the packet is transported by the quadratic quantum dynamics with this Hessian. Its mean is multiplied by $M$ and its covariance becomes $M\Sigma_0 M^T$.

For clarity, the approximation is the fixed-time Gaussian propagation argument. See [Hagedorn and Joye](https://arxiv.org/abs/math-ph/9911036) for broader background on wave packets. Translate and modulate by the central orbit, scale by $\sqrt\eta$, and remove the scalar action. Constant and linear terms cancel by Hamilton's equations. The order-$`\eta`$ scalar from (1) adds only a phase. The remaining quadratic generator in fluctuation coordinates preserves Gaussian states. Substituting this Gaussian in the unscaled evolution gives residual $O(\eta^{3/2})$ in norm, since the cubic Taylor remainder acts on a Gaussian of width $O(\sqrt\eta)$ in both canonical variables. More explicitly, in scaled Weyl coordinates the remainder divided by $\eta^{3/2}$ has symbol derivatives bounded uniformly by a constant times $(1+|x|+|p|)^3$ by Taylor's formula for the fixed smooth cutoff. Integration by parts in the Weyl kernel against Schwartz functions gives a uniform norm bound on this Gaussian family, which has uniformly bounded Schwartz seminorms on finite times. Restricting to the quadrant adds exponentially small Gaussian tails times at most polynomial operator norms. Duhamel's inequality costs one factor $1/\eta$ and the initial norm error tends to zero. Thus bounded-event probabilities converge. For the initial energy statement above, the same Taylor estimate applies to the explicit initial packet with its concentrated tails and bounded scaled moments.

## 4. Count one bit from each field mode

Use the quadrature $Q_i=q_i+\ell p_i$, with $\ell=1/100$. Its simultaneous distribution is position after the mathematical free shear generated for duration $\ell$ by $\sum_i p_i^2/(4N)$ in reduced units. This is an identity for the observable. No extra gravitational flight time is introduced. The shear preserves the radial sector. Its limiting radial generator is $J^2/6+3/(2r^2)$. The squared radius afterwards is
$$
 V=(r+\ell J/3)^2+\ell^2/r^2 .
$$
This follows by integrating the shear or evolving the three canonical second moments. For the shear one may use the original exact free unitary. The radial wave packet stays in a compact positive interval along the short shear. Multiplying the Gaussian approximation by a smooth spatial cutoff equal to one on this interval gives the same norm estimate by direct substitution in the radial differential operator. Boundary derivatives multiply exponentially small tails.

Let $W=(\nabla V)M$ be the row of derivatives with respect to initial data, $D=3W_4/V$ in one-based indexing, and $\sigma_V^2=W\Sigma_0W^T$. The measured squared radius per coordinate $V_N=\sum_i Q_i^2/(6N)$ then satisfies
$$
 \sqrt N(V_N-V)\ \Longrightarrow\ \mathcal N(\pm u VD,\sigma_V^2).
$$
This is the limiting Gaussian position distribution after the shear and first-order expansion of the square. $D$ is also the derivative of $\log V$ along the mean family at $z=0$. Indeed the pressureless energy is fixed to first order and $J$ changes at rate three. In particular
$$
                  \sigma_V^2/V^2\ge D^2/3
$$
from the variance of $J$ alone. In contrast, treating all the quadratures as independent equal Gaussians gives $\sigma_V^2/V^2=1/3$ regardless of $D$.

**Angular fluctuations.** By exact rotational symmetry in the oscillator coordinates, conditional on the radius, their direction is uniform on the sphere, independently of geometry. Equivalently $`Q_i=\sqrt{V_N}\,G_i/\sqrt{\overline{G^2}}`$ with independent standard normals $G_i$ independent of $V_N$. Count one if $|Q_i|\le c\sqrt V$. We choose $c=1$, the large-$`N`$ one-standard-deviation calibration. This differs slightly from the rounded threshold $14/125$ in the finite test. Put $p=2\Phi(c)-1$ and $f=c\exp(-c^2/2)/\sqrt{2\pi}$.

For the count $Y$ with $m=6N$, expand the random threshold $c\sqrt{\overline{G^2} V/V_N}$. The resulting expression is

```math
 \frac{Y-mp}{\sqrt m}
 =\frac1{\sqrt m}\sum_i\left[\mathbf 1_{|G_i|\le c}-p+f(G_i^2-1)\right]
 -\sqrt6 f\,\frac{\sqrt N(V_N-V)}{V}+o_{\Pr}(1).
```

For the threshold replacement, restrict first to a band of width $K/\sqrt m$ about $c$, with tail probability made small by increasing $K$. At a finite grid of thresholds the centered count differences in this band divided by $\sqrt m$ vanish by their binomial variances. Monotonicity bounds the between-grid errors by the expected increments plus endpoint errors. Refine the grid after taking the limit. This justifies the expansion without independence between the threshold and the $G_i$.

Integration gives $\mathrm{Cov}(\mathbf 1_{|G|\le c},G^2)=-2f$. By the central limit theorem the first term tends to a centered normal of variance $p(1-p)-2f^2$. This is independent of the radial term. The limiting count distribution has means $\mp\sqrt6 f u D$ and variance
$$
             W_{\rm count}=p(1-p)-2f^2+6 f^2\sigma_V^2/V^2 .
$$
Here the variance describes the limiting distribution. Convergence of unbounded moments would require a separate uniform integrability estimate. Deciding at $mp$, with the sign chosen from $D$, has limiting success
$$
 \boxed{\Phi\left(\frac{\sqrt6 f u |D|}{\sqrt{W_{\rm count}}}\right)
        \ \le\ \Phi(\sqrt3 u).}
$$
The inequality uses the propagated momentum fluctuation and nonnegative angular variance. At $u=1/2$ this is at most about 80.7% for this readout. The independent-product mean rule would replace $W_{\rm count}$ by $p(1-p)$.

## 5. Results and limitations

The [calculation](../../collection/Quantum-Initial/radial.py) checks the energy, symplectic linear evolution, central expansion, quadrature variance and signed response against an independently integrated mean system. At time eight $D\simeq-2.44189$. For $w=1/4$ the limiting count variance parameter rises from about 0.217 to 2.288. The two success predictions are 94.00% and 68.38%. Changing the initial width to $0.1$ or $0.5$ gives about 59.23% or 73.09% in the joint model. Those numerical percentages are estimates. The analytic bound is independent of the width for the stated uncorrelated initial geometry.

There is no claim that gravity must use this regulator or ordering. The full local Hamiltonian and momentum constraints, anisotropic and inhomogeneous gravitational fluctuations, arbitrary quantum fields, construction of a finite readout and treatment of the dust beyond the ideal time gauge remain unresolved. Ordinary channels already respect the discrimination limit. The additional result here is a mechanism that preserves the leading expansion while changing the observable collective distribution.

## 6. Can the initial spread be tuned to hide the correction?

One choice of width controls for a possible confound from replacing the clocks. At the starting point $\nabla\mathcal H_0=(1,1,0,0)$. The limiting variance of $\sqrt N(-\widehat{\mathcal H}-1)$ is thus $w^2+1/(4w^2)\ge 1$. The original $N$ independent qubit energies, averaged in units of $\mathcal V$ and centered and scaled by $\sqrt N$, have variance one. Matching that variance gives $w=1/\sqrt2$ in the diagonal family. At time eight [the predicted success](../../collection/Quantum-Initial/radial.txt) is then **73.01%**. The two clocks still differ in their operations and correlations.

There is a restriction even for a common **non-Gaussian** initial geometry packet independent of the field. Take a fixed density operator for the rescaled geometry around the same center. Apply the corresponding translation, dilation, phase and interior restriction as in §3, normalizing after restriction. The limiting evolution by the quadratic generator still holds. First use finite sums of Schwartz vectors, for which the residual estimates in §3 apply, and then approximate in trace norm, using contractivity of all outcome probabilities. Restriction loses asymptotically zero probability. This gives convergence in distribution, with all variances below referring to the **limit law**.

Write $W/V=(A_t,B_t,C_t,E_t)$ and let $X,P_0$ be the initial geometry fluctuation coordinates with commutator $i$. The relative radius fluctuation is a sum of independent outcomes in the limiting product input,

```math
             A_tX+B_tP_0,\qquad C_t\,\xi+E_t\,\pi_\xi .
```

This follows by conjugating the final linear observable through the quadratic propagator. The second outcome has variance $C_t^2/12+3E_t^2$ and means $\pm 3u E_t$. The first outcome has the same distribution for both signs. The angular noise is still independent. Therefore the limiting normalized count laws are a pair of shifted Gaussians convolved with common geometry noise. Discarding the latter altogether gives an upper bound on optimal success **in the limiting count experiment**,

```math
 \Phi\left(\frac{\sqrt6\,f u\,|3E_t|}{\sqrt{p(1-p)-2f^2+6f^2(C_t^2/12+3E_t^2)}}\right).
```

Indeed any decision after adding common noise can be simulated by the experiment without it, and for equal variance Gaussians the best decision is a threshold at the midpoint. At time eight the upper bound is approximately **78.37%**. This also bounds the limiting success of fixed thresholds in normalized coordinates. Weak convergence alone does not bound arbitrary finely varying decision rules on the prelimit lattice.

**Two times, separate trials.** Use the same input preparation on fresh runs at times six and eight, with no intermediate measurement. If the rescaled geometry has finite second moments, let $K$ be its symmetrized covariance and $G_t$ the extra variance from geometry in relative squared radius. With $l_t=(A_t,B_t)$ we have $G_t=l_t K l_t^T$ and $\det K\ge1/4$ by the uncertainty inequality. Put $\Delta=A_6 B_8-A_8 B_6$. Then
$$
 G_6G_8=(l_6 K l_8^T)^2+\Delta^2\det K\ \ge\ \Delta^2/4.
$$
[Interval arithmetic](../../collection/Quantum-Initial/twotimes.txt) gives $-0.75990421\le\Delta\le-0.75990420$. Thus at least one time carries $G_t\ge0.37995210$. The corresponding extra variance of the limiting normalized count is at least $`6 f^2\,0.37995210`$ (about 0.1335) above the field and angular terms. This is a sharp minimax bound with exact value $|\Delta|/2$ for the larger $G_t$. Write $L$ for the two-row matrix of the $l_t$. The choice $K=(|\Delta|/2)L^{-1} L^{-T}$ has determinant $1/4$, hence is realized by a pure Gaussian with position variance $K_{11}$ and phase $K_{12}X^2/(2K_{11})$. It equalizes the two costs. This optimization allows initial correlations between geometry coordinates and imposes no separate clock-variance match.

For the [derivative calculation](../../collection/Quantum-Initial/twotimes.py) initialize $H=-gP/(6a^2)$, $b=1/a$, the moments from §2 and $d=3H^2/g-3(X+Y)/2$ by the constraint. Differentiate with respect to the four independent initial canonical variables. In order $(H,b,X,Y,Z,d,s)$ the initial derivatives are
$$
 (-2,-1,-2,-6,0,-4,0),\quad(-1/8,0,0,0,0,-1,0),\quad
 (0,0,2,-2,0,0,0),\quad(0,0,0,0,1/3,0).
$$
The script rescales these linear variations during integration to use a common Taylor bound. The test concerns one specified reduced model. No empirical value for these variances is assumed.
