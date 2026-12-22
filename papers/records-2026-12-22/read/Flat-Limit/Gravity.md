[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Gravity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One more derivative tests the competing gravity law

**Analytic note · 21 December 2026**  
[Guide](README.md) · [Lean algebra](../../collection/Flat-Limit/PlaneCheck.lean) · [Checks](../../collection/Flat-Limit/PlaneCheck-log.txt) · [Earlier counterexample](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/WorkAccess.md#2-what-even-unrestricted-matter-gradients-can-miss)

The earlier counterexample matches all allowed first stress-gradient changes at an event and fails a desired reciprocity condition. Its authors explicitly left open whether those data can extend to a smooth solution. Here is a test of that extension. It uses symmetry of second derivatives of scalar readings. It does not invoke extremal entropy.

## 1 · A single nonzero curl rules out the original extra term on a connected patch

Use the project's $+---$ conventions. Let $S$ be electromagnetic stress, $F$ the field and $`j=\mathrm{div}\,F`$ in the project's Maxwell convention. Assume material force balance $\nabla\cdot T=Fj$ and $\nabla\cdot S=-Fj$. Put $T=G-S+I S$, where $G$ is the Einstein tensor and the competing term uses $I=R_{abcd}F^{ab}F^{cd}/4$ in the earlier model. Its balance on an open patch requires

```math
S^{\mu\nu}\partial_\mu I=I F^\nu{}_\rho j^\rho.
```

Where $S$ is invertible define the covector $\omega$ by $`S^{\mu\nu}\omega_\mu=F^\nu{}_\rho j^\rho`$. Then $dI=I\omega$, hence $`I\,d\omega=0`$. Along any piecewise smooth path the value of $I$ is transported by multiplication by $\exp\int\omega$. **One point with nonzero $d\omega$ forces $I=0$ throughout its connected invertible patch.** In particular a simultaneous observation of nonzero $I$ and nonzero curl anywhere on that patch excludes the competing law. A nonzero period on a closed loop also suffices over the reals.

If $\omega$ is exact, the scalar equation permits $I=C\exp f$ for $\omega=df$. Consistency of that scalar with the actual curvature is another requirement. A curl-free measurement alone does not select the law. Null fields and zeros of the stress determinant are outside this argument.

## 2 · A larger class with two arbitrary scalar coefficients

Let $A^{\mu\nu}(g,R)$ be a separately divergence-free purely gravitational tensor. Consider
$$T^{\mu\nu}=A^{\mu\nu}-S^{\mu\nu}+u(g,R,F)S^{\mu\nu}+v(g,R,F)g^{\mu\nu}.$$
Assume smooth solutions on a neighbourhood, ordinary Maxwell current, the above force balance and twice differentiable scalar coefficients. No separate restriction on how they depend on curvature is needed. With the last index lowered the equation becomes

```math
S^\mu{}_\nu\,\partial_\mu u+\partial_\nu v=u F_{\nu\rho}j^\rho.
```

Work at an event where $\nabla F=0$, so $j=0$ and $\nabla S=0$. Take an orthonormal frame in which $F_{01}=E$ and $F_{23}=B$ are the only independent components. This covers a non-null field in a principal frame. The mixed stress acts with the same eigenvalue $a$ in slots 0 and 1 and with the same opposite eigenvalue in slots 2 and 3. Take covariant derivatives of the **full** equation before evaluating at the event. In normal coordinates the 1 derivative of row 0 and the 0 derivative of row 1 give

```math
a\,u_{;10}+v_{;10}=u E\nabla_1j^1,\qquad
a\,u_{;01}+v_{;01}=-u E\nabla_0j^0.
```

Scalar Hessians are symmetric. Therefore
$$\boxed{u E(\nabla_0j^0+\nabla_1j^1)=0.}$$
Exchanging the planes gives the corresponding product with $B$ and $\nabla_2j^2+\nabla_3j^3$. Current conservation makes the two partial divergences opposite. It does not require either to vanish individually. A nonzero partial divergence and nonzero field in either plane force $u=0$ at the event.

With errors at most $\delta$ on each full mixed derivative equation and an independently certified lower bound $e>0$ on the absolute field times partial divergence, $|u|\le2\delta/e$. Deviations from $\nabla F=0$, including their products with unknown coefficient gradients, would have to be bounded in that budget. The [formal checks](../../collection/Flat-Limit/PlaneCheck.lean) cover the scalar cancellation, stability estimate and stream arithmetic. No physical error budget has been measured.

## 3 · This is a meaningful access condition

For example, one can vary the derivative of $j$ by the diagonal array $(1,0,-1,0)$ in the frame above. The trace is zero. Locally the potential variation $\delta A_0=-x^0(x^2)^2/2$, with other components zero, leaves the field and its first derivatives unchanged at the origin. It adds $\delta F_{02}=x^0 x^2$, hence leading current changes $\delta j^0=x^0$ and $\delta j^2=-x^2$. Terms from a fixed curved background do not change these derivative differences at the origin.

The same array is compatible with the matter test at the level of jets. For $s=\pm1$ take unit velocities $U_s=(5/4,0,3s/4,0)$ and covectors $W_s=(2/5,0,-2s/3,0)$. At each velocity take equal populations with opposite charges $q=\pm1$. Add $qW_s/2$ to their density gradients, keeping the density values and velocity derivatives unchanged. Each contraction $W_s(U_s)$ vanishes. The stress gradient changes cancel between charges. Current derivative changes sum to $\sum_s U_s\otimes W_s=\mathrm{diag}(1,0,-1,0)$. These differences can be scaled down. This supplies a kinematic consistency check, not a proof of free access in the coupled gravitational equations.

**The exact extra hypothesis.** If a dense set of tested $(g,R,F)$ values admits smooth realizations with vanishing first field derivative and a nonzero plane test, continuity makes $u$ identically zero on that domain since it cannot depend on field derivatives. The differential equation then forces $v$ constant on each connected solution staying in that domain. With only one realization the two-coefficient conclusion is pointwise. Constancy across unrelated solutions needs more.

If the pure part is separately assumed to be a universal smooth natural symmetric tensor of the metric through differential order two in four spacetime dimensions and identically divergence-free, [Lovelock's theorem](https://arxiv.org/abs/1005.2386) already gives $A=\alpha G+\beta g$. For $\alpha\ne0$ this yields the standard Einstein–Maxwell form with a solution-constant metric term in this restricted class. See also [Navarro and Sancho](https://arxiv.org/abs/1201.3504) for an independent natural-tensor characterization. The selection above attacks the mixed scalar loophole. It does not derive the dimension, matter balance, Maxwell current, separate pure gravity identity, accessibility, coupling or a cosmological initial condition. General nonminimal tensor couplings and memory are outside the class.
