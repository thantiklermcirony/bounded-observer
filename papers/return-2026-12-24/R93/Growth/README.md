# What gravitates when the clock runs on proper time?

[Overview](../README.md) · [R92 two-wave comparison](../../R92/Medium/README.md) · [Calculation](check.py) · [Results](results.txt)

**The gravitational density clusters exactly like dust at linear order. The clock also supports a light-speed wave with zero linear gravitational source.** Both statements follow from varying the same action. A count of material labels can fluctuate while the density inferred from the metric stays unchanged. The cancellation ends at second order.

This is a result inside classical Einstein gravity with a specified four-scalar medium. It holds on the aligned background described below. Pressureless expansion alone would not imply it. No observational data were fitted.

## 1. Vary the action before assigning a sound speed

Use signature $(-+++)$. Three material labels supply an identically conserved number current $N^\mu=nU^\mu$ with $U^2=-1$. Its densitized components are the dual of the pulled-back label volume form, independent of the metric. Write

$$
y=U^\mu\partial_\mu\alpha,\qquad
S_\mu=\partial_\mu\alpha+yU_\mu,\qquad
P=S_\mu S^\mu,\qquad
\varepsilon(y)=yf'(y)-f(y).
$$

The matter action is $`\int\sqrt{-g}\,\mathcal L\,d^4x`$ with

$$
\mathcal L=n f(y)-\tfrac12 G(n,y)P,\quad
K=n f''(y),\quad W=n\varepsilon(y),\quad
G=\frac{KW}{W+y^2K}.
$$

Take $n>0$, $K>0$, $W>0$ on the branch of interest. A separate constant cosmological term is allowed. Zero aligned pressure on an open set requires $\mathcal L(n,y,0)-n\mathcal L_n(n,y,0)=0$, hence the displayed $n f(y)$ there. The choice of $G$ is additional. In particular $G$ is proportional to $n$ at fixed $y$. Later $G_N$ denotes Newton's constant.

Holding the labels fixed gives

$$
\delta n=\tfrac n2(g_{\mu\nu}+U_\mu U_\nu)\delta g^{\mu\nu},\qquad
\delta y=-\tfrac y2 U_\mu U_\nu\delta g^{\mu\nu},\qquad
\delta P=(S_\mu S_\nu-2yU_{(\mu}S_{\nu)})\delta g^{\mu\nu}.
$$

Thus the exact stress and conserved shift current are

```math
\begin{aligned}
T_{\mu\nu}&=\rho_U U_\mu U_\nu+G S_\mu S_\nu-2yG U_{(\mu}S_{\nu)},\\
\rho_U&=W+\tfrac12(G-yG_y)P,\\
J^\mu&=(nf'-G_yP/2)U^\mu-G S^\mu,\qquad \nabla_\mu J^\mu=0.
\end{aligned}
```

The would-be isotropic term $\mathcal L-n\mathcal L_n$ vanishes identically for this extension. The energy flux in the material rest frame is $-yG S_\mu$. Dropping this first-order flux gives the wrong velocity for gravitational growth.

## 2. A nonlinear dust branch and its boundary

Take any smooth irrotational geodesic dust solution of the Einstein equations, locally before crossing of the flow lines. Write its velocity covector as $U_\mu=-\partial_\mu\tau$ with $\tau$ proper time. Fix a constant $m>0$ and put

$$
\alpha=m\tau,\qquad n=\rho_{\rm dust}/\varepsilon(m).
$$

Then $y=m$, $S=0$, $T_{\mu\nu}=\rho_{\rm dust} U_\mu U_\nu$ and $J=f'(m)N$. Number and shift conservation hold. Choose comoving labels on one initial slice with volume form giving the required number density. This can be done locally by integrating the positive density along one coordinate and retaining the other two. Advect the labels with the dust. Conservation transports the required volume form. The diffeomorphism identity expresses the divergence of the stress as the scalar Euler equations times their four gradients. These gradients are independent, so all the scalar equations hold. This construction works for inhomogeneous flows and needs no FLRW approximation.

