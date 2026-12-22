[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Four.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Four identical fields can measure both time and position

**Bounded Observer · 21 December 2026 · [D] Conditional result for review**  
[Guide](README.md) · [Gravity](Curvature.md) · [Alternatives](Blank.md) · [Lean](../../collection/Joint-Geometry/Four.lean) · [Checks](../../collection/Joint-Geometry/transport.py)

## 1. The premise

There are already four reference fields in the gravity argument. Give all four the **same** smooth scalar energy per volume $h(q,W)$, added separately. Here $q$ is momentum per volume and $W$ is half the squared spatial gradient. At weak load use the positive response of the [ruler](Ruler.md). In the gravity proof three fields mark positions and the fourth, spatially constant with $h_q\ne0$, fills the energy. Those initial data must still be admitted. No fundamental difference between the fourth field and the others is needed.

Write $E=h_qh_W-\beta q$. After the canonical translations in the gravity result, on the initial constraints the bracket flux is

```math
\mathcal L=\sum_{a=1}^4 E(q_a,W_a)\nabla\phi_a,\qquad
2\,dN(\mathcal L)+N\mathrm{div}\,\mathcal L=0.
```

Require a smooth lapse $N$ nonzero at the marked point for each of the preparations below. At a zero of the flux we must have $`\mathrm{div}\,\mathcal L=0`$. The lapse and its derivatives may be different in the two preparations.

**Result.** On every load admitting these two preparations, consistency forces
$$\boxed{h_q(q,W)h_W(q,W)=\beta q.}$$
This works pointwise in load. No blank gradient, known nonzero calibration, bound on lapse variation or path between different loads is required for this step. Equality of the four response functions and availability of the preparations do the work.

## 2. Arrange the four marks

Take $q$ common, $W>0$, and four covectors $k_a$ pointing to the vertices of a regular tetrahedron, each with squared length $2W$. In an orthonormal frame use the four sign patterns
$$(+,+,+),\quad (+,-,-),\quad (-,+,-),\quad (-,-,+)$$
times $\sqrt{2W/3}$. Their sum is zero. Set $d\phi_a=k_a$ at the point. Both the initial momentum current and $\mathcal L$ vanish there irrespective of $E$. Any three gradients are independent.

Let $T=\frac14\sum_a\phi_a$ and $R_i=\phi_i-\phi_4$ for $i=1,2,3$. In the normal direction the four rates are $h_q$. Thus $T$ has zero spatial gradient and rate $h_q$, and the $R_i$ have zero normal rates and independent spatial gradients. Their spatial determinant has magnitude $16(2W/3)^{3/2}$. This gives one clock and three spatial readings locally if $h_q\ne0$. The transformed energies need not be separately additive in these new combinations.

Choose a unit axis $n$ perpendicular to $k_1$. Compare two preparations with the same metric and first derivatives at the point, same $q_a$ and first derivatives of $q_a$, and same field gradients. Change only the Hessian of field 1 among the scalar Hessians, by $`\kappa\,n\otimes n`$ for $\kappa\ne0$. The difference in $`\mathrm{div}\,\mathcal L`$ is

```math
\kappa\{E(q,W)+E_W(q,W)(k_1\cdot n)^2\}=\kappa E(q,W).
```

The Laplacian changes by $\kappa$ and the change in the derivative of $W_1$ is zero. The two divergences must both vanish. This proves the result.

A perpendicular variation avoids bounding any derivative of the response. The equality extends by continuity to the closure of the tested set. Where $h_{qq}>0$, a zero of $h_q$ at fixed $W$ is isolated in $q$. Nearby accessible loads cover it by continuity.

## 3. Realizing the initial data

Use $x$ along $n$, metric $dx^2+B_{AB}(x)dy^A dy^B$, with $B(0)=I$. Choose constant $q_a=q$ and fields affine in these coordinates except for adding $\kappa x^2/2$ to field 1 in one preparation. All sources depend only on $x$ by shift symmetry. The transverse dependence of the fields themselves is allowed.

As in [the local construction](Blank.md), choose $X^{AB}$ freely. The momentum constraint solves for the three derivatives of $X^{xj}$ with unit principal coefficient. Prescribe the trace-free part of $B''$. The scalar constraint solves for its trace because the coefficient of $\mathrm{tr}(B^{-1}B'')$ is $\gamma\ne0$. The resulting ordinary differential equations admit smooth local data in both cases with the same initial $X,B,B'$. At the centre the energy source is $4h(q,W)$ in both. The required gravitational point must be in the region of the gravity theorem and allow this energy. For example, with $X=tI$ the required scalar curvature is $(c+4h-3\beta t^2/(2\gamma))/\gamma$ in the notation of [the reference equations](Blank.md). Pick an eigenaxis of $Y$ as $n$ and rotate the tetrahedron accordingly. Shrink the patch to stay within the open domain. The reference readings remain independent by continuity.

## 4. What extra observation would select a free scalar?

The gravitational bracket now reproduces the ordinary spatial momentum constraint with the common factor $\beta$ on the accessible ranges, including for arbitrary lapse smearings. At this stage at least two laws survive for $\beta=1$:
$$h_{\rm free}=q^2/2+W,\qquad h_{\rm nl}=\sqrt{(1+q^2)(1+2W)}-1.$$
Both give $h_qh_W=q$. Their loaded speeds differ. The clock built from the marks supplies a second comparison that needs no travel-time measurement.

At a fixed point keep the metric, lapse normalization, shift and four gradients fixed. With zero shift and unit lapse the instantaneous rate of the average reading is $\dot T=\sum_a h_q(q_a,W_a)/4$. Transfer an infinitesimal momentum per volume from field 2 to field 1, holding the total fixed. The change per unit transfer is

```math
4\partial_\delta\dot T|_0=h_{qq}(q_1,W_1)-h_{qq}(q_2,W_2).
```

This is a comparison of initial rates. Gravitational data may be adjusted to stay on the constraint surface. It assumes the rate is measured against the **same independent normalization** in both preparations. Using $T$ to define unit time would make this test circular.

**Conditional converse.** Require this single differential response to vanish at independently chosen pairs of loads on a connected small rectangular range containing the origin. The equal-load tetrahedron alone cannot test this. Then $h_{qq}=a>0$ is constant. Integrate to $h=a q^2/2+u(W)q+v(W)$. In $h_qh_W=\beta q$ the quadratic coefficient gives $a u'=0$, the linear coefficient gives $a v'=\beta$, and the constant coefficient gives $u v'=0$. Hence
$$\boxed{h=a q^2/2+(\beta/a)W+v(0).}$$
The positive quadratic law follows from this additional response condition and the flux law. No assumption about every wave direction at every load enters here. Without the flux law, the transfer measures only $h_{qq}$.

For $q_1=q_2=0$ and gradient lengths $3/4$ and $1/2$, the free derivative is zero. For the nonlinear law it is $(5/4-\sqrt{5}/2)/4\simeq0.03299$ in these units. The two other fields may carry time rates. This comparison concerns two mathematical models of a material mark. It is neither a measured effect nor a distinctive prediction of one complete theory of nature.

## 5. Finite tolerances

If the nonzero rates are bounded away from zero, let the inferred divergence at the two balanced centres have absolute errors bounded by $d_0,d_1$, including rate and alignment uncertainties. Then $|E|\le(d_0+d_1)/|\kappa|$ when both are consistent with zero to those tolerances. More explicitly, if $|\mathcal L|\le l$, $\lVert d\log |N|\rVert\le K$ and $`|2\,dN(\mathcal L)/N+\mathrm{div}\,\mathcal L|\le r`$, each divergence has magnitude at most $r+2Kl$. Any independent mismatch in the predicted difference between preparations also enters the numerator. A near-cancellation of spatial flux alone is insufficient.

[Formal checks](../../collection/Joint-Geometry/Four.lean) cover the determinant, cancellation argument, transfer and coefficient identities. The continuum construction and operational access remain written hypotheses and arguments. [Reproducible examples](../../collection/Joint-Geometry/transport.txt) include a law that fails, a nonlinear survivor and a pair of distinct rates. [Circuit](Circuit.md) treats a different clock species.
