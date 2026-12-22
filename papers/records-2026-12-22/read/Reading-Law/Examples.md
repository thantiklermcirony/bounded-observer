[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Examples.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The exact price of a distorted geometry

[Guide](README.md) · [Bound](Budget.md) · [Loop measurements](Returns.md) · [Time evolution](Dynamics.md)

## 1. A comparison with no boundary or centre

Use the notation of [Budget](Budget.md). Let $p,q$ be real, $P=p+q>0$. Set
$$
 G=dz^2+e^{2pz}dx^2+e^{2qz}dy^2,\qquad
 L=(g/P)e^{Pz}dx\wedge dy .
$$
On $\mathbb R^3$ take identity labels, ordinary field zero, zero normal position velocities and the stated clock. For each constant $u>0$ let
$$
 h=dz^2/u^2+(u/J)(e^{2pz}dx^2+e^{2qz}dy^2),\qquad
 K=Hh .
$$
Finite path length bounds the range of $z$, then the ranges of $x,y$ and controls Euclidean displacement there. Both metrics are complete. The stretches are $u,\sqrt{J/u},\sqrt{J/u}$. Thus the proper Jacobian is $J$. The shifted magnetic field along the first orthonormal direction is $s/(Pu)$ and has divergence $s$, since the volume density grows as $e^{Pz}$. Put $t=s^2/(Pu)^2$. The density and scalar curvature are
$$
 \rho=(w^2+u^2+2J/u+t)/2,\qquad
 \mathcal R=-2u^2(p^2+pq+q^2)
 =-3(Pu)^2/2-u^2(p-q)^2/2 .
$$
In orthonormal coordinates along the first axis, the two transverse length factors have logarithmic derivatives $up,uq$. Their radial sectional curvatures are minus the squares of these numbers, and their mutual sectional curvature is minus the product. Summing twice gives the displayed scalar curvature. The momentum constraint holds by constant $H$ and zero momentum density. The Hamiltonian constraint becomes
$$
 H^2=\rho/3+s^2/(4t)+u^2(p-q)^2/12 .
$$
Either sign works. For a trial to be admissible the full $\rho$ must obey the cap, which in turn implies $t\le T$.

## 2. Three independent ways to spend more

For $t_0=\sqrt{3/2}|s|$ and $`t_*=\min(T,t_0)`$, subtracting the [minimum](Budget.md) yields

```math
\begin{aligned}
 H^2-H_{\min}^2
 &=\frac{(u-a)^2(u+2a)}{6u}\\
 &+\frac16\left[\frac{t_0^2(t-t_*)^2}{t\,t_*^2}
          +(t_*-t)\left(\frac{t_0^2}{t_*^2}-1\right)\right]\\
 &+\frac{u^2(p-q)^2}{12}.
\end{aligned}
```

The first term measures unequal stretches. The bracket measures the tradeoff between field strength and the geometry required to sustain the flux. Its second term vanishes when $`t_*=t_0`$ and otherwise is nonnegative by the cap. The last term measures directional distortion. All vanish precisely at

```math
 u=a,\qquad P=|s|/(a\sqrt{t_*}),\qquad p=q=P/2 .
```

These data have $`\rho=\rho_0+t_*/2`$ and realize the lower bound exactly. The physical curvature is $-k^2$ with $k=Pa/2$, and the material curvature is $-k^2/a^2$.

Keep $u,P$ fixed and choose $q=0$ or $q<0$. The variation leaves the source, density, stretches, magnetic norm and exponential volume growth unchanged. Now there are planes of zero or positive curvature. The expansion price and the initial [clock diagnostic](Dynamics.md#3-clock-and-position-tests) both change. This separates what follows from flux and what follows from optimizing the gravitational expense.

## 3. Why a flat limit still looks ordinary

With $p=q=0$ a spatially constant bounded field pointing along $z$ has zero divergence. More generally on a Euclidean spatial ball of radius $R$, integrating a uniform divergence with $|B|\le\sqrt T$ requires $R\le3\sqrt T/|s|$. A finite flat patch need not violate any bound. At the optimum, approaching $s=0$ with fixed $a,w,T>0$ sends $k$ to zero and the price above $\rho_0/3$ to zero. Flat space is a consistent control when there is no source.

The [previous chapter](../Sourced-Room/Minimum.md) minimizes a different quantity. At fixed $P$ and $J$ in this family, minimizing matter density alone gives $u^4-Ju=s^2/P^2$, with $u>a$. Here $P$ itself can vary and gravity enters the expense. No known principle of bounded observation yet selects either minimization.
