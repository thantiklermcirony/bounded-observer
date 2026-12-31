# Reading the degree from finite evidence

Assume the [stated apparatus](Main.md), a certified cap $B$ and a smooth step $u$. Use [truncated averages](Averages.md). Here is a search with a strict stopping test.

Take a low Fourier block $P$ on $`\|n\|_\infty\le K`$. From the measured intervals form a lower bound $e$ on $E(P)$ and an upper bound $D$ on $`\sum |n|\,|u_n|`$ in this block. Both are elementary using the triangle inequality. Put $\delta=B-e$. If the intervals are consistent, the unmeasured field costs at most $\delta$ by orthogonality. Try $R\ge1$, $0<2\rho R\le3$ and require
$$
 Q=\rho R D+
 \sqrt{\left(\frac{2\pi}{3m_R}+2\rho^2R^2\right)\delta}<1 .
$$
The low block varies by at most $\rho R D$ from its central value. Standard deviations add subadditively by the triangle inequality for centered fields. The lemma bounds the other standard deviation. This works at **every** scale $`0<t\le\rho`$ with this same fixed $R$. The unit length gives $|A_{t,R}u|\ge\sqrt{1-Q^2}$ and normalization along the interval preserves degree. If $`B-E(u)<c_*`$, first take $K$ large and the low block accurate, then $R$ large and finally $\rho$ small. The strict test succeeds in that order.

## Turning the average into a finite list

At the chosen scale the pushed-forward probability has density bounded by

```math
 C^2=(2\pi)^3\,4/(\pi^2 m_R\rho^3)
```

relative to normalized torus measure. There is no overlap since $\rho R\le1.5<\pi$. Its $L^2$ norm is at most $C$. Hence truncating the average to $`\|n\|_\infty\le M`$ has uniform error at most $C\sqrt{B/(M+1)^3}$, by Cauchy–Schwarz on the discarded field. Choose $M\ge K$ so this error, all absolute coefficient errors and finite multiplier evaluation errors sum to less than $\sqrt{1-Q^2}$. Multipliers are compact integrals of a smooth density over the ball, computable to positive accuracy by subdivision with boundary enclosures. Keep conjugate symmetry. The straight path to the resulting real trigonometric polynomial misses zero.

Finally subdivide a period cell into oriented tetrahedra with matching opposite faces. The sum of frequency lengths times coefficient norms of the polynomial bounds its Lipschitz constant. Choose mesh diameter times this bound plus vertex rounding below the remaining norm margin. Linear interpolation of these rational vertices still avoids zero. Choose a rational ray avoiding all lower-dimensional faces and images of rank below three, and transverse to each intersected affine three-face in the target. The excluded directions have empty interior and the conditions are testable by finite linear algebra. Count intersections of the positive ray with the images of the domain tetrahedra with signs given by the determinant of the outward direction followed by the three oriented image edges. This is the degree by a regular value of radial projection.

All tests above have strict slack, so rational outward enclosures and a dovetailed enumeration of cutoffs and precisions suffice. The [endpoint certificate](Endpoint.md) supplies a separate route for any cap at or below $`c_*`$. If the total is independently known exactly, set $B=E(u)$ and the strict test eventually works for each target, regardless of its cost. Repeated bounded unbiased readings with a common reference can supply confidence regions by allocating a summable error budget to successive batches. On simultaneous coverage, any returned answer is sound. For eventual stopping use fresh batches with accuracy tending to zero, repeating earlier candidate settings and discarding each unsuccessful batch. With summable failure probabilities only finitely many batches miss almost surely. The required accuracy of the external cap remains a separate hypothesis.

## A checkable example

For $u=(\cos x_1,\sin x_1,0,0)$, $E=1$ and $D=\sqrt2$ already at $K=1$. Even with $B=1.25$, $R=3$ and $\rho=1/32$, the test passes. With $`B=1+c_*`$ the [local change](Bubble.md) proves that **no** finite tolerance can certify the degree here. Both examples refer to the same field.

[Numbers](margin.txt) · [What changes with the apparatus](Interface.md)