It also imports the loss of a single-valued velocity at shell crossing. An explicit zero-$`\Lambda`$ example in dimensionless units is

```math
ds^2=-dt^2+R_r^2\,dr^2+R^2d\Omega_2^2,\qquad
u=3-r-t,\qquad R=r u^{2/3}.
```

Where $r>0$ and $u>2r/3$, $R_r=u^{-1/3}(u-2r/3)>0$. The time component of the Einstein equation gives

$$
8\pi G_N\rho=\frac{\partial_r(R\dot R^2)}{R^2 R_r}
=\frac{4}{3u(u-2r/3)}.
$$

Radial and angular pressure vanish since $2R\ddot R+\dot R^2=0$ and its radial derivative vanishes. The mixed time-space component vanishes. The [replay](check.py) also computes the Ricci tensor directly from the metric. At $r=1$, $t\to4/3$ from below, the density diverges while $R$ stays positive. The aligned clock does not prevent that caustic. Continuation through crossing, velocity dispersion or a multiple-stream description would require an additional rule.

## 3. Linear perturbations split into two physical systems

Work around any smooth aligned solution above. Quantities multiplying perturbations below use the background $y=m$. Let $V$ be the future energy-frame velocity, defined by $`T^\mu{}_\nu V^\nu=-\rho_V V^\mu`$. To first order,

```math
V_\mu=U_\mu-\frac{mG}{W}S_\mu,\qquad
\delta\rho_V=\varepsilon(m)\,\delta n+mK\,\delta y,\qquad
T_{\mu\nu}=\rho_V V_\mu V_\nu+O(2).
```

Here $O(2)$ means terms of perturbative order two or higher. Conservation makes $V$ geodesic and gives $\nabla_\mu(\rho_V V^\mu)=0$ at this order. Neither a pressure perturbation nor an anisotropic stress appears. This conclusion holds also when the clock is perturbed.

Restrict to irrotational energy motion, including the scalar sector about FLRW. Let $V_\mu=-\partial_\mu\tau_V$ to first order. Define the relative clock reading $\pi=\alpha-m\tau_V$ and the spatial derivative $D_\mu$ orthogonal to $V$. Fix the additive zero of $\tau_V$ once. The background value of $\pi$ is zero, so its first variation and the rate perturbation $\delta y$ are gauge invariant. With a dot denoting $V^\mu\nabla_\mu$,

$$
\dot\pi=\delta y,\qquad
D_\mu\pi=\left(1-\frac{m^2G}{W}\right) S_\mu
=\frac{G}{K} S_\mu,\qquad
U_\mu-V_\mu=\frac{mK}{W}D_\mu\pi.
$$

The last equality in the middle is the role of the particular coupling. Subtract the conserved background charge per label from the shift current:

$$
J^\mu-f'(m)N^\mu=K\dot\pi V^\mu-G S^\mu
=-K\nabla^\mu\pi+O(2).
$$

It follows that

```math
\boxed{\quad \nabla_\mu(\bar n\nabla^\mu\pi)=0,\qquad
\delta G_{\mu\nu}^{\rm Einstein}+\Lambda\delta g_{\mu\nu}
=8\pi G_N\,\delta(\rho_V V_\mu V_\nu).\quad}
```

The first equation uses the **background** geometry and number density because the relative clock has no background gradient. It has the metric null cone. In four dimensions its wave operator is equivalently that of the conformal metric $`(\bar n/n_*)g`$ up to an overall multiplier, with $`n_*`$ a constant reference density. Thus the rate of amplitude change can depend on the dust even when the wavefront travels at light speed.

The split works in both directions. Given linear irrotational dust data and a solution $\pi$, set $\alpha=m\tau_V+\pi$ and reconstruct $U,n$ by the equations above. With $\beta=mK/W$ constant on the background,

```math
N^\mu=\frac{\rho_V}{\varepsilon(m)}V^\mu
       +\bar n\,\beta\,\nabla^\mu\pi+O(2).
```

