[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Loading/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How heavily can the reader load its own universe?

[R107](../README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R107/Loading/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Loading/results.txt)

**The signal survives the weight of its source in a specified classical model.** A finite ball of electric fields and clock material can sit inside exact, spatially nonuniform Einstein initial data. The central experiment sees a homogeneous solution for its entire reading interval. Both contributions to the stress are included. The three electric fields give a signed reading above $0.785d$ on the expanding history and below $0.00102d$ in absolute value on the proposed turning history. Here $d$ is their common electric amplitude at the central mark. These bounds allow small timing errors and a time-dependent load pressure.

The two gravitational results have different scope. The Einstein calculation includes the local constraints. The turning calculation assumes a homogeneous effective equation. The noise calculation concerns an ideal observable of free fields on these backgrounds. An instrument that disturbs the fields must account for its additional stress and noise.

## 1. The two histories with matter included

Use $6\pi G_{\rm N}=c=\hbar=1$. Let $A>0$ set the curvature time, $\tau$ be comoving proper time and $t=\tau/A$. Normalize the relative spatial scale $R(0)=1$ and write $v=R^3$, $H=\dot R/R$ with a dot in proper time and prime in $t$. The spatial metric in the observational region is $R^2 d\mathbf x^2$. We compare

$$
H^2=\frac49 \rho(1-\kappa A^2\rho),\qquad
\kappa=0\ \text{for E},\qquad \kappa=1\ \text{for B}.
$$

E is expanding. B is a smooth contraction to $A^2\rho=1$ at the mark followed immediately by expansion. The no-wait choice matters. Without loading the two profiles are $v_E=1+4t$ and $v_B=\sqrt{1+4t^2}$. Varying $A$ changes the absolute density of the experiment and the critical density of the B hypothesis. It is a family of physical preparations, not evidence that a given universe can change its critical density.

Keep a separately conserved homogeneous massless scalar of density $D/(A^2v^2)$. Give the apparatus nonnegative total density $\rho_l$ and isotropic pressure $p_l$ satisfying $0\le p_l\le\rho_l$ and local conservation $\dot\rho_l=-3H(\rho_l+p_l)$. Label its contribution by

$$
U=A^2 v^2\rho_l,\qquad U(1)=e,\quad 0\le e\le 0.01 .
$$

Use $D=4-e+\zeta$ for E, $0\le\zeta\le e$. The two endpoints keep either the central expansion fixed or the original scalar density fixed. B uses $D=1-e$ to centre the turn at $v=1$. This anchoring is explicit. A given preparation need not deliver it.

One exact classical example is a neutral comoving dust standard and three independent Maxwell fields, each with physical electric amplitude $d/R^2$ along a different coordinate axis and zero magnetic field. The sum of the three electric stresses gives pressure one third of their energy density. Each field separately would be anisotropic. With central dust density $m/A^2$ and radiation density $r/A^2$,

$$
r=3A^2d^2/2,\qquad U=mv+rv^{2/3},\qquad e=m+r .
$$

The hypotheses also allow extra positive material in the load with changing pressure. The measured Maxwell mean must still evolve freely. In particular the bounds on geometry do not control arbitrary changes to the electric readout.

## 2. Nonlinear error bounds, including asymmetric loading

On each monotone branch $dU/dv=(1-p_l/\rho_l)U/v$, with the zero-load case understood separately. Consequently $0\le dU/dv\le U/v$. For $v\ge1$ one has $e\le U\le ev$ and for $v\le1$ one has $ev\le U\le e$. These estimates hold independently on the two sides of the B turn. There is no assumption that the same pressure is attained at the same volume on the two sides.

Set $S=D+U$. The exact reduced equation is

$$
(v')^2=4 S(1-\kappa S/v^2).
$$

**E.** On $|t|\le0.102$ put $c_E=2\sqrt{4+\zeta}$. Then

$$
0\le v_E(t)-(1+c_E t)\le e t^2/0.59 .
$$

Indeed $`v''=2\,dU/dv`$ is between zero and $2e/0.59$ as long as $`0.59<v<1.42`$. Integrating twice from the mark gives the displayed inequality on either side. Since $`1-2\sqrt{4.01}\,0.102>0.59`$ and the corresponding upper estimate is below 1.42, no first exit is possible.

**B.** Starting at the turn and moving away on either branch put $z=\sqrt{v^2-1}$. Then

$$
\left(\frac{dz}{d|t|}\right)^2=4 S\left(1-\frac{S-1}{v^2-1}\right).
$$

For $`1<v<1.1`$ we have $0\le S-1\le e(v-1)$, and $`v^2-1<S`$. The right side lies between $4(1-e/2)$ and 4. Integrating from the turn proves

$$
0\le 1+4t^2-v_B(t)^2\le 2 e t^2.
$$

The upper estimate on $v$ stays below 1.1 throughout the same interval. This comparison avoids dividing by the expansion at its zero.

For both models these bounds imply

```math
0.59<v<1.42,\qquad |A H|<2.3,\qquad |A^2\dot H|<16,\qquad
R_{\max}/R_{\min}<1.5 .
```

For the derivative, use $\dot H=-(2/3)(\rho+p)(1-2\kappa A^2\rho)$ away from the turn and take the limit on a smooth join. In E, $A^2\rho\le(4+0.01\cdot1.42)/0.59^2$. In B it is at most one. Piecewise regular stresses with the bounds almost everywhere suffice for the integral estimates.

## 3. One proper-time comparison

The clock may centre its window at $t_0$ with $|t_0|\le0.001$ and use a common half-duration $b$ between 0.099 and 0.101 in units of $A$. This allows an offset and a constant rate error. It does not cover unrestricted jitter or gain variation. Define $p(y)=30y^2(1-y)^2$ for $0\le y\le1$, zero outside. Its integral is one and its mean is $1/2$. The signed mean of the sum of the three proper electric components is

$$
\mu=3d\int_0^1p(y)
\left[v(t_0-by)^{-2/3}-v(t_0+by)^{-2/3}\right]dy .
$$

For E, replace $v$ by its central tangent first. Factor out $1+c_Et_0$ and keep the first odd term of the binomial difference. The other odd terms have the same sign. For a lower bound the upward displacement of the actual volume costs only on the early side. The derivative magnitude of $v^{-2/3}$ is at most $(2/3)0.59^{-5/3}$ there. Thus

$$
\mu_E/d\ge
\frac{2 c_E b}{(1+c_Et_0)^{5/3}}
-\frac{2e(0.102)^2}{0.59^{8/3}}>0.785 .
$$

For B use $v^{-2/3}=(v^2)^{-1/3}$, with derivative magnitude at most $1/3$ in the squared volume. The two squared volumes differ by at most $16|t_0|by+2e(0.102)^2$. The error in section 2 has a single sign on both branches, so it enters only once. Hence

$$
|\mu_B|/d\le 8|t_0|b+2e(0.102)^2<0.00102 .
$$

Exact symmetry is unnecessary. For example the replay uses a second material component with $p/\rho=(1+\sin(23t))/2$. Its central B mean is small and nonzero even at zero timing error. This pressure profile is a mathematical stress test, without an autonomous implementation.

### Conditional noise comparison

Assume free Maxwell fluctuations with conformal vacuum covariance in the measured region. Take a coherent displacement giving the classical means. A single signed quadrature is being tested. Neither a quantum state of gravity nor its response to vacuum fluctuations is included. Let $T=bA$, $\tau_0=At_0$ and

$$
f(\tau)=\frac1T\left[p((\tau_0-\tau)/T)-p((\tau-\tau_0)/T)\right].
$$

With $du=d\tau/R$, the conformal weight is $h(u)=f(\tau)/R$. Summing the transverse projectors of the three independent fields gives trace two. With Fourier transform $\widehat h(k)=\int e^{iku}h(u)du$, the continuum variance at the centre is

```math
\mathrm{Var}=\frac1{2\pi^2}\int_0^\infty k^3|\widehat h(k)|^2dk
\le\frac{\|h'\|_2\|h''\|_2}{2\pi}.
```

Here the two derivatives use $u$. The inequality follows from Cauchy–Schwarz and Parseval. Any fixed, nonnegative, unit-integral comoving spatial averaging kernel supported in the same region preserves the mean and has Fourier multiplier of magnitude at most one. This is a statement about the smeared observable. Delivering a spatially distributed measurement to one reader is an extra operation.

Use $h'=\dot f-Hf$, $h''=R(\ddot f-H\dot f-\dot Hf)$, and the squared proper-time norms $20/(7T),240/(7T^3),1440/T^5$ of $f,\dot f,\ddot f$. Both $f$ and $\dot f$ vanish at the joins. Section 2 gives

$$
A^4\mathrm{Var}\le
\frac{\sqrt{1.5}}{2\pi}
(B_1+2.3B_0)(B_2+2.3B_1+16B_0)<501000 ,
$$

where $B_0^2=20/(7b)$, $B_1^2=240/(7b^3)$ and $B_2^2=1440/b^5$.

With **the same known** $d$ at the mark, the threshold $0.393d$ has margin greater than $0.39d$ under both hypotheses. Thus $0.39 A^2d>2.58\sqrt{501000}$ suffices for ideal Gaussian error below 0.005 on either history in one measurement. For $m=r=0.005$ and $A=10^5$, $d=\sqrt{1/300}/A$ and the tail bound is below 0.00074. This is a conditional distribution for an ideal observable. The finite clock test in section 5 gives a separate reason to question a small instrument at this scale.

More generally the example works because fixed load fraction means $d\propto A^{-1}$ while the vacuum standard deviation scales as $A^{-2}$. One can even choose $d=C/A^2$ for fixed sufficiently large $C$. Then the radiation fraction $3C^2/(2A^2)$ tends to zero at fixed guaranteed signal relative to vacuum noise.

### A bound for a curvature response

A different pointlike phase protocol can depend on the geometry through $S_{\rm curv}=-dh/dy-h^2/2$, with $y=\tau/T$, $T=A/10$ and $h=TH$. Compare the loaded metric at the same proper time to its unloaded counterpart. The tangent bounds give $|\Delta v|\le0.07e$ on E, using $c_E-4\le e/2$, and $|\Delta v|\le0.011e$ on B. For either density or pressure, on E the absolute difference after multiplication by $A^2$ is bounded by

$$
\left[\frac{2.42}{0.59^2}+\frac{8(0.07)}{0.59^3}\right]e <10e .
$$

The first term counts both the changed scalar coefficient and the added material. The second counts the changed volume in the reference term. On B one has $v\ge1$, giving $(2.42+2\cdot0.011)e<2.5e$. The two Friedmann equations and their derivative laws now imply

$$
|\Delta S_{\rm curv}|\le0.16e .
$$

Indeed on E the change in $A^2\dot H$ is at most $40e/3$ and that in $A^2H^2$ at most $40e/9$. On B the respective bounds are $10e$ and $10e/9$ since both scaled densities lie in $[0,1]$.

For a phase term $`(280/\pi)\int_{-1}^1 F(y)^2 S_{\rm curv}(y)\,dy`$ with $|F|\le1$, the loading error is therefore below $29e$ radians for positive $e$. A homogeneous fraction $10^{-4}$ costs at most 0.0029 radians in this term. This estimate does not cover finite-radius corrections involving higher derivatives, anisotropic emitted radiation or interactions that change the scalar charge. A small peak energy density alone does not control those derivatives.

## 4. A finite source in exact inhomogeneous Einstein data

The uniform electric and material densities need only occupy a finite region of the **central slice**. Here is a construction with positive extra density and no compensating negative source. Use the dust and Maxwell example of section 1. Work in physical Cartesian coordinates at $\tau=0$ with flat spatial metric, radial distance $r_s=|\mathbf x|$ and $r_0=0.14 A$. Choose a nonincreasing smooth cutoff $\chi(r_s/r_0)$, one to radius $r_0$, zero from $2r_0$ out, and $|d\chi/d(r_s/r_0)|\le2$.

Take spatially constant scalar value with normal derivative $\sqrt{2D}/A$ for the canonical scalar action $-(\nabla\phi)^2/2$. Use dust at rest with initial energy density $m\chi/A^2$. Give each Maxwell field zero magnetic data and divergence-free electric data

```math
\mathbf E_j=\nabla\times\left[\frac d2\chi\,(\mathbf e_j\times\mathbf x)\right]
=d\left[\chi\mathbf e_j+\tfrac12 r_s\partial_{r_s}\chi
(\mathbf e_j-\mathbf n n_j)\right],\quad
\mathbf n=\mathbf x/r_s .
```

Use the constant interior limit at the origin. The three electric components form a matrix with radial eigenvalue $d\chi$ and two transverse eigenvalues $d\lambda$, $\lambda=\chi+r_s\partial_{r_s}\chi/2$. Thus the energy density is radial and the normal momentum density is zero even in the transition shell. The excess over the uniform scalar is

$$
\delta\rho=\frac{m\chi+(r/3)(\chi^2+2\lambda^2)}{A^2},\qquad
0\le\delta\rho\le3e/A^2 ,
$$

where $r$ is the central radiation coefficient and $|\lambda|\le2$. The shell generally has anisotropic stress. It need not obey the homogeneous evolution formulas.

### Solve both gravitational constraints

On this slice use the sign convention $K_{ij}=-\mathcal L_{\rm normal}g_{ij}/2$ for the spatial metric. Choose the radial and tangential eigenvalues of $`K^i{}_j`$ to be $-a_s,-b_s,-b_s$, where

$$
b_s(r_s)^2=\frac4{3r_s^3}\int_0^{r_s}\rho(\xi)\xi^2d\xi,\qquad
b_s>0,\qquad a_s=b_s+r_s\partial_{r_s}b_s .
$$

The momentum constraint is $2[\partial_{r_s}b_s+(b_s-a_s)/r_s]=0$. The Hamiltonian constraint reduces to

$$
4a_s b_s+2b_s^2=\frac2{r_s^2}\partial_{r_s}(r_s^3 b_s^2)=\frac83\rho=16\pi G_{\rm N}\rho .
$$

Both hold pointwise. The centre is regular and isotropic. The exterior expansion has a decaying tail even though the apparatus sources end at $2r_0$. Simply truncating the gravitational data as well would miss this part of the constraint. Taking $\zeta=e$ keeps the original scalar density everywhere and adds the entire apparatus energy.

### Which part of the solution is protected?

Within the inner ball all data agree exactly with the loaded homogeneous solution. In a smooth causal Einstein–matter development, uniqueness in the domain of dependence makes the central spacetime agree **exactly** there. At the largest sampled time, the comoving distance from the central slice is bounded by

$$
\left|\int_0^\tau\frac{d\tau'}{R(\tau')}\right|
\le \frac{0.102 A}{0.59^{1/3}}<0.122 A .
$$

The full tube of comoving radius $0.01 A$ around the central reader therefore fits. This argument applies in both time directions. It is an initial-data existence construction centred at the mark. A protocol to arrange those Cauchy data from the past is a further task.

For the causal local evolution framework see [Choquet-Bruhat and Friedrich, theorems 2.1 and 3.1](https://arxiv.org/pdf/gr-qc/0605096#page=11) on dust and Maxwell fields. Here the dust is uncharged. Multiple Maxwell species add wave blocks. A free massless scalar in wave coordinates adds a wave equation with metric principal part and stress algebraic in its first derivatives. We use the causal smooth branch prior to dust crossing. The exact homogeneous solution itself supplies the interior development in the indicated diamond. No regular evolution of the distant shell for all time is asserted. The construction does not give B initial constraints or B locality.

The inhomogeneous data and their protected interior are **classical**. A Gaussian quantum comparison on this interior additionally assumes the appropriate restriction of a conformal vacuum state there. The shell construction fixes the classical displacement and does not determine a global quantum state.

## 5. A local standard and the cost of concentrating it

A simple rest standard is a phase carried by a neutral dust flow. Write $J^\mu$ for a conserved timelike vector density and $|J|=\sqrt{-g_{\mu\nu}J^\mu J^\nu}$. For positive action $I$ and frequency $\omega$ use the current action

```math
\int d^4x\,[J^\mu(\partial_\mu\alpha+I\partial_\mu\theta)-|J|\omega I] .
```

Varying $\alpha,\theta,I$ gives conservation of $J^\mu$, advection of $I$, and $U^\mu\partial_\mu\theta=\omega$ with $U^\mu=J^\mu/|J|$ in material. The metric stress is pressureless, of density $\omega I |J|/\sqrt{-g}$. The current equation $\partial_\mu\alpha+I\partial_\mu\theta+\omega I U_\mu=0$ holds for $\alpha$ constant and $\theta=\omega\tau$ along the synchronized normal dust congruence before crossings. This is a choice of material frequency and synchronization. For the variational framework see [Brown, section VI](https://arxiv.org/pdf/gr-qc/9304026#page=35).

The reader may occupy a smaller region by giving that portion of the dust the clock label. The rest can be ordinary dust on the same trajectories. Split the density with a smooth spatial partition advected by the flow. The stress sum and geometry are unchanged. This obtains a local proper-time standard with accounted energy. It does not implement the field measurement.

### A geometric localization bound

Let $E_l(r_s)=4\pi\int_0^{r_s}\delta\rho(\xi)\xi^2d\xi$. In these spatially flat radial data the exact excess in squared tangential expansion times radius squared is

$$
r_s^2(b_s^2-b_{\rm bg}^2)=\frac{E_l(r_s)}{3\pi r_s}
=\frac{2G_{\rm N}E_l(r_s)}{r_s},\qquad b_{\rm bg}^2=4D/(9A^2).
$$

For the cutoff above, this is bounded by $(4/3)e(0.28)^2<0.00105$ inside the outer edge and decreases outside it. More generally, for these data with nonnegative radial excess, demanding $b_s/b_{\rm bg}\le1+\epsilon$ at the edge of a concentrated energy $E_l$ requires

$$
r_s^3\ \ge\ \frac{3E_l A^2}{4\pi D(2\epsilon+\epsilon^2)} .
$$

Small excess compactness and small **relative change of the expansion** are different requirements. In particular, energy proportional to $1/A$ still needs radius of order $A^{1/3}$ or larger to leave the relative expansion perturbation bounded in this class. This is a gravitational cost for the chosen radial data, not a general collapse criterion or a minimum length in nature.

### A quantum clock check

Suppose the small clock must distinguish two equal-prior times separated by $\Delta\tau$ with error at most $\delta$. Assume isolated time translation generated by a fixed nonnegative Hamiltonian, with mean energy $\bar E$ above the ground state. For a pure state or a purification let $C$ be its overlap with the translated state. Necessarily $|C|\le2\sqrt{\delta(1-\delta)}$ by the pure-state optimum and monotonicity under discarding the purifying system. The inequality $\cos z\ge1-2(z+\sin z)/\pi$ for $z\ge0$ gives

```math
\bar E\Delta\tau\ge\pi/2-(\pi/2)\mathrm{Re}\, C+\mathrm{Im}\, C
\ge\pi/2-2\sqrt{1+\pi^2/4}\sqrt{\delta(1-\delta)} .
```

This is the [Margolus–Levitin overlap argument, equation 8](https://arxiv.org/pdf/quant-ph/9710043#page=4). For $\delta=0.005$ the product exceeds 1.30. If the full excitation energy must fit within the allocated central dust density $m/A^2$ and radius $\lambda A$, the budget at the mark is $4\pi m\lambda^3 A/3$. No import of outside energy is included.

For $m=0.005$, $\lambda=0.001$ and $\Delta\tau=0.001 A$, compare to a separate 256-level benchmark. A uniform superposition of energies $2\pi j/(256\Delta\tau)$ for $0\le j<256$ has orthogonal translates at the 256 successive grid times by the finite geometric sum. Its mean energy is $\pi(1-1/256)/\Delta\tau$.

| $A$ | Dust energy in clock ball | Necessary binary energy, approximately | 256-tick mean |
|---:|---:|---:|---:|
| $10^5$ | $`2.09\,10^{-6}`$ | $0.01308$ | $0.03129$ |
| $`2\,10^7`$ | $0.000419$ | $0.0000654$ | $0.0001565$ |

In the first case the free-field signal clears the ideal noise threshold while the proposed small clock fails its energy budget. In the second case even the 256-tick mean fits. That comparison says nothing about errors between grid times, energy fluctuations, communications, a battery or a readout interaction. It does not establish that this quantum clock has the stress of the classical dust. The binary discrimination requirement itself is an extra performance target, not a necessity theorem for every signed measurement.

## 6. A longer comparison without a known central mark

The same inequalities apply to a three-sample protocol on a wider family of histories. Here $t=\tau/A$ starts at the **first sample**, and $-1/16\le t\le3$. Use the unloaded templates

$$
v_{E,0}=1+u t,\qquad
v_{B,0}=\sqrt{\frac{1+Y(t)^2}{1+Y(0)^2}},\quad
Y=w+j(t-1),\qquad 1\le u\le4,\quad |w|\le3,\quad 2\le j\le3 .
$$

These are a separate set of parameter choices. For E take $D=u^2/4$ and add an apparatus load $e\le10^{-5}$ in units $A^{-2}$ at the first sample, without decreasing the scalar density. For B take critical density $\lambda^{-2}$ with $\lambda=2A/j$, and define $e\le10^{-5}$ **relative to the critical density at the actual turn**. Keep the turn at the zero of $Y$ in the comparison. On each branch impose the same separate conservation and pressure bounds as in section 1. The detector response is assumed proportional to $v^{-2/3}$.

**E.** The initial slope increases by at most $2e/u$. The tangent bound gives
$$
|v_E-(1+ut)|\le 2e|t|+ e t^2/0.74 .
$$
For negative times the initial tangent stays above 0.74. For positive times the volume stays above one. Hence the absolute relative error in the electric amplitude is below $0.00013$ throughout. For positive times use $(2/3)(6+9/0.74)e$ as a bound. For negative times the volume error is below $0.131e$ while the reference volume is at least 0.75.

This E estimate also admits the finite-shell realization of section 4 for dust and electric fields. Use radius $r_0=3.5A$. The past and future conformal distances from the initial data are at most $0.070A$ and $3A$ respectively. The excess compactness is below 0.00066. This is a large prepared region, potentially extending beyond the initial Hubble radius. It is a domain of dependence argument and supplies no mechanism for one late local command to arrange that entire region.

**B.** Use $v_b$ for the volume divided by its value at the turn. Set $\xi=\sqrt{v_b^2-1}$, $S=\lambda^2 \rho v_b^2$. The branch equation in $|Y|$ is now
$$
\left(\frac{d\xi}{d|Y|}\right)^2=S\left(1-\frac{S-1}{v_b^2-1}\right).
$$
While $v_b\le11$, $0\le S-1\le e(v_b-1)$ places this derivative squared between $1-e/2$ and $1+10e$. Integrating from $Y=0$ and using $|Y|\le9$ keeps $v_b<11$ by a first-exit argument. Thus
$$
1-e/2\le \frac{v_b^2}{1+Y^2}\le1+10e .
$$
After normalizing the amplitude at the first sample, the relative error is bounded by $[(1+10e)/(1-e/2)]^{1/3}-1<0.000036$. This allows asymmetric pressure on the two sides. If the turn lies outside the observed interval, the load assumptions must hold all the way back or forward to it. Neither this estimate nor the E bound includes additional scattering, detector anisotropy, switching radiation or force noise.

## Replay and limits

Run **python check.py** with Python 3 and NumPy. The [output](../../../../papers/observation-2026-12-24/Inside-R107/Loading/results.txt) checks the analytic constants and 18 cases at two integration resolutions. It evolves the expansion and continuity equations without dividing by the expansion at the turn. The radial check integrates the shell energy, finite-differences the expansion and tests the constraint at 501 radii using the twice continuously differentiable quintic cutoff $1-10u^3+15u^4-6u^5$ for $u=r_s/r_0-1$ clipped to $[0,1]$. A smooth cutoff with the stated derivative bound can be made by slightly compressing that transition and mollifying. The calculation also checks orthogonality of the example clock ticks.

The controlled quantities are classical loading, the initial gravitational constraints, and an ideal observable's noise under a specified field state. Turning those into a reliable stored result still requires a local coupling, a clock with adequate timing performance, and an account of the energy and field disturbances of the complete measurement.
