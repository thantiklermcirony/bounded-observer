[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Load.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Put the prepared reader on a gravitational slice

[Guide](README.md) · [Preparation](Packets.md) · [Nonlinear example](Switch.md) · [Work constraint](Budget.md) · [Replay](../../collection/Physical-Reader/loadtest.py) · [Output](../../collection/Physical-Reader/loadtest.txt) · [Algebra](../../collection/Physical-Reader/Budget.lean)

A large incoming energy need not come out of the clock at fixed geometry. The geometry itself can respond. We construct a spherical **mean source on one initial slice** and then calculate how the fields would push on the controls during a separate flat-space run. Small gravitational compactness alone gives no assurance of a good clock.

## 1. Balance the incoming free stress

Use the [local two-probe example](Receiver.md) at $t=0$ when the interactions vanish. One set consists of one massless difference field and the two probes in their [packet states](Packets.md). Displace the signal to give both means $+\sqrt C$ with zero momentum means in the chosen packet basis.

For this initial-data test allow three extra independent sets of the same free fields. Rotate the entire second preparation by an oscillator phase of $\pi/2$ in all modes, **including the displacement**. Phase-insensitive second moments $\langle a^\dagger_i a_j\rangle$ are unchanged. Every $\langle a_i a_j\rangle$ and its conjugate reverse sign. Add the time reversals at $t=0$ of the first two sets. They have the same energy density and opposite energy flux. Reflecting a spherical profile in space would preserve its radial flow. Only the first set couples to the device.

Use flat free initial data with Minkowski vacuum subtraction. For a species with field expansion $\sum_i p_i(t,r)a_i+\text{adjoint}$ the density left after this combination is four times

```math
 \sum_{ij} n_{ij}
 \left(\dot p_i^*\dot p_j+\partial_r p_i^*\partial_r p_j+m^2p_i^*p_j\right).
```

Here $n_{ij}$ includes the mean contribution. It is positive semidefinite. Thus the summed excitation density $\rho$ is nonnegative, spherical, and the current vanishes. Sum over species. Its integral is four times the energy of one set, roughly $7.704\times10^8$ in units $\hbar c/R$. The unused copies are extra matter introduced for this proof. This construction does not implement all four coordinate comparisons.

## 2. Solve both initial constraint equations for this source

Assume classical Einstein constraints with that specified mean density added to a spatially flat homogeneous expanding background. Use an intrinsically flat slice at unit scale factor, $\gamma=1/(16\pi G)$ and extrinsic curvature with radial eigenvalue $u$ and equal angular eigenvalues $w$. Choose the sign for which expansion is positive. The canonical momentum here is $`\gamma(K-\mathrm{tr}\,K\,I)`$. For vanishing momentum density its divergence gives $u=w+rw'$. If the background expansion is $H_0>0$, the scalar equation is
$$
 4uw+2w^2=6H_0^2+\rho/\gamma.
$$
Write $`M(r)=4\pi\int_0^r s^2\rho(s)\,ds`$. Substitution gives $(r^3(w^2-H_0^2))'=2GM'(r)$ and the expanding solution
$$
 \boxed{w=\sqrt{H_0^2+2GM(r)/r^3},\qquad u=w+rw'.}
$$
The regular origin has $w^2(0)=H_0^2+8\pi G\rho(0)/3$ and $u(0)=w(0)$. The unperturbed clock slope and rods may stay fixed on this slice. [The alternative fixed-geometry calculation](Switch.md) spends clock momentum instead.

The radial transform uses a sine expansion out to radius 20 in sampling units. Finite differences estimate the radial derivative. The integrated density divided by spectral energy progresses through 0.98987, 0.99543 and 0.99741. The finest sampled maximum of $2M/r$ is $4.6992\times10^8$ before multiplication by $(\ell_P/R)^2$. For $R=2.30$ mm the excess compactness is about $2.32\times10^{-56}$. The constraint solution is exact for the stipulated source. We have not constructed a renormalized state on the curved development, bounded stress fluctuations, or solved the quantum constraints.

## 3. What pushes on a material switch?

Now return to the prescribed flat evolution. Suppose we want to replace $g_i(t,\mathbf x)$ by $g_i(T/t_s,\mathbf R/b_s)$ with homogeneous clock slope $t_s$ and rod gradient $b_s$ in dimensionless units. For the potential $-\psi\sum_i g_i\chi_i$, the first forced responses of free labels obey

```math
 t_s D\,\delta T=F_t,\qquad b_s D\,\delta R_j=\hat r_j F_r,\qquad
 F_a=\sum_i(\partial_a g_i)\,\Delta\langle\psi\chi_i\rangle,\qquad a=t,r .
```

$D=\partial_t^2-\Delta$ uses a spatial Laplacian. The difference on the product expectation compares the prepared input with the incoming vacuum **evolved with exactly the same switches**. This removes their common vacuum response. Each field is propagated from its eight packet quadratures with real coefficient row $L$ by iterating the coupled retarded equations. If $V$ is their initial symmetrized covariance and $d$ their displacement, the product difference is $L_\psi(V+dd^\top-I/2)L_{\chi_i}^\top$. The remaining modes cancel. Only this finite, state-dependent contribution is evaluated.

Let $R_0$ denote the massless retarded solution and $q=\partial_r R_0 P$, where $`P(t,r)=-\int_r^1 F_r(t,s)\,ds`$ inside and zero outside. Spatial derivatives commute with $R_0$. Estimate two suprema on the sampled interaction region,
$$
 M_T=\sup (|\partial_t R_0 F_t|+|\partial_r R_0 F_t|),\qquad
 M_R=\sup (|\dot q|+\max(|\partial_r q|,|q/r|)).
$$
For physical squared slopes $S_T,S_R$ the fractional derivative changes at first order are bounded by the corresponding continuum scales divided by $S_T R^4,S_R R^4$. The grid estimates below carry no guaranteed continuum error bound.

| Radial and time steps per unit | $\int F_t$ | Outgoing change | Signed sum | $M_T$ | $M_R$ |
|---|---:|---:|---:|---:|---:|
| 56, 128 | −2.86507 | 2.93102 | 0.06595 | 4.256 | 1.477 |
| 84, 192 | −2.92472 | 2.93079 | 0.00607 | 4.332 | 1.430 |
| 112, 256 | −2.93222 | 2.93081 | −0.00142 | 4.373 | 1.470 |

The label work is integrated over space and time. The output calculation instead adds the source contribution $i n_J$ to each outgoing oscillator amplitude, with the [packet convention](Packets.md) for a driven equation with source $J$. Expand the energy difference before summing to avoid subtracting two large numbers. The difference compares the switched excited and switched vacuum outputs, less the incoming excitation. The two calculations should cancel by energy exchange. Their last residual is about 0.05% of the work. The vacuum contribution to the actual work is still unknown.

## 4. Where the small-response estimate fails

Use 0.475 each of the time-only and rod-only allowances from the $z=1.321$ to $2.330$ pair in [Budget](Budget.md), with the stated 147 Mpc ruler. These allocations meet all 15 pair inequalities. A 50% allocation each fails the full test. In the last column change just the temporal allowance to the generous maximum in a hypothetical early history.

| Radius | Late clock fraction | Late rod fraction | Early clock fraction |
|---|---:|---:|---:|
| 0.23 mm | 9.21 | 0.0439 | $1.41\times10^8$ |
| 2.30 mm | 0.000921 | $4.39\times10^{-6}$ | $1.41\times10^4$ |
| 23 mm | $9.21\times10^{-8}$ | $4.39\times10^{-10}$ | 1.41 |

A large entry invalidates treating this correction as small. It cannot be used to infer the direction of a fully nonlinear clock. Small entries still omit the vacuum, stress fluctuations, controller noise, detector motion and feedback into the switch. [Switch](Switch.md) gives a separate nonlinear gravitational example in which the clock really does turn.