This current is conserved by the two resulting equations. Local comoving labels exist as before. Shift conservation and the Einstein equations then imply the scalar equations. A metric-free relative wave is possible by setting the dust and metric perturbations to zero. It does require compensating motions of the labels.

## 4. The gravity test on an expanding background

Consider an FLRW background with dust and constant $\Lambda$ only. On slices of fixed energy-flow proper time define the comoving contrast $\Delta=\delta\rho_V/\bar\rho$ and the label contrast $\delta_N=\delta n/\bar n$. For scalar perturbations at nonzero spatial wave number these specify gauge-invariant comoving readings. The observable distinction is

```math
\boxed{\Delta=\delta_N+\beta\dot\pi,\qquad U_i-V_i=\beta\,\partial_i\pi.}
```

Let $\delta\Theta$ denote the perturbation of the expansion $\nabla_\mu V^\mu$ on these slices. Linearized dust conservation and the geodesic Raychaudhuri equation give

```math
\dot\Delta=-\delta\Theta,\qquad
\dot{\delta\Theta}+2H\delta\Theta+4\pi G_N\bar\rho\,\Delta=0.
```

Shear and vorticity enter Raychaudhuri quadratically around FLRW. Consequently the two equations for the independent scalar amplitudes are

```math
\boxed{
\ddot\Delta+2H\dot\Delta-4\pi G_N\bar\rho\,\Delta=0,\qquad
\ddot\pi_k+\frac{k^2}{a^2}\pi_k=0 .
}
```

Here $-\Delta_\gamma$ on the comoving spatial metric has eigenvalue $k^2$. The equations apply to allowed initial data obeying the Einstein constraints. They require no subhorizon approximation. A homogeneous shift of the time origin or a forbidden harmonic on a compact slice is not an extra density mode. In the clock equation $a^3K$ is constant, removing the usual $3H$ term.

For an expanding branch with early matter domination set $a_0=1$, $E(a)=H(a)/H_0$ and $E^2=\Omega_m a^{-3}+\Omega_K a^{-2}+\Omega_\Lambda$. Differentiating the Friedmann relation verifies that $H$ solves the density equation. Reduction of order gives the growing solution

$$
D_+(a)=\frac{5\Omega_m}{2}E(a)
 \int_0^a\frac{dx}{x^3 E(x)^3},\qquad D_+/a\to1\quad(a\to0).
$$

For $(\Omega_m,\Omega_K,\Omega_\Lambda)=(0.3,0,0.7)$ the [calculation](results.txt) gives $D_+(1)=0.77898102$ and $d\log D_+/d\log a=0.51279625$ today in that example. These are benchmark inputs. This construction has exactly the ordinary dust growth factor at linear order. Those measurements alone cannot identify its clock.

For spatially flat pure dust, $\Delta$ has solutions $a$ and $a^{-3/2}$. In conformal time $a\propto\eta^2$, the independent nonzero-$`k`$ clock solutions are

$$
\cos x+x\sin x,\qquad \sin x-x\cos x,\qquad x=k\eta .
$$

They solve $\pi''-2\pi'/\eta+k^2\pi=0$. Deep inside the horizon their phase amplitude grows as $a^{1/2}$ but the proper-time rate and physical spatial gradient amplitudes fall as $a^{-1/2}$. The growing phase amplitude by itself would give a misleading stability diagnosis.

## 5. A distinction an observer might seek

In a pure relative wave, $\Delta=0$ while $\delta_N=-\beta\dot\pi$. The label number density can vary without producing a first-order perturbation of the metric. A tracer of those labels can also move relative to the velocity inferred from the gravitational field. A separately imposed identification of galaxies with the labels would need testing.

For a more direct conditional test, let a weak light signal follow metric null geodesics. Place its emitter and receiver on material worldlines $U$ and compare its frequency against the local rate $y$. At exact alignment the usual scale-factor redshift is recovered because $y=m$ is constant. In a pure relative wave, let $\hat{\mathbf n}$ be the local photon travel direction in the energy frame. From the photon four-momentum $p$,

