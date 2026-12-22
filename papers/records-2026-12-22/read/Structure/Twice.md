[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Twice.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When the linear signal vanishes, look at twice the degree

[Guide](README.md) · [The exact linear cancellation](Split.md) · [Calculation](../../collection/Structure/twice.py) · [Output](../../collection/Structure/twice.txt)

**Conditional nonlinear result.** On the chosen closed background, excite a pure longitudinal marker wave of spatial degree $n\ge2$. Let the exact solution vary smoothly with an amplitude $\lambda$. In the phase's own rest frame the density at fixed phase has zero first variation. Its **second-order coefficient at degree $2n$ cannot vanish throughout any open interval where the background phase is moving**. The conclusion is independent of how the second-order initial data are chosen. It extends to finite superpositions with highest active degree $n$.

This is a statement about harmonics in three spatial dimensions. It gives neither the size at a specified epoch nor an angular harmonic of a telescope image. It does not assert a secular increase or an observed signal.

## 1. An exact equation for the reading

Use a time interval where $\nabla\alpha$ is timelike and $v\ne0$. It can be shortened to a compact subinterval with a positive margin before taking variations. Let $u$ be the future unit normal to the surfaces of fixed $\alpha$. This normal is generally distinct from the marker velocity of [Clock](Clock.md). Put
$$
 z=u(\alpha),\quad \theta=\nabla_\mu u^\mu,\quad
 \sigma_{ij}=K_{ij}-h_{ij}\theta/3,\qquad
 e_\perp=-\tfrac12 g^{\mu\nu}\partial_\mu\alpha\partial_\nu\alpha+V(\alpha)
        =z^2/2+V(\alpha) .
$$
Use $\alpha$ as coordinate, even when decreasing, and follow normals for the spatial labels. Then $u=z\partial_\alpha$, and the acceleration is $a_u=-D_h\log|z|$ because the lapse magnitude is $1/|z|$. The phase equation and the hypersurface-orthogonal [Raychaudhuri equation](https://arxiv.org/abs/gr-qc/0611123) give exactly
$$
 \theta=-\partial_\alpha z - V_\alpha/z,
$$

```math
 z\partial_\alpha\theta=
 -\theta^2/3+\Lambda-c_m(z^2-V)
 -\underbrace{\big(\sigma_{ij}\sigma^{ij}+c_m|dS(u)|_\gamma^2\big)}_{Q}
 -D_h^2\log|z|+|D_h\log|z||^2 . \tag{1}
```

Indeed the divergence of the acceleration is its spatial divergence plus its squared norm. The trace-reversed Einstein equation gives $\mathrm{Ric}(u,u)=-\Lambda+c_m(z^2+|dS(u)|^2-V)$. The signs in (1) use positive normal expansion and the squared shear with no factor of one half.

For the pure wave in [Split §3](Split.md), the first variations of $z,\theta$ vanish. Write $z=v+\lambda^2 Z+o(\lambda^2)$ and $\theta=3H+\lambda^2\Theta+o(\lambda^2)$ at fixed $\alpha$. Coefficients are powers of $\lambda$, without a factorial multiplying them. Since the background has no spatial variation,
$$
 \Theta=-\partial_\alpha Z+V_\alpha Z/v^2,
$$
$$
 v\partial_\alpha\Theta+ Z\partial_\alpha(3H)
 = -2H\Theta-2c_m v Z-Q_2-a^{-2}\Delta_\gamma(Z/v). \tag{2}
$$
Here $Q_2$ involves **only first-order fields**. Variations of the spatial Laplacian acting on the background vanish, and no first-order lapse variation is present. The coefficient of $e_\perp$ at second order is $vZ$. The chosen spatial labels cannot change it at this order because the background is homogeneous and the first variation vanishes. These statements use a separate monotone branch between successive phase turns. They never divide by $v$ at a turn.

## 2. The highest spatial harmonic cannot cancel

Put $d=\ell+3(\chi-1)$, $\chi=c_m/2$, $\ell=n(n+2)$ as in Split. Let $Y$ be a real harmonic, with displacement $r(t)DY$. The normal derivative of the trace-free metric perturbation in Split gives the mixed shear $`-3\chi\dot r(D^iD_jY)_{\rm TF}/d`$. The normal derivative of the spatial map is $`(\ell-3)\dot r\,DY/d`$. Hence

```math
 Q_2=\frac{\dot r^2}{d^2}
 \left[9\chi^2 |(D^2Y)_{\rm TF}|^2+2\chi(\ell-3)^2 |DY|^2\right]. \tag{3}
```

In this equation $D^2Y$ denotes the unit-sphere Hessian. The product rule and Bochner identity on the unit three-sphere give

```math
 |DY|^2=(\tfrac12\Delta_\gamma+\ell)Y^2,\quad
 |(D^2Y)_{\rm TF}|^2=(\tfrac12\Delta_\gamma+\ell-2)|DY|^2-\ell^2Y^2/3 .
```

Project onto spatial degree $2n$ with $\Pi_{2n}$. The first operator acts there by $-n^2$, and the second formula gives the multiplier $n^2(n^2+2)-\ell^2/3=2n^2(n-1)^2/3$ on $Y^2$. Thus

```math
 \boxed{\Pi_{2n}Q_2=
 \frac{2\chi\,n^2(n-1)^2}{d^2}
 [3\chi-(n+3)^2]\,\dot r^2\,\Pi_{2n}(Y^2).} \tag{4}
```

A projection of a nonnegative function can have signed coefficients. At $\chi=1$ the prefactor is strictly negative for every $n\ge2$. At a general coupling the particular test is silent if $3\chi=(n+3)^2$.

For completeness, $\Pi_{2n}(Y^2)\ne0$ for every nonzero real $Y$ of degree $n$. Extend $Y$ to its homogeneous harmonic polynomial $P$ on $\mathbb R^4$. By the [homogeneous harmonic decomposition](https://www.axler.net/HFT.pdf#page=82), vanishing of the top part would make $P^2$ divisible by $x_1^2+x_2^2+x_3^2+x_4^2$. This positive definite quadratic has no real linear factor and is prime in the polynomial ring. It would divide $P$ itself, contradicting the direct decomposition for degree $n$. This polynomial representation uses the known round spatial solution. It does not require all possible spatial geometries to be round.

A nontrivial solution $r$ cannot have $\dot r=0$ on a whole open time interval because its restoring coefficient is positive. Therefore (4) is nonzero somewhere on every such interval. If $\Pi_{2n}Z$ vanished throughout, (2) would force $\Pi_{2n}\Theta$ and then $\Pi_{2n}Q_2$ to vanish there, a contradiction. This proves the result for $e_\perp$. If both this mode of $Z$ and its first phase derivative happen to vanish at a regular time, (2) gives the sharper instantaneous relation

```math
 \Pi_{2n}\partial_\alpha^2(e_\perp)_2=\Pi_{2n}Q_2
```

there. This last statement is conditional on the two zeros.

For a finite superposition use the real degree-$`n`$ harmonic formed by the time derivatives of its highest-degree coefficients at the chosen time. It replaces $\dot r Y$ in (3). Cross terms involving a lower degree cannot reach $2n$. To see this, polarize the two product identities with the sum of the two eigenvalues divided by two in place of $\ell$ and the product divided by three in the trace subtraction. They are polynomials in the Laplacian acting on a product of harmonics, whose degree is at most the sum. The same reasoning yields (4) for the top degree. It does not cover an unbounded spectrum with no highest degree.

## 3. What this changes

For $n=2$ at $\chi=1$, (4) becomes $-(11/4)\dot r^2\Pi_4(Y^2)$. A mode with zero linear density imprint necessarily enters a different scale at second order. This result does not require the high-mass averaging argument, a chosen wavelength cutoff in physical units for a single mode, or a particular potential shape. It does require the closed identity-map background, the given derivative action and a pure marker perturbation at first order. Other simultaneous first-order sectors can contribute additional terms.

The coefficient is a **source in a differential equation**. Reporting it as the resulting density amplitude would skip the evolution. [The next calculation](Forced.md) supplies a specified excitation, a regular evolution and a signed lower bound at the chosen ruler epoch. The linear test in [Ruler](Ruler.md) therefore survives. Whether nonlinear transfer can leave the observed pattern remains a separate question.
