[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Turn/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Where the bounce fails a local test

[R104](../README.md) · [Gravity proof](../Gravity/README.md) · [Stiff clocks](../Closure/README.md) · [Original R101 law](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Port/README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R104/Turn/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R104/Turn/results.txt)

The R101 construction is a result about an ordered ladder and a homogeneous cell. One more question decides whether it can also be a local gravitational law in the regular class considered here. Can the cell turn around if disturbances in the material inside it have nonnegative gradient energy?

## 1. A sign test independent of the equation of state

Use the [classified constraint](../Gravity/README.md) in the translated canonical variables with $b>0$. Assume a spatially flat isotropic sheet, homogeneous fields, no boundary flux, normalized lapse one and zero shift. Spatial derivatives are set to zero **after** imposing local consistency. In the normal frame define

```math
v=M_p,\qquad G_{AB}=M_{u_1^A u_1^B}\big|_{u=0}.
```

Differentiate the matter current equation in $u_1^B$ at zero. By rotational symmetry $M_{u_i^A}=0$ there. Thus $Gv=bp$. Any axis gives the same $G$. This is the only matter identity we need.

Let $V$ be the physical metric volume of a fixed comoving cell. For $P=\ell I$ the symplectic potential of the metric is $`2\ell\,dV`$, so its volume momentum is $p_V=2\ell$. With scalar cell momenta $\Pi=Vp$ the reduced Hamiltonian constraint and normalized expansion rate are

$$
C=V[-3bp_V^2/8+M(\phi,\Pi/V,0)],\qquad
H=\dot V/(3V)=-bp_V/4,\qquad H^2=b M/6 .
$$

At fixed $\Pi,\phi,p_V$ the on-shell equation gives $\dot p_V=-\partial_V C=p\cdot v$. It does not require conservation of $\Pi$. Hence

$$
\boxed{\dot H=-\tfrac b4 p\cdot v=-\tfrac14 v^\top G v\le0\quad\text{if}\quad G\succeq0.}
$$

This is the familiar flat Einstein focusing obstruction expressed through the differentiated constraint. A negative potential can permit $H=0$. With the stated sign even a passage through zero cannot go from contraction to expansion. Nonnegative gradient energy is an explicit hypothesis. We do not infer full stability from it. No common scalar speed, convex potential, shift symmetry, stiff source or absence of scalar interactions was used.

A common positive lapse factor multiplies the velocities on the constrained orbit. It preserves the sign of $dV$ and the order of successive physical volumes. The numerical value of a time derivative away from a turn can change. A zero or singular factor falls outside this equivalence. A change of the operational meaning of volume is a separate hypothesis.

## 2. One obstruction for every hopping tail

Use the same time and density units throughout the comparison. For example, with $b=1$ write $\rho=16\pi G_{\rm N}\rho_{\rm physical}$ so that the low-density coefficient is $1/6$. Take $y=\rho/\rho_c$, $c=4q/(1+q)^2<1$ and $`-1<q<1`$. The R101 curve in matched units is

$$
H^2=\tfrac{b\rho_c}{6} f(y),\qquad f(y)=y(1-y)(1-cy)^2,\qquad
\beta(y)=f'(y)=(1-cy)[1-(2+3c)y+4cy^2].
$$

With a conserved stiff source $\rho=D/V^2$, differentiation on either moving branch gives $\dot H=-b\rho\beta(y)/2$. At a smooth join take the limit from the moving branches, without dividing by zero at the join. Since $\beta(1)=-(1-c)^2$, the proposed bounce needs $\dot H=b\rho_c(1-c)^2/2>0$. This contradicts the boxed identity for every allowed $q$. Joining at finite time is an additional choice of solution. The squared expansion equation alone does not force a join.

The contradiction persists for *any* smooth flat contraction-to-expansion history under section 1, even if one allows $M$ to differ from the reference stiff density. [Closure](../Closure/README.md) finds the earlier kinetic failure when one tries to manufacture this exact history using conserved scalar charges in Einstein gravity. A separate sign failure already appears when the metric law is changed directly.

## 3. A spatial witness the homogeneous curve cannot see

Try the simplest local extension $`U=b\mathrm{tr}\,P_{\rm TF}^2-W(\ell)+M`$, $`\ell=\mathrm{tr}\,P/3`$, $P_{\rm TF}=P-\ell I$. Leave the matter current standard. Then

```math
A=2b P_{\rm TF}+\tfrac23 W'(\ell)I,\qquad
J^i\big|_{D=0}=2(b-W''/3)\partial_i\ell .
```

Take $W=\rho_c y(\theta)$ with the R101 symbol and $\theta=\kappa\ell$. The sign of $\kappa$ is immaterial. Use $B=1/(1-c)$, $y=B\sin^2(\theta/2)/(1+(B-1)\sin^2(\theta/2))$. The low-density match is $\rho_c\kappa^2 B=6b$. Since $(dy/d\theta)^2=B f(y)$ we get $W''/(3b)=\beta(y)$ by continuity. Here $\beta$ is a derivative of the chosen symbol. It is **not** assumed to be the structure function of a consistent spacetime algebra.

Set the scalar gradients to zero. At a point choose $\partial_1 P^{22}=3$ and set all other momentum derivatives to zero in a normal frame. The divergence is zero while $\partial_1\ell=1$. Adjust curvature and its derivative as in the [jet construction](../Gravity/README.md). With isotropic $P$ at the peak and $M=\rho_c$, both $R$ and $\partial_iR$ may be zero there for constant matter data. At this point

$$
J^1=2b[1+(1-c)^2]\ge2b .
$$

For $q=-1/3,0,1/3$, the residuals divided by $2b$ are $17,2,17/16$. Shrinking the gradient scales the failure linearly. It vanishes on exactly homogeneous data. Adjusting just the trace term can fail arbitrarily far below the peak. At $c=-1/2$ the first-order correction to $\beta$ vanishes, but the quadratic one survives. The full classification excludes compensating shear changes **within its derivative class**.

## 4. A whole initial sheet, with no appeal to formal jets

The direct failure can even be exhibited on smooth periodic data. Use a flat three-torus with periods $2\pi$, coordinates $(x,y_2,y_3)$ and a free scalar $M=(p^2+b|u|^2)/2$. Choose $`\ell_*`$ at the peak of $W$, and take

```math
P=\mathrm{diag}(\ell_*,\ell_*+3\epsilon\sin x,\ell_*),\quad
\ell=\ell_*+\epsilon\sin x,\quad \phi=\mathrm{const},\quad
p(x)=\sqrt{2[W(\ell)-6b\epsilon^2\sin^2 x]} .
```

For every fixed allowed $q$ choose $\epsilon>0$ so small that the radicand is positive and $W''<0$ throughout the sampled interval. Both conditions hold at the centre by strict inequalities. The divergence vanishes exactly, $`\mathrm{tr}\,P_{\rm TF}^2=6\epsilon^2\sin^2 x`$, and **both constraints hold everywhere**. Now choose lapses $1$ and $2+\sin x$, both future oriented. Their bracket divided by the coordinate volume is

$$
2\epsilon\left\langle(b-W''/3)\cos^2 x\right\rangle>b\epsilon .
$$

The brackets of first-class constraints must vanish on this initial sheet. The positive result directly violates that requirement. Replacing the second lapse by $2+\delta\sin x$ with any positive $\delta<2$ scales the violation by $\delta$. This example tests the explicit trace replacement even if one contests the general jet assumption.

## 5. What the test leaves open

The result does not apply to general loop quantum cosmology, all effective theories or a finite quantum web. The [soluble quantum model of Ashtekar, Corichi and Singh](https://arxiv.org/abs/0710.3565) treats a reduced system. For the distinction between symmetry reduction and the full covariance problem see [Bojowald, Brahma and Reyes](https://arxiv.org/abs/1507.00329). Our witness concerns the explicitly stated extension only.

Positive spatial curvature can change the sign test. For example with $b=1$ and $M=6/L^2$ the closed vacuum solution $a=L\cosh(t/L)$ satisfies $H^2+1/a^2=1/L^2$ and $\dot H=1/a^2>0$. This is a check on the flatness premise and has no stiff density peak. Spatial derivative couplings beyond scalar curvature, other constrained degrees of freedom, a different volume observable, nonlocal dynamics or a preferred time may evade different steps. Each requires its own model of the reader and the observable it reports.

## 6. Does unequal expansion rescue the same theory?

The sign result extends to homogeneous flat Bianchi I with homogeneous scalars, even before the momentum translation. Use the original $k(\phi), M_0$ and $`v=(M_0)_p`$, $`G=(M_0)_{u_1 u_1}`$ at zero gradients in an orthonormal frame. Write $S=P-\ell I$ in mixed components. Splitting the spatial metric into a volume and a unit-determinant shape gives $p_V=2\ell$ as before. The shape part of the symplectic potential is $`V\mathrm{tr}(S\,\bar h^{-1}d\bar h)`$ for unit-determinant $\bar h$. Thus $VS$ is held fixed when differentiating in volume at fixed shape and shape momenta.

$$
C/V=b\mathrm{tr}(S^2)-3b p_V^2/8-3k p_V/4+M_0,\qquad
Gv=bp+dk .
$$

The second equation follows from the untranslated current identity. Volume differentiation and the scalar equation give

$$
H=-(b p_V+k)/4,\qquad \dot p_V=2b\mathrm{tr}(S^2)+p\cdot v,\qquad \dot k=dk\cdot v.
$$

It follows that
$$
\dot H=-\tfrac12 b^2\mathrm{tr}(S^2)-\tfrac14 v^\top Gv .
$$

Unequal expansion only strengthens the sign bound. This algebra also covers the degenerate $b=0$ sector of the classification without claiming that sector propagates physical metric waves. The bound concerns mean volume. An individual directional scale factor can turn while mean expansion decreases.