```math
\frac{-U\cdot p}{y}
=\frac{-V\cdot p}{m}(1-\mathcal D),\qquad
\mathcal D=\dot\pi/m+\beta\,\hat{\mathbf n}\cdot\mathbf D\pi .
```

The ratio of the emitted to received phase-normalized frequencies is therefore $(a_r/a_e)(1+\mathcal D_r-\mathcal D_e)$ at the actual endpoint events to first order. For a locally plane, short-wavelength clock wave, co-propagating and counter-propagating light give coefficients $1/m-\beta$ and $1/m+\beta$ multiplying $\dot\pi$. In particular the co-propagating endpoint perturbation cancels if $m^2K/W=1$. Reversing the photon direction isolates the velocity contribution at one event if equal energy-frame input frequencies are independently available. A source, comparison apparatus, wave excitation and calibration of the energy frame are additional inputs. This is a predicted relationship between such readings, not a claim about existing astronomy.

## 6. Where linear invisibility ends

Use physical spatial components in the energy frame. Through quadratic order the spatial stress of the relative wave is

```math
T^{(V)}_{ij}=\left(G-\frac{m^2G^2}{W}\right)S_iS_j+O(3)
=K D_i\pi D_j\pi+O(3).
```

The subtraction is the square of the energy flux divided by the background density. One can also isolate the excess energy above the advected number and the conserved shift charge. Write $n_V=-V\cdot N$ and $q_V=-V\cdot(J-f'(m)N)$. Then

$$
\rho_V-\varepsilon(m)n_V-mq_V
=\frac K2\left(\dot\pi^2+|\mathbf D\pi|^2\right)+O(3).
$$

To see this, the boost to the energy frame adds $m^2G^2P/(2W^2)$ to the relative factor $n_V/n$ and subtracts $m^2G^2P/W$ from $\rho_U$. Since $V\cdot S=-mGP/W+O(3)$, the charge becomes $q_V=n(f'(y)-f'(m))-G_yP/2-mG^2P/W+O(3)$. Substitute and use $1-m^2G/W=G/K$. The [replay](check.py) checks the exact boost numerically. The full second-order gravitational source also contains the advected number and charge perturbations.

For a comoving periodic box or closed slice in FLRW let $\mathcal E$ denote the displayed quadratic energy and average in comoving volume. Integration by parts gives

$$
\partial_t\langle\mathcal E\rangle+3H\langle\mathcal E\rangle
=-HK\langle|\mathbf D\pi|^2\rangle .
$$

An expanding background damps the rate and gradient energy on average. Short waves with averaged kinetic and gradient equipartition dilute as $a^{-4}$. This is a linear mode estimate. The vanishing pressure stiffness of dust, shell crossing, dilution of $K$, and possible changes of stability away from alignment exclude a claim of nonlinear stability.

## 7. Comparison and scope

The [R92 medium](../../R92/Medium/README.md) with its radiation-like term switched off has the same dust-like background scaling, yet a nonzero shear modulus and two finite longitudinal wave speeds. Here the material has no static shear restoring force. The zero-speed branch becomes gravitational dust growth, and a separate light-speed scalar cancels out of the linear source. The proper-time branch has $r=ma$ and $s=1$ in the [R92 drift convention](../../R92/Ward/README.md). Its zero stiffness places it at the boundary of the two-positive-speed theorem.

The analysis assumes the Einstein equation, a single regular matter stream, exact alignment of the background, and no other material sources in the growth equation. It supplies no initial perturbation spectrum, independent tracer dynamics, microscopic continuation past a caustic or evidence that this is the matter of our universe.

Run **python -B check.py** with NumPy. The replay differentiates the covariant density at tilted configurations, checks the boost and mode identities, differentiates the growth integral numerically and contracts the Ricci tensor of the collapsing patch. The full perturbative split is a written argument.
