[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/RodLimit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A local regulator for the reduced equal-clock bracket

**A smooth-symbol limit with all six metric pairs per site · 21 December 2026**  
[Guide](README.md) · [Reduction and finite obstruction](Reduction.md) · [Checks](../../collection/Quantum-Slice/rodlimit.py) · [Results](../../collection/Quantum-Slice/rodlimit.txt)

The [diagonal discrepancy](Reduction.md) depends on how the gravitational momentum constraint is differenced. Expanding its product derivative first removes that discrepancy. There is still a quantum term on axial links. For ordinary nearest neighbours it can grow as $a^{-8}$ **even on fixed smooth data** as the spacing $a$ shrinks. Six carefully chosen radii make the full equal-clock correction $O(\hbar^2 a^2)$ on every fixed smooth input.

## 1. Statement

Use the dust clock, three free rods, gravitational representative and canonical Weyl convention of [Reduction](Reduction.md). Work on the label torus of period $2\pi$ with unit rod winding or locally with compactly supported advances. Take an even periodic mesh with $N>44$ sites per axis and $a=2\pi/N$. Sample a smooth positive metric $h$, smooth momentum density $\pi$ and smooth advances $f,g$, all fixed as the grid changes. Use a constant clock on its regular branch. For the regulator below, the Weyl symbol of the normalized commutator satisfies

```math
\boxed{
\{H_f^a,H_g^a\}_{\rm M}
=\int (f\partial_i g-g\partial_i f)\frac{H D_i}{v}\,d^3x
  +O(a^2)+O(\hbar^2 a^2) .}
```

Here $H$ is the **full** continuum reduced density and $v=\sqrt{\det h}$. The integral equals $\partial_f H_g-\partial_g H_f$ for the classical reduced law. Thus the equal-clock curvature symbol tends to zero at fixed $\hbar$. On this slice the momentum degree makes the quantum correction terminate exactly at $\hbar^2$.

The limit is pointwise on sampled fields and smearings. The constants are uniform on families with bounded required derivatives and a common positive lower metric bound. No quantum state, operator norm or time evolution limit is taken.

## 2. The regulator

Let $`S=\{1,3,5,7,9,11\}`$, put $c_{-m}=-c_m$ and define

```math
\delta_j b(x)=\sum_{m\in\pm S}\frac{c_m}{a}\,b(x+ma e_j),\qquad
D_i(x)=\pi^{kl}\delta_i h_{kl}-2\pi^{kl}\delta_k h_{il}
       -2 h_{il}\delta_k\pi^{kl}.
\tag{1}
```

Use the same differences for the metric derivatives in the Christoffel and Ricci formulas. This choice for $D$ is the expanded form in section 4 of [Reduction](Reduction.md). Its exact finite-grid action differs from the summation-by-parts discretization there. It converges to the same classical spatial generator. All radii are fixed in cells, so the physical support shrinks with $a$.

For $m>0$ in $S$ take real cube roots and set

$$
w_m=\frac{1}{m\prod_{n\in S,\ n\ne m}(m^2-n^2)},\qquad
Z=2\sum_{m\in S}m\sqrt[3]{w_m},\qquad
c_m=\frac{\sqrt[3]{w_m}}{Z}.
$$

The [exact bounds](../../collection/Quantum-Slice/rodlimit.py) give $`0.0018<Z<0.0019`$ by cubing rational endpoints around each root. Thus $2\sum_{m>0}m c_m=1$. For the cubed coefficients,

```math
\sum_{m>0}c_m^3 m^{2k+1}
=\begin{cases}
0 & 0\le k<5,\\
Z^{-3} & k=5 .
\end{cases} \tag{2}
```

Indeed, multiply by $Z^3$ and read the coefficient of $u^5$ in the Lagrange interpolation of $u^k$ at the six nodes $m^2$. The ordinary derivative has second-order accuracy. The much stronger cancellation in (2) concerns a different sum that appears in the quantum term.

## 3. Why only cubes enter

Define $H_f^a=\sum_x f_x H_x^a$ with $H_x^a=a^3 H(x)$ evaluated by (1). Canonical momenta at a site are $p=a^3\Pi$, where $\Pi$ lists the diagonal $\pi^{ii}$ and off-diagonal $2\pi^{ij}$. The six coordinates are the independent entries of $h$. Write

$$
 D_i(x)=L_{xi}^{A}\Pi_A,\qquad
 K_x^a=\tfrac12 G_x^{AB}p_Ap_B,\qquad
 G_x^{AB}=a^{-3}\left(M_x^{AB}+\frac{1}{v_x}\sum_i L_{xi}^A L_{xi}^B\right).
$$

Capital indices include site and component. $M_x$ is the purely on-site gravitational kinetic matrix including its volume factor. For (1) a column $L_{xi}^A$ at $x$ is linear in $\delta h(x)$. A column at $y=x+ma e_j$ is $d$ times a linear function of $h_x$, where $d=c_m/a$. These are the only columns. In particular the neighbouring column is independent of the neighbouring metric.

By the cubic Weyl formula in [Reduction, section 2](Reduction.md), the entire difference from the classical mesh bracket is

```math
 -\frac{\hbar^2}{8}\sum_{x,y}(f_xg_y-g_xf_y)\,E_{xy},
\quad
 E_{xy}=(\partial_A G_x^{BC})
         \partial_B\partial_C(G_y^{AD}p_D). \tag{3}
```

All derivatives are in metric coordinates at fixed momenta. Configuration potentials give no cubic term. The following simplifications are exact.

1. **Pure gravity and mixed terms.** For $x\ne y$ the two on-site matrices cannot contract. If the first matrix is $M_x$, then $A,B,C$ are all at $x$. The neighbouring column of $L_y$ at $x$ is independent of $h_x$ and $D_i(y)$ is at most linear in $h_x$, so the two derivatives give zero. If the second matrix is $M_y$, then $A,B,C$ are all at $y$ and $G_x^{BC}$ is independent of $h_y$. The $x=y$ summand has zero smearing factor.
2. **Support.** The sites of $A,B,C$ must be common to both kinetic stencils. If $x,y$ are distinct and unlinked, every common site is a neighbour of $x$. With $B,C$ both there, $G_x^{BC}$ depends only on $h_x$, so its derivative at any common site vanishes. For a linked pair all offsets are odd. Each edge changes the parity of the sum of the three grid indices. No third site can neighbour both endpoints. The common labels therefore lie at $x,y$ alone.
3. **Each contracted label contributes one edge weight.** Suppose $k$ of $A,B,C$ lie at $y$. In $\partial_A G_x^{BC}$ each momentum column at $y$ supplies $d$, and a derivative at $y$ supplies $d$ by differentiating a centre column. The result has factor $a^{-3}d^k$. For the second factor use $G_y^{AD}p_D=v_y^{-1}\sum_i L_{yi}^A D_i(y)$ for its rod part. A column at $x$ supplies $-d$, as does each derivative at $x$ that survives. In particular differentiating $D_i(y)$ there acts on $\delta h(y)$ and leaves a centre momentum density. A derivative at $y$ acting on the last term of (1) leaves the **full** $\delta\pi(y)$, a bounded smooth difference on the specified data. The second factor thus supplies $(-d)^{3-k}$.

Consequently there are smooth functions $F_j$ of the two local sets of data such that for every link in direction $j$,

$$
 E_{x,x+ma e_j}
   = a^{-6} c_m^3 F_j(J_a(x),J_a(x+ma e_j)),\qquad
 J_a=(h,\pi,\delta h,\delta\pi).
\tag{4}
$$

The sign $(-1)^{3-k}$ is included in $F_j$. There is no remaining dependence on the radius or its sign except through the evaluation points. In particular the momentum label $D$ in (3) was summed before estimating derivatives. Treating its separate neighbours as independent large terms would lose the smooth difference in (1).

## 4. The limit

Extend $J_a$ to every point by applying (1) to translations of the original smooth data. Its spatial derivatives through order eleven are uniformly bounded because a centred difference of a smooth function is bounded by a fixed multiple of the supremum of its first derivative. For fixed $x,j$ the function

$$
 b(t)=[f(x)g(x+t e_j)-g(x)f(x+t e_j)]
       F_j(J_a(x),J_a(x+t e_j))
$$

therefore has a uniform eleventh derivative bound. Expand through degree ten. Antisymmetry removes even powers in $\sum_{m\in\pm S} c_m^3 b(ma)$, and (2) removes every remaining Taylor term. The remainder is $O(a^{11})$. Equations (3) and (4) now give $O(\hbar^2 a^{-6}a^{-3}a^{11})=O(\hbar^2 a^2)$ after summing the sites.

For the classical part the discrete variational derivatives converge at second order. To see this, vary the discrete density and move each difference off the variation using $\delta_j^\ast=-\delta_j$ in the grid sum. The resulting expressions have only a fixed number of differences on smooth products and inverses. Each difference approximates its continuum derivative to $O(a^2)$ including in any fixed lower derivative norm by Taylor expansion on the smooth extensions. Thus $\partial_q H_f^a$ is $a^3$ times the continuum variational derivative plus $O(a^5)$, and $\partial_p H_f^a$ has error $O(a^2)$. Periodic quadrature gives the same order for the bracket.

In the continuum the [classical constraints](../Record-Law/Selection.md) are first class. Solving them regularly for the four reference momenta yields equivalent constraints, including $P_0+H$. Its self-bracket vanishes on the constraint surface and contains no reference momenta, giving $`\{H_f,H_g\}=\partial_f H_g-\partial_g H_f`$ on the reduced chart. At a constant clock $\partial_f H=-H D_i\partial_i f/v$ from the implicit reduction. The same expression with ordinary differences is the discrete clock derivative and converges at second order. This proves the stated claim for both the commutator and the equal-clock curvature.

## 5. A nonzero check on smooth fields

Set $h=I$, $\pi^{11}=\sin x^1$ with all other components zero, $f=1$ and $g=\sin x^1$. Adding one to $g$ gives the same bracket with nonnegative advances. Choose $c_0=-8$ to stay on the positive dust branch for small $a$. Only links along axis one survive the smearing. The [script](../../collection/Quantum-Slice/rodlimit.py) contracts the twelve shared metric labels directly, including the derivatives of $1/v$. In (4) it obtains $`F_1=-22\,\delta_1\pi^{11}(y)`$ on these data. The contraction is linear in $\pi^{11}(y)$ and its difference, and the coefficient of the undifferentiated value vanishes.

Writing $B_a=2\sum_{m>0} c_m\sin(ma)/a$, the correction divided by $\hbar^2$ and coordinate volume is therefore

$$
 \frac{11}{4} B_a a^{-9}\sum_{m>0} c_m^3\sin(ma).
$$

Here the average of $(\sin y^1-\sin x^1)\cos y^1$ for $y=x+ma e_1$ is $\sin(ma)/2$. Nearest neighbours give $11a^{-8}/32$ to leading order. The six radii give $`-11a^2/(4\cdot11!\,Z^3)`$, approximately $`-10.930989\,a^2`$. Run `python -B rodlimit.py` with Python 3.10 or later and assertions enabled. The [replay](../../collection/Quantum-Slice/rodlimit.txt) evaluates this Fourier expression at high precision. It uses analytic grid averages, without allocating a large three-dimensional mesh.

## 6. Are six radii necessary?

**Yes, within (1) for fixed normalized coefficients on any finite set of positive odd radii and their negatives.** The common-site proof works unchanged throughout that class. In the Fourier test $B_a\to1$. If the first nonzero odd moment of the cubes has degree $2k+1\le9$, the correction has a nonzero leading coefficient at power $a^{2k-8}$. It therefore either diverges or tends to a nonzero constant. Thus all five cancellations in (2) are necessary as well as sufficient for the correction to tend to zero on every smooth input.

With $L\le5$ distinct radii, the first $L$ cancellations form a square Vandermonde system on $m^2$ for the unknowns $m c_m^3$. They force every weight to vanish, contradicting derivative normalization. This proves the lower bound. It leaves open stencils with triangles, spacing-dependent weights or a different discretization of $D$.

**Limits of the result.** The cancellation requires smooth fields and smooth advances across the stencil. Single-site advances, grid-scale oscillations and fluctuations of quantum fields need their own analysis. The proof uses the quadratic momentum degree at a common clock reading. It gives no control of higher Moyal terms at nonzero clock gradients, exact finite-mesh covariance, convergence of ordered products of updates or path independence at finite time.
