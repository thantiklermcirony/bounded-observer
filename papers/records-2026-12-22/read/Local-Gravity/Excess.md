[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Excess.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Put the stress where the experiment is

[Guide](README.md) · [Previous sign test](../Clock-Tail/Turning.md) · [Preparation test](Mixtures.md) · [Field states](Fluctuations.md)

The previous quantum detector used one scale factor driven by the energy of an entire room. Here the metric can vary from place to place. A quantum excitation with **zero mean signal field** can still drive both the local clock and the Einstein equations. The construction makes a specific choice of gravitational source. It also exposes a reason why that choice cannot, by itself, describe every individual run.

## 1. Choice of law

Use signature $(-+++)$ and $D_g=-\Box_g$. Keep $T,\mathbf R$ classical, and initially keep the comparison field $S$ classical. The material clock difference at time seven is $Y=T-S/\sqrt2$. Quantize the species $U=(\psi,\chi_1,\chi_2,d)$. The first three are the signal and the two probes. The fourth is an uncoupled massless field used to match the initial gravitational data between preparations. It carries stress.

Let $Z=(T,\mathbf R)$ and use the [positive-square design](../Autonomous-Reader/Bound.md). Define a real symmetric matrix by
$$
 \tfrac12 U^\top A(Z)U=\tfrac12m^2|\chi-m^{-2}\mathbf g(T,\mathbf R)\psi|^2 .
$$
There is no $d$ term. On the actual background the quantum fields solve $(D_g+A)U=0$. Use the full canonical commutators and no spatial mode cutoff. For an actual state $\omega$ and a reference $`\omega_*`$ on this same field algebra, both Hadamard, put

```math
 C_{ij}(p,q)=\tfrac12(\omega-\omega_*)\{U_i(p),U_j(q)\}.
```

This smooth symmetric bisolution contains differences of full second moments, including displacements. Write $`[U_i U_j]_\Delta=C_{ij}(p,p)`$ and use derivatives on the two separate slots before coincidence.

**Source assumption.** Use the stress difference $t^\Delta_{\mu\nu}$ of the two states and the corresponding difference in the force on each controller. The common reference fluctuations are removed from the source by hypothesis. This two-state law requires specified initial reference data. It does not follow from the freedom to add local curvature counterterms in a one-state theory. It is also different from comparing solutions on two different metrics.

With canonical scalar stresses $t[Z,S]$ and contraction of species indices understood, the equations are

```math
\begin{aligned}
 t^\Delta_{\mu\nu}&=[\nabla_\mu U\cdot\nabla_\nu U]_\Delta
 -\tfrac12 g_{\mu\nu}[(\nabla U)^2+U^\top A U]_\Delta,\\
 D_g Z^a&=-\tfrac12\mathrm{tr}(A_{,a}C(p,p)),\qquad D_g S=0,\\
 G_{\mu\nu}&=8\pi G\,(t[Z,S]_{\mu\nu}+t^\Delta_{\mu\nu}).
\end{aligned} \tag{1}
```

The same subtraction is essential on both right-hand sides. The first divergence is $-\tfrac12\mathrm{tr}(A_{,a}C)\nabla_\nu Z^a$ by differentiating the smooth bisolution and using the equations in both slots. The controller divergence is its negative. Their sum vanishes pointwise.

## 2. Exact local reduction of the chosen state difference

For smooth solutions $u_\alpha$ of $(D_g+A)u_\alpha=0$ and signs $\epsilon_\alpha=\pm1$, suppose the initial difference data factor as
$$
 C(p,q)=\sum_\alpha\epsilon_\alpha u_\alpha(p)u_\alpha(q)^\top .
$$
This means all four position and normal derivative data on the product of initial slices. The expression propagates exactly by uniqueness in the two slots. In (1) the stress and controller force become sums of the corresponding classical expressions with weights $\epsilon_\alpha$. Only realizable differences of states are allowed. The signed decomposition alone would not ensure that condition.

For positive weights with the data below the resulting equations are an ordinary finite Einstein–scalar system. The harmonic reduction has the common metric wave principal symbol. The gauge constraints propagate by the divergence identity. The [local comparison estimates](../Clock-Tail/Curvature.md) apply when these classical representatives have the stipulated local Cauchy data. The restriction is on the state difference. It predicts the same gravitational response as classical representatives in this class.

## 3. Matched initial gravity for different quantum inputs

Choose $x>0$. On the initially flat spatial slice let $f$ be a radial smooth compact plateau equal to one out to radius 24. Take a smooth $b$ supported strictly between radii 21 and 23 with $\int f b=1$. For each of the signal and the idle species take two real mode solutions $F,B$ with initial position and normal velocity

```math
 F=(xf/\sqrt\eta,0),\qquad B=(0,\sqrt\eta\, b/x),\qquad
 \sigma(F,B)=\int (F\,\partial_n B-B\,\partial_n F)=1 .
```

Here $\eta=L^{-2}$ is the normalized quantum scale as in [Scale](../Clock-Tail/Scale.md). Use the same Cauchy shapes in each species. Subsequently the signal mode can populate the probes, while the idle field remains free. Choose a reference with the selected modes in their independent oscillator vacua and a Hadamard complement. The contribution of a selected pair to the field is $\sqrt\eta(F Q+B P)$ with $[Q,P]=i$. The symplectic projection construction in [Fluctuations](Fluctuations.md) leaves the full field commutator intact. The vacuum of the selected pair need not minimize the physical energy. Its fluctuations can be substantial.

Use the three initial states
$$
 |n,2-n\rangle,\qquad n=0,1,2,
$$
in the signal and idle modes, with the same complement. Both mean fields vanish. For a number state the two quadrature variances exceed their vacuum values by the occupation and the symmetric covariance vanishes. Thus the contribution to $C$ of one such mode is $\eta n(F\otimes F+B\otimes B)$ with its own occupation. The stress is that of two real representatives multiplied in amplitude by $\sqrt{\eta n}$. In particular the signal representative on the plateau has height $`\sqrt n\,x`$. The partner with initial derivative $b$ is outside the causal past of the experiment. No real positive-frequency assumption on a compact plateau in a preassigned vacuum is needed. The choice of reference is part of the construction.

Initially the total extra energy density in (1) is
$$
 \rho=x^2|\nabla f|^2+\frac{\eta^2}{x^2} b^2 .
$$
It is the **same pointwise** for all three states, since the total occupation is two. The initial momentum density is zero. The Hamiltonian and momentum constraints on the initial slice are therefore solved with identical extrinsic curvature using [the spherical formula](../Clock-Tail/Curvature.md). The two clock slopes are $1,\sqrt2$ and the three rod slopes are one. On the central plateau the initial geometry has exactly the unperturbed expansion $H$ with $H^2=8\pi G$ in normalized units.

One can use the same initial quantum reference for all three cases. At and before the initial surface the control function and all its derivatives vanish. The signal and idle species are then identical massless systems, and their summed source agrees for the three preparations in a common short past. The remaining backgrounds can be chosen there once, with a Hadamard state propagated to the initial surface, and then the same smooth mode splitting performed. The future reference is propagated **on each actual future background**. No future solution is chosen to set the past. All claims are on the development of the required patch. The data can be extended for field quantization outside its domain using common smooth past extensions. The constraints and evolution of the experiment require only the domain of dependence.

## 4. The response is driven by a second moment

For all the readouts considered through time eight, the idle representative is constant and its stress is zero in the relevant domain. The other idle solution and the signal's second real solution vanish there. The remaining signal, probes and geometry obey precisely the [time-seven classical equations](../Clock-Tail/Turning.md) at amplitude $`\sqrt n\,x`$. The same is true for a diagonal mixture with $n$ replaced by its mean $u$. At $u=0$ the difference vanishes identically. With $0\le u\le2$ one has uniformly
$$
 \frac{8\pi Y_u(s)}{H^3 x^2}
 =u\left[I-(s+1.5)E_0+O(H+2x^2/H)\right]. \tag{2}
$$
The limit takes $H$ positive and small and $x^2/H\to0$. For $n=1$ or $2$ the earlier sign decision thus survives a quantum excitation even though the mean signal and the probe means vanish. A nonzero classical probe mean from the previous experiment cannot be attributed to these states. Their signal is in the variance.

The sign can be read at the centre using the calibrated classical labels. To avoid an isolated value, fix a smooth nonnegative weight of unit mass in the material tube $`6.9<T<7.1,\ |\mathbf R|<0.1`$, symmetric in time about seven. Its average has the same limiting coefficient at seven because the leading expression is affine in $s$ and independent of position. A local physical bit is discussed in [Fluid](Fluid.md). For a fixed tolerance one can add that material with sufficiently small density to the classical controller sector of (1). The switch source still uses the propagated differences, and the mode representation for the finite-rank states still reduces the matter equations to local fields. The initial background density and expansion then include the readout material. Choose that density only after fixing a strict margin in (2).

## 5. A quantum comparison clock, and what this does not fix

In the unloaded comparison one may also use an independent, free, massless quantum $S$, displacing a reference by the classical solution $S_0$ with initial normal slope $\sqrt2$. The two-state law then gives precisely its classical stress. In the central experiment its mean is $`\sqrt2\,\tau`$ in harmonic coordinates. For a smooth spacetime sample defined by $T,\mathbf R$ the variance of the normalized passive reading is $\eta$ times the fixed reference variance, including the factor $1/2$ when normalized by slope. The controller labels are classical in this version. The passive sector is decoupled except through the metric.

At fixed $H,x$ and the finite set of preparations, the geometries of the relevant patch are independent of $\eta$. The partner data outside the patch cannot reach it. Take common local passive initial data with a fixed finite smeared variance on these backgrounds, adjusting only the overall quantum normalization. Choose $\eta$ small compared with the squared clock margin divided by this variance. Chebyshev's inequality makes the passive noise as small as desired in the two-state prediction. Restoring the radius as in [Scale](../Clock-Tail/Scale.md) requires increasing the physical apparatus size at fixed normalized gravity. This choice does not suppress the intrinsic fluctuations of the highly prepared signal mode. The fluid readout using a *classical* $S$ and this quantum passive comparison are two alternatives. The latter assumes access to a final field smear.

The semiclassical mean prescription looks capable of distinguishing states with almost no error. [The single-run test](Mixtures.md) shows why that capability is a problem. In particular the fluid and clock constructions establish consistency of their local differential equations. They do not establish that these equations, regarded as a rule for the statistics of one apparatus, respect preparation mixtures or the local quantum information bound.
