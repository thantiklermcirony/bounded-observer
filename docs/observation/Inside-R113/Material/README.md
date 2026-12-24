[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Material/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two clocks driven by the density of their own material

[R113](../README.md) · [Parent field equations](../../Inside-R112/Equations/README.md) · [Algebra](../../../../papers/observation-2026-12-24/Inside-R113/Material/check.py) · [Replay](../../../../papers/observation-2026-12-24/Inside-R113/Material/results.txt)

**A local fluid can start, stop and keep two phase records without a prescribed time switch.** Expansion reduces its proper number density. The two clocks respond to that density at different rates, and the same interaction produces positive pressure. The full pressure enters the gravitational evolution. Each clock has a finite, positive-energy realization when its share of the rest energy is included. No second system cancels an interaction.

The result assumes classical gravity sourced by the expected stress of a continuum carrying quantum registers. The pressure is real in the model. The expectation prescription, continuum limit, state preparation and final measurement are physical assumptions.

## 1. Local law and calibration

Use the geometry, scalar matter and launch in the [field calculation](../../Inside-R112/Equations/README.md). Replace its dust. Write $V=abc$ for the volume per coordinate cell and $\theta=\dot V/V$. The parameters below use $\epsilon$ for the load fraction called $b$ in the clock specification. Here $b$ is a metric scale. Let $D$ denote the dimension of each register and $D_{\rm w}=\eta W/a^2$ the independent wave term.

Let $n$ be the proper number density of *pairs* of registers, $v^\mu$ their common unit velocity and $`n_*`$ a fixed calibration density. The local argument is

```math
s=-\log(n/n_*),\qquad w_1=1/20,\quad w_2=23/200,\quad
f_j(s)=(1-s/w_j)_+^2.
```

The initial material has $`n=n_*`$. Number conservation in the homogeneous solution gives $`Vn=N=6n_*`$, so $s=\log(V/6)$ there. A material element never needs the spatial volume, a distant ruler or the gravitational equations to compute its rate.

In units $\hbar=1$, choose $D\ge2$ and two commuting number operators $M_j$ with levels $0,\ldots,D-1$. The joint proper Hamiltonian, per pair, is

$$
H(s)=m_0 I+2\pi\sum_{j=1}^2 f_j(s)M_j,\qquad
\epsilon=1/4096,\quad \mu=10^{-3},\qquad
N=\frac{\mu\epsilon}{\pi(D-1)},\quad
m_0=\frac{\pi(D-1)(1-2\epsilon)}{\epsilon}.
$$

Each register may take half of $m_0$. Start with independent uniform amplitudes $1/\sqrt D$ in each level, or independent packets with probabilities symmetric under $m\mapsto D-1-m$. All populations are constants along a material curve. In either preparation $\langle M_j\rangle=(D-1)/2$. Apart from a common phase, level $m$ in register $j$ acquires the multiplier $\exp(-2\pi i m I_j)$ with

```math
 I_j(t)=\int_0^t f_j(s(t'))\,dt'.
```

The registers store cycles modulo one. At zero rate the corresponding levels are degenerate and all their relative phases are stationary. The energy per coordinate cell is exactly

$$
u(s)=N\langle H\rangle
 =\mu[1-2\epsilon+\epsilon(f_1+f_2)].
$$

More generally replace $f_j$ by $\lambda_j f_j$ with $\lambda_j=2\langle M_j\rangle/(D-1)\in[0,2]$. This covers every fixed level pair and every initial population distribution. Energy and pressure depend on these populations, whereas phase resolution depends also on coherence.

## 2. Why the clocks exert pressure

Use three comoving scalar labels $A^i$. Pull back a positive number three-form from label space and dualize with the alternating symbol to obtain a conserved vector density $J^\mu$. In a region of timelike current and regular labels,

```math
\partial_\mu J^\mu=0,\qquad
J^\mu=\sqrt{-g}\,n v^\mu,\qquad
n=\sqrt{-g_{\alpha\beta}J^\alpha J^\beta}/\sqrt{-g}.
```

The label volume form may be $`N\,dA^1\wedge dA^2\wedge dA^3`$ with the labels equal to periodic comoving coordinates on the torus. Couple a normalized internal ket $\psi$ to this fluid by the action

```math
S_{\rm mat}=\int d^4x\left[
\frac{i}{2}J^\mu(\psi^\dagger\partial_\mu\psi-\partial_\mu\psi^\dagger\,\psi)
-\sqrt{-g}\ n\langle H(s)\rangle\right].
```

The first term is independent of the metric at fixed labels. Its variation and current conservation give the proper Schrödinger equation $i v^\mu\partial_\mu\psi=H\psi$ up to choice of common phase. No spatial derivative of a remote state enters the clock law.

At fixed $J^\mu$, $\delta n=-n(g^{\mu\nu}+v^\mu v^\nu)\delta g_{\mu\nu}/2$. Varying the action gives

$$
T_{\rm mat}^{\mu\nu}=(r+p)v^\mu v^\nu+p g^{\mu\nu},\qquad
r=n\langle H\rangle,\qquad
p=n\partial_n r-r=-n\langle\partial_s H\rangle.
$$

The density derivative fixes the internal state. Thus on the comoving solution

$$
 r=u/V,\qquad p=-u'/V,\qquad
 \dot r=-\theta(r+p),\qquad \dot u=-p\dot V.
$$

Primes denote derivatives in $s$. One can check the sign directly by varying a spatial scale in the cell action $`-\int u\,dt`$. For the symmetric preparation the clocks give up exactly $2\mu\epsilon$ per coordinate volume by the time both have stopped. This is expansion work.

Diffeomorphism invariance gives the label equations from $\nabla_\mu T_{\rm mat}^{\mu\nu}=0$ on the internal equations, since the three label gradients are independent. The transverse equation is $(r+p)v^\mu\nabla_\mu v^\nu=-(g^{\mu\nu}+v^\mu v^\nu)\partial_\mu p$. On a homogeneous history the pressure has no spatial gradient and the comoving curves are geodesics even with unequal directional expansion rates. No direct coupling to the wave fields has been added.

## 3. Which equations change

Keep the parent scalar equations. Replace its dust density by $r$ and add $p$ to **each** of its three spatial pressures. In the parent notation $d=D_{\rm w}P^2$. With $H_i$ the three directional expansion rates and $\kappa=3/2$,

```math
\begin{aligned}
\rho &=\rho_{\rm scalar}+r,\qquad
H_aH_b+H_bH_c+H_cH_a=\kappa\rho,\\
\dot{\boldsymbol H}+\theta\boldsymbol H
 &=\kappa\big((C+Fq^2)/a^2,\ FW,\ d\big)
   +\frac{\kappa}{2}(r-p)(1,1,1),\\
\dot\theta &=-\sum_iH_i^2-\kappa\big[P^2+F(\dot Y^2+K)+(r+3p)/2\big],\qquad
\dot s=\theta .
\end{aligned}
```

For example, the added source of $\frac{d}{dt}(VH_c)$ is $\kappa(u+u')/2$. Using only the rest mass here would miss the pressure. The combined continuity equation is $\dot\rho=-\sum_iH_i(\rho+p_i^{\rm total})$. Differentiating the constraint residual, left minus right, gives $-2\theta$ times that residual.

At launch $V=6$, $s=0$, $u=\mu$, and $p/r=165/11776$. The mean density agrees with the parent dust at that instant, so the Hamiltonian and momentum constraints use exactly the original data. In particular $K(0)=1/100$, $P(0)^2=217/9000$, $\rho_0=229/5760$, $\theta_0=309/640$. The acceleration already differs. A different homogeneous occupation with $u(0)\ne\mu$ would require changing the data, for instance to $P(0)^2=1/36-[K(0)+u(0)]/3>0$. The common launch here uses one Einstein solution sourced by the prepared expectation.

## 4. Energy and causal speeds for every occupation

Put $A=1-2\epsilon$ and $S=\sum_j w_j^{-1},\ J=\sum_j w_j^{-2}$. For an active gate write $h=1/w_j$, $y=1-sh>0$. Its contributions to $u,u',u''$, in units $\mu\epsilon\lambda_j$, are $y^2,-2hy,2h^2$. Inactive gates contribute zero. In particular $p\ge0$ and $r>0$. Completing the square gives

$$
\frac{V(r-p)}{\mu}= \frac{u+u'}{\mu}
 \ge A-2\epsilon J>0.
$$

This proves the dominant energy inequality for the material for **all finite positive densities**, including compression above launch density. At fixed occupations the local longitudinal sound speed satisfies

$$
 c_s^2=\frac{\partial_n p}{\partial_n r}
       =\frac{u''-u'}{u-u'}\ge0.
$$

In the rest frame the linear principal equations are $`\partial_t\delta n+n\,\nabla\cdot\delta\boldsymbol v=0`$ and $(r+p)\partial_t\delta\boldsymbol v+\nabla\delta p=0$. Populations and internal amplitudes evolve along the flow, so for nonzero rest-frame speed their principal variations vanish. The longitudinal speeds are $\pm c_s$. The remaining material modes are advected. Local density coupling introduces no instantaneous signal.

For an active gate,

$$
3y^2-4hy-10h^2=3(y-2h/3)^2-\tfrac{34}{3}h^2.
$$

It follows that $(3u+2u'-5u'')/\mu\ge3A-(68/3)\epsilon J>0$, which gives $c_s^2<3/5$. On the expanding history $s\ge0$ the sharper bounds are

$$
 0\le p/r\le4\epsilon S/A<0.029,\qquad
 0\le c_s^2\le4\epsilon(S+J)/A<0.493 .
$$

Both hold even for the top levels of both clocks. At the mean launch $c_s^2=66695/274643$.

The gates are continuously differentiable with Lipschitz first derivative. Pressure is continuous and locally Lipschitz. Its derivative jumps at the two cutoffs. The sound bounds there apply to both one-sided limits. No impulsive stress occurs. The homogeneous equations have a locally unique continuation across each cutoff. When the occupied gates have shut, the fluid is pressureless. Vanishing sound speed can give a degenerate principal system. This calculation does not establish global regularity for inhomogeneous data, exclude caustics or prove microscopic stability.

## 5. Both clocks stop, with no cycle ambiguity

Because $r-p>0$, every $V H_i$ is increasing. The nonnegative scalar stress combinations in the parent calculation still give $\dot\rho\le0$ and $\dot\theta\le-\theta^2/3$. The scalar principal bounds there still apply with total $\rho$ since the material adds positive energy and no derivative coupling to the scalars. The scales remain positive, and bounded energy and the regular cell equations give continuation through the measurement. Integrating the two bounds on expansion gives

$$
1+\theta_0 t\le V/6\le (1+\theta_0 t/3)^3,\qquad
\theta_0 e^{-s}\le\theta\le\theta_0 .
$$

Consequently the first crossing $s=w_j$ is unique, with

$$
\frac{3(e^{w_j/3}-1)}{\theta_0}\le t_j
\le\frac{e^{w_j}-1}{\theta_0},\qquad
\frac{w_j}{3\theta_0}\le I_j(t_j)\le
\frac{e^{w_j}w_j}{3\theta_0}.
$$

The upper time bounds are below 0.107 and 0.253. The phases accumulate fewer than 0.037 and 0.090 cycles. Their difference between any two allowed preparations therefore cannot be hidden by an integer cycle. For a packet with two adjacent occupied levels this excludes exact phase aliasing. Sparse packets can have shorter periods. Finite resolution needs its own check. After cutoff, retention is exact within this Hamiltonian while density stays below threshold and the levels remain isolated.

## 6. The price of a very large register

At fixed $\mu$ and $\epsilon$, increasing $D$ raises the mass per pair and reduces their number per coordinate volume. For $D=2^{36}$, $m_0$ is about $8.84\times10^{14}$ and $N$ about $1.13\times10^{-18}$ in the stated model units. A continuous density need not put a single discrete reader in a causal region.

For a physical length unit $L$ with $c=\hbar=1$, let $\kappa_{\rm phys}=8\pi G_{\rm phys}$ and $\chi=\kappa L^2/\kappa_{\rm phys}$. The physical proper Hamiltonian is $H/L$. The same dimensionless geometry requires physical energy density $\chi\rho/L^4$ and proper pair density $\chi N/(VL^3)$. This scaling requires matching the classical matter scales and couplings as well. A torus of coordinate volume $\mathcal V$ contains $\chi N\mathcal V$ pairs in the continuum budget. Its periods can be enlarged subject to the winding conditions.

The **local** restriction is stronger. At launch a proper volume $L^3$ contains one pair on average only if $\chi=6/N>5.3\times10^{18}$ for that $D$. Through $t=0.60$ every scale is nondecreasing. A past cone intersects the launch slice within an initial proper ball of radius $0.60L$. The continuum count in it is at most

$$
\frac{\chi N}{6}\frac{4\pi}{3}(0.60)^3
<1.8\times10^{-19}\chi.
$$

Enlarging a remote part of the torus cannot increase this bound. Large $\chi$ can pay the count in a rescaled family. A derivation of a sufficiently dense, localized medium with these material laws remains open.

There is a separate fluctuation cost. In the uniform preparation, measuring $\lambda_j=2M_j/(D-1)$ would give variance $(D+1)/[3(D-1)]$. Any symmetric packet has variance at most one. For independent registers the cell energy variance at fixed density, expressed in the normalization $NH$, is $(\mu\epsilon)^2\sum_j f_j^2\mathrm{Var}(\lambda_j)$, and the pressure variance in the normalization $Vp$ replaces $f_j$ by $`f'_j`$. Relative fluctuations of the *clock contribution* need not be small. Averaging over $k$ independent pairs reduces these variances by $k$ in a prescribed common geometry. This supplies neither a theory of quantum gravitational fluctuations nor an error bound for such fluctuations in the inferred interaction. The model includes mean gravitational feedback. It leaves the microscopic material, synchronization, environmental noise and collection of the final result to further work.

## Replay

Run **python -B check.py** with SymPy 1.14. The check verifies the normalization, pressure and conservation identities, launch constraint, all-level bounds, clock stopping times and local resource inequality. It uses symbolic algebra and rational bounds. The field integration and statistical decision are separate calculations.
