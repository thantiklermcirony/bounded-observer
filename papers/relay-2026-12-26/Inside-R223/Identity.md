# The same discrepancy in an exchange, an interference test and a gas

**R223 · Conditional link between three readings**

[Guide](README.md) · [Exchanges](Exchange.md) · [Gas calculation](Clocks.md) · [Physical readings](Local.md)

An observer interchanges two preparations. A second observer combines three phase measurements. A third records pressure. What do they have in common?

Assume one smooth species in $d\ge2$ with the local elastic coverage, unequal counts and positively spanning swaps of Exchange. Omit the cubic rank assumption. Use the single-species ensemble of Clocks and its notation for pressure. Write $f=E(p)-p\cdot\nabla E(p)$ at $v=\nabla E(p)$, $H=E''(p)$ and $T$ for the trace-free cubic of Exchange section 5. For unit $u$ in coordinates normalized by $H$, set $k=\sqrt f H^{-1/2}u$. Define the directional response

$$
 J_p(u)=\lim_{r\downarrow0}\frac{1}{r^3}
 \left(\frac{D_p(p+rk)}{f(p)}
       -\frac{D_{p+rk}(p)}{f(p+rk)}\right).
$$

The cost $D$ is the difference above a supporting tangent, approached by the particle mixtures in [Triangle](Triangle.md). The offset $f$ requires a fixed common zero. Let $a$ be the relative first correction in the cold expansion after rescaling the inverse temperature by $f$, as in Clocks equation (2). Then

```math
 \boxed{\frac{d(d+2)}8-a
 =\frac{f}{24}\|T\|^2_{H^{-1}}
 =\frac{d(d+2)(d+4)}4\ \mathbb E_u J_p(u)^2 .} \tag{3}
```

The average is uniform on the sphere in the **locally measured** Hessian coordinates. It does not postulate isotropy of the band.

## Derivation

The argument at the start of [Product](Product.md) works in all these dimensions. The graph fills the rays of a proper cone, $f>0$ and the linear comparison group is transitive with determinant modulus one. The epigraph $K$ is preserved. View the normalized tangent functional at $p$ as $n_p/f(p)$ where $n_p=(-v,1)$. Under a comparison it pulls back to exactly the original normalized functional. Thus

```math
 P_v(\beta/f)=g\int_K \exp(-\beta n_pY/f)\,dY
```

is independent of $p$. The pressure identity follows from the epigraph integral, without angular selection. In particular the leading cold amplitude $g f^{(d+2)/2}/\sqrt{\det H}$ is constant and $s=(\det H)^{-1/(d+2)}$ is proportional to $1/f$.

Choose dual coordinates making $H=I$ at the point. The momentum derivative of $f$ there is $-p$, so $d\log s=p/f$ in those coordinates. Equation (6) of Clocks, including its derivative calculation, gives $D_v^3(f^2)=2fT$ at the point. The derivatives of the log leading amplitude vanish. Substitution proves the first equality in (3).

The imbalance expansion of Exchange gives
$`J_p(u)=-\sqrt f\,T(H^{-1/2}u,H^{-1/2}u,H^{-1/2}u)/6`$.
In the spherical sixth moment only six pairings joining the two tensors contribute. All the others trace one tensor and vanish. The denominator is $d(d+2)(d+4)$, obtained by separating radius and direction in the standard Gaussian and using its sixth radial moment. This proves the second equality. A centred equal-cost triple in R222 removes the trace part of the same cubic on summation, since its offsets sum to zero. The seven three-dimensional settings there therefore vanish exactly when this deficit vanishes.

## A concrete readout

In three dimensions the pressure deficit equals $105/4$ times the mean squared directional response. On the tetrahedral shell at its centre, $T[u,u,u]=-12u_1u_2u_3$, $f=1$, so $J=2u_1u_2u_3$. Its squared mean is $4/105$ and $a=7/8$. On the massive shell the response vanishes and $a=15/8$. The same alternatives are distinguished without a cold extrapolation by [pressure moments](Pressure.md).

This identity is a consistency test of the entire set of assumptions. If directional and gas readings disagree beyond calibrated errors, an equilibrium or comparison assumption could have failed. With varying leading amplitude the derivative terms of Clocks equation (6) cannot be dropped. A single vanishing directional response can occur even in the tetrahedral example.
