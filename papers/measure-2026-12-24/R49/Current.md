# One local action with a moving composition

**R49 · Covariant construction and a connection to the older relative rotor**  
[Guide](README.md) · [Other completion](Flow/README.md) · [Readout from sound](Sound.md) · [Quantized wave](Wave.md)

## 1. The freedom in the earlier clock

The previous model attached a single internal ray to a conserved material current. Its population fraction had to follow each material element. Allowing two independent currents changes this restriction. The energy density measured when both flow together leaves the cost of relative motion free. This is the physical freedom usually called entrainment. A general treatment of the equilibrium sound and causality problem is given by [Gavassino](https://arxiv.org/abs/2202.06760). We use the variational current approach of [Brown](https://arxiv.org/abs/gr-qc/9304026) with explicit choices below.

Write $K>0$ for the coefficient of the Einstein term, $H_0>0$ for a reference inverse time, $\Lambda=3H_0^2$, $`n_*=KH_0`$, and set $\hbar=c=1$. Signature is $-+++$. Currents here are ordinary vectors in units of $`n_*`$. Let $Z=j_0+j_1$, $Q=(j_1-j_0)/2$, $s(U)=-g_{\mu\nu}U^\mu U^\nu$, $z=\sqrt{s(Z)}$ and $u=Z/z$. In coflow, $Q=q u$ with $q=z(x-1/2)$, $x$ the fraction in state 1. The two time components are $z/2\pm q$ in the rest frame. The domain for the two material species is future timelike and positive. As fields, the independent conserved currents can also describe signed charges. A wave of charge need not be the trajectory of a particle.

Start with the matter action, adding the Einstein term separately,

```math
 S_m=\int\sqrt{-g}\,d^4x\left\{
 n_*\sum_{i=0}^1 j_i^\mu\partial_\mu \ell_i
 -6KH_0^2\left[2z+s(Z+Q)+\eta s(Q)\right]\right\}.
```

Take $\eta>0$. The currents varied independently can equivalently be densitized before variation. In coflow the normalized energy is
$$
 f=2z+(z+q)^2+\eta q^2.
$$
This member of the stable family has a positive definite density Hessian for $\eta>0$. On the balanced trajectory $q=0$ every $\eta$ gives the same rate $h=H/H_0=1+z$ and the same internal frequency $12H_0z$. The [alternative action](Flow/README.md) uses the same rest energy at coflow and a different prescription away from it. An endpoint measurement on a perfectly homogeneous history cannot choose between them.

## 2. What carries the exchange?

Set
$$
 a=1+\eta,\quad \beta=1-1/a,\quad Y=Q+Z/a,\qquad
 \theta=\ell_1-\ell_0,\quad \psi=(\ell_0+\ell_1)/2-\theta/a.
$$
The current term becomes $`n_*(Z\,d\psi+Y\,d\theta)`$ and the normalized energy in the action becomes

```math
 2z+\beta z^2+a\,s(Y).
```

This identity is exact off coflow. Variation of the phases gives $\nabla_\mu Z^\mu=\nabla_\mu Y^\mu=0$. Variation of the currents yields
$$
 \partial_\mu\psi=-12H_0(1+\beta z)u_\mu,\qquad
 \partial_\mu\theta=-12H_0 a Y_\mu .
$$
The relative field therefore obeys $\Box_g\theta=0$. Eliminating $Y$ in the action gives

```math
 S_\theta=-\frac12 F_\theta^2\int \sqrt{-g}\,g^{\mu\nu}\partial_\mu\theta\partial_\nu\theta\,d^4x,
 \qquad F_\theta^2=\frac{K}{12a}.
```

Its stress is $`F_\theta^2(\partial_\mu\theta\,\partial_\nu\theta-g_{\mu\nu}(\partial\theta)^2/2)`$. The $Z$ fluid has density $6KH_0^2(2z+\beta z^2)$ and pressure $6KH_0^2\beta z^2$. Thus at coflow the stress sources precisely the stated $f$. Away from coflow there is directed flux and generally anisotropic stress.

The two fields share the metric. At fixed metric their local equations separate. The longitudinal characteristic speeds squared in the total rest frame are
$$
 \sigma_+=1,\qquad \sigma_-=\frac{\beta z}{1+\beta z}.
$$
For the fluid this follows from differentiating pressure with respect to density, or linearizing continuity and the potential equation. Both speeds are positive and at most luminal for $z,\eta>0$. Independent propagation of the current $Y$ permits a spatially varying $x$ even at fixed total density in the test geometry. This is reversible transport. Exponential decay of gradients, equilibration and irreversible record production are additional questions.

The choice $\eta=1$ gives $Y=j_1$ and $\psi=\ell_0$. The angle change is then unimodular on the two compact phase circles, so the two charges are independently integral. More general $\eta$ can give a skew identification of the two phases. Retain the original charge lattice in that case. For $\eta=1$ and fixed total amount $N$ the homogeneous momentum of $\theta$ is $k=Nx$. We use $k=0,\ldots,N$ as a prepared sector. A signed compact scalar itself allows every integer. Restriction to this finite set, coherent input and readout are extra assumptions. Close to empty species the interpretation as two positive densities can fail even when the field theory is regular.

## 3. An explicit link to the earlier compact comparison field

There is a direct normalization check. In the earlier trace model use $s_b$ pairs of $U(2)$ blocks in $U(4s_b)$, the normalized trace and kinetic coefficient $\kappa=192s_b^2 K$. In one pair take the first block proportional to $e^{i\phi/4}I_2$ and the second to $e^{-i\phi/4}I_2$. The difference of determinant angles is $\phi$. The common determinant is unchanged. With the other blocks fixed, the normalized trace of the squared generator is $1/(16s_b)$. This is a commuting one-parameter geodesic. The kinetic coefficient of $\phi$ is
$$
 F_\phi^2=\kappa/(16s_b)=12s_bK.
$$
This gives the older relative proper energy $n^2/(24s_bKV)$ on integer characters of the determinant difference. The scalar coordinate along the subgroup may cover the determinant circle multiple times. Restrict to single-valued determinant characters, topologically trivial spatial waves and a fixed commuting direction.

Choose $s_b=18$, the earlier illustrative block count, and $\eta=1$. Since $F_\phi^2/F_\theta^2=5184=72^2$, taking $\theta=72\phi$ matches both the local gradient energy and the canonical kinetic energy. Homogeneous momentum $n=72k$ gives
$$
 n^2/(24s_b K V)=12 k^2/(K V)= k^2/(2 F_\theta^2 V).
$$
The arithmetic connects a selected, non-winding sector of one established model to the new clock without inventing a separate energy normalization for the waves. It is many-to-one on the determinant circle, with no equivalence claimed for all winding or charge sectors. In particular this does not select 18, 72, the matter interactions, a cosmological term or any particle species. The independent $Z$ fluid and the common geometry still have to be supplied. The oscillator used for the previous distance fit is absent here.

## 4. A local measurement with leverage

In this specific completion the slow squared speed $\sigma_-$ at any one known $z>0$ gives
$$
 \eta=\frac{\sigma_-}{z(1-\sigma_-)-\sigma_-}.
$$
For example $\sigma_-=1/3$ at $z=1$ fixes $\eta=1$. With the quadratic law across the whole density interval that one number predicts a correlation curve through [the sound theorem](Sound.md). The assumption of the same coefficient throughout the interval matters. The general inverse needs the two speed functions or a suitable static response function.

Both current constructions include stress and a local material clock. A local action does not make an arbitrary homogeneous quantum gate act between distant sites. [The wave calculation](Wave.md) keeps one spatial mode and one gravitational constraint. The distinction between that projection and solving the full field equations is essential.
