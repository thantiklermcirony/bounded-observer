[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Tilt.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a quantum clock start at different times in different places?

**Bounded Observer · Main technical result · Written proof for review · 21 December 2026**  
[Guide](README.md) · [Four free fields](Common.md) · [Reduction](Reduction.md) · [Equal-time construction](RodLimit.md) · [Sample offsets](../../collection/Quantum-Slice/split.py) · [Checks](../../collection/Quantum-Slice/split.txt) · [Limit on physical interpretation](Edges.md)

A material clock that is set ahead on one side of a room has a nonzero spatial gradient. Solving for the momenta of the clock and position marks can then turn a quadratic energy into a square root. Simple arguments discarding high powers of quantum corrections cease to work.

**Result.** On the regular smooth branch described below there is a spatial sampling rule for which the curvature of quantum clock updates tends to zero **as a Weyl symbol, coefficient by coefficient in a formal expansion in $\hbar$**. For any fixed finite order one can use fixed offsets in cells. A single mesh-dependent sequence works coefficientwise to all orders. At a constant clock reading a simpler asymmetric rule kills the quantum bracket correction exactly at every sufficiently large mesh size, leaving classical discretization error.

This is a result on the functions used to specify quantum operators. It establishes neither convergence of an infinite series at a physical value of $\hbar$ nor convergence on physical quantum states. The construction is flexible enough to preserve other smooth local classical brackets too. It cannot select the observed laws by itself.

## 1. Apply the test to the actual reduced density

Use the notation of [the finite reduction](Reduction.md), with one dust clock $T$, three canonical scalar rods and all six independent metric pairs. Put $v=\sqrt{\det h}$, $\tau_i=\partial_iT$, $L=\sqrt{1+h^{ij}\tau_i\tau_j}$ and
$$
C=C_{\rm gr}+\tfrac v2\sum_i h^{ii},\qquad
U=C+|D|^2/(2v),\qquad
B=L+D\cdot\tau/v,\qquad A=|\tau|^2/v .
$$
The last norms and dot product use the chosen rod species, with $D$ the gravitational spatial constraint density. Solving $P_0=-H$ and $P_i=-D_i+H\tau_i$ gives
$$
U-BH+\tfrac12 A H^2=0,\qquad
H=\frac{2U}{B+\sqrt{B^2-2AU}} .
$$
Use a compact subset of the regular branch connected to $T$ constant, with positive metric eigenvalues, positive discriminant and positive denominator bounded away from zero. Positive clock momentum further requires $H<0$. The other root is outside this argument. In particular, for $v=1$, $\tau=(3/4,0,0)$, $C=-6$, and just $D_1$ varying from 0, the discriminant is $25/16-2(3/4)^2 C+2(5/4)(3/4)D_1$. The [check](../../collection/Quantum-Slice/split.txt) verifies nonzero products of third and fifth derivatives in $C,D_1$. This checks the nonpolynomial dependence, without assuming any particular contraction survives in the final sum.

For the classical smooth density the [first-class algebra](../Record-Law/Selection.md) and regular solution imply

```math
\partial_f H_g-\partial_g H_f-\{H_f,H_g\}=0,\qquad H_f=\int fH .
```

Indeed the full constraints are locally equivalent to four solved momenta. The bracket of the two constraints $P_0[f]+H_f$ and $P_0[g]+H_g$ vanishes on the surface and no longer contains reference momenta. This gives the identity at arbitrary reduced data on this branch. For dust the classical matter flux equation holds directly. The derivation concerns the rod chart, with clock profiles specified independently and no boundary terms.

## 2. A sampling choice

Take a periodic mesh of spacing $a$ in three dimensions. Retain the canonical metric coordinates and cell momenta $p_x=a^3\Pi_x$ with the off-diagonal factor of two as in [Reduction](Reduction.md). Use unit centred first differences, the expanded expression for $D$ in [RodLimit](RodLimit.md), and differences of Christoffel symbols for $R$. The configuration samples then extend at most two cells along each axis from the density centre, and momentum samples at most one. The clock profile is external to the remaining canonical pairs.

In every occurrence of momentum density, including under differences, substitute

```math
\Pi^{b}_x=\sum_s b_s\Pi_{x+s e_1},\qquad \sum b_s=1,\qquad \sum s b_s=0 .
```

Here and below $x$ labels sites. The generator is $H_f^a=\sum_x a^3 f_x H_x^a$. All Weyl products still use the original canonical pairs. This substitution changes the regulated Hamiltonian. It is **not** a canonical transformation. It introduces a coordinate direction at finite spacing. Its physical range shrinks in the limits used below.

For any fixed filter the fields and derivatives in the density have $O(a^2)$ error in every fixed smooth norm on fixed smooth data. The same holds for variational derivatives after accounting for the cell volume. In the variation move each filter and difference to its adjoint in the grid sum. Each adjoint has the same approximation order to the appropriate continuum operation. Smooth extensions by translations give this estimate even after a fixed number of further differences. The variational derivative in a coordinate carries $a^3$ and that in a cell momentum carries no volume factor. The bracket, the directional clock derivative and the classical curvature therefore have second-order consistency, using periodic quadrature.

## 3. The simple rule at a common reading

Set $b_4=2,\ b_8=-1$. At any pair of centres a contraction between the momentum block of one and the configuration block of the other requires a positive first-axis separation of at least $4-1-2=1$ **in that orientation**. The opposite contraction would require the reverse inequality. For a sufficiently large periodic mesh there is no overlap across periodic images. Thus every nonzero contraction for that pair differentiates momenta on the same side. At $\tau=0$ the density is quadratic in the momenta. Every odd term of order three or higher vanishes exactly. Smearing preserves the identity by bilinearity.

This is an alternative to [six odd radii](RodLimit.md), which retains centred momentum sampling and has a lower bound within that more restrictive class. It predicts no exact closure of the classical finite mesh bracket. On smooth data the equal-clock curvature symbol is $O(a^2)$ at fixed $\hbar$. At this clock reading the differential expressions are well defined on smooth compactly supported functions in the positive metric cone. No self-adjoint extension is selected.

## 4. A finite construction at nonzero tilt

Take a symmetric filter $b_{-s}=b_s$ with all offsets at least four cells from zero and gaps of at least seven cells between any two signed offsets. Take the mesh large enough that the displacement windows below are disjoint including periodic images. For each pair of centres $x,y$ a nonzero elementary contraction requires

```math
y-x=s e_1+d,\qquad \|d\|_\infty\le3 .
```

The offset $s$ is unique. A momentum derivative on one side supplies $b_s$ and one on the opposite side supplies $b_{-s}=b_s$. This is the reason for using equal weights at reflected offsets. In every contraction of order $r$ the **entire** weight is $b_s^r$. In particular all mixed orientations are included.

To bound the rest, view the density as a smooth local function of its inputs and differentiate with respect to individual samples. One differentiated configuration sample can cost at most $a^{-2}$, and a momentum sample at most $a^{-4}$ from conversion to density and one difference. Repeated derivatives obey the product bound by the chain rule, including derivatives of products in the curvature formula. Extract $a^{-6r}$, leaving nonnegative powers of $a$. With two cell volumes and the site sum the worst power is $a^{3-6r}$. All coefficients left after extraction are smooth functions of the local data, fixed relative indices $d$ and the two smearings. The summed, undifferentiated momentum values are the **same filtered fields** at each centre, independent of which derivative label was contracted.

In more detail, for each fixed $x,d$ the remaining sum over signed offsets is a finite sum of terms of the form
$$
\sum_s b_s^r F_{x,d,a}(as).
$$
The second argument of the two-centre data is evaluated by translation through $as e_1+ad$. Thus for a fixed filter the functions $F$ have spatial derivative bounds uniform in $a$ to any fixed order. No estimate assumes independent smoothness of arbitrary quantum configurations.

For odd $r\ge3$, impose

```math
\boxed{\quad \sum_s b_s^r s^k=0\quad(0\le k<K_r),\qquad K_r=6r-1 .\quad}
```

Taylor expansion through degree $K_r-1$ gives $O(a^{K_r})$ for the sum. Combining powers gives $O(a^2)$ for the whole coefficient of $\hbar^{r-1}$ in the normalized commutator. The ordinary clock derivatives have no explicit powers of $\hbar$ in this prescription. At $r=3$ an economical example has ten positive offsets $s=4,12,\ldots,76$ and their reflections. Put
$$
w_s=\left(\prod_{t>0,\ t\ne s}(s^2-t^2)\right)^{-1},\qquad
Z=\sum_{s>0}\sqrt[3]{w_s},\qquad b_{\pm s}=\sqrt[3]{w_s}/(2Z).
$$
The product and sum use just those ten radii. Interpolation in $s^2$ eliminates degrees 0 through 8 in that variable and reflection eliminates the odd powers of $s$. [Rational bounds](../../collection/Quantum-Slice/split.py) certify $Z\ne0$. The absolute weights sum to about 22.4. The test on a quartic and cubic polynomial below is a numerical check of the cancellation mechanism.

## 5. Simultaneous construction through any order

For $r=3,5,\ldots,2M+1$ list $K_r$ copies of $r$. Give each entry its own index $j=0,\dots,J-1$ and let $r_j$ be its value. Form a polynomial with coefficients $u_n$ by
$$
\sum_n u_n z^n=\prod_j (1+z^{3^j}-2^{1/r_j} z^{2\cdot3^j}).
$$
Each exponent has a unique ternary expansion. Thus raising **each coefficient separately** to an odd power $r$ gives the product with $2^{1/r_j}$ replaced by $2^{r/r_j}$. It has a zero of multiplicity at least $K_r$ at 1 from the matching factors. Applying $`(z\,d/dz)^k`$ at 1 proves the vanishing moments. The sum of the original coefficients is $\prod_j(2-2^{1/r_j})>0$. Place $u_n$ at positive offsets $s=4+8n$, reflect and normalize by twice their sum. Moments through the same degree vanish under this affine substitution, including after reflection. This proves the finite-order assertion.

There is also **one sequence** of meshes with convergence at each fixed formal order. Use dimensionless $a$ in a fixed coordinate box and let $M$ tend to infinity as slowly as $\lfloor(\log(1/a))^{1/3}\rfloor$. Then $J=O(M^2)$, the maximum offset and the sum of absolute weights are at most $\exp(O(J))=a^{-o(1)}$. The support in coordinates shrinks. The interpolation error is bounded in each fixed derivative norm by a constant times $a^2\sum |b_s|s^2=a^{2-o(1)}$. The same argument applies to the adjoint, including in the classical variation. The translated filtered data stay uniformly smooth and inside the regular branch for small enough $a$. For each fixed $r$ the Taylor remainder introduces at most another $a^{-o(1)}$ through $\sum |b_s|^r |s|^{K_r}$. The resulting curvature coefficient is $O(a^{2-o(1)})$. No bound uniform in $r$ is obtained.

## 6. What the construction buys and costs

For a simple nonquadratic check use $H=Q^4/4+(\Pi^b)^3/3$, $Q=\sin x_1$, smears $1,\sin x_1$ and a symmetric filter. The two third derivatives contract to $12(Q_x-Q_y)b_s^3$ times the volume and momentum scalings. The order-$`\hbar^2`$ term per coordinate volume is
$$
(4a^6)^{-1}\sum_s b_s^3(1-\cos(as)).
$$
Use a uniform phase average or any full periodic grid resolving the sine. The two offsets $\pm4$ give a divergence. The twenty offsets give a leading term $`a^{12}/(16 Z^3\,18!)`$. [The replay](../../collection/Quantum-Slice/split.txt) checks this on decreasing spacings using analytic phase averages. This probe tests the filter. It is separate from the written gravity argument.

The all-order construction has enormous support in cells and signed coefficients. The finite construction for order four alone uses 46 ternary factors. Sharp variations can be amplified. The prescription also suppresses quantum corrections in many unrelated smooth local systems. It does not derive the classical gravity law, a physical clock, its spectrum or a preferred regulator. Even strong evidence of selection on [a particular mesh](Scalar.md) cannot be used across all the prescriptions here.

The next question is which quantum states can actually carry the records. A continuum statement for **matrix elements** of reduced curvature on a specified family, with a physical energy and noise budget, is much stronger. [A scalar example](Edges.md) shows in detail how an energy ceiling can help on one bracket and fail on another. Neither a single equal-clock result nor an orderwise cancellation permits integrating a quantum evolution to a finite path in this metric model.
