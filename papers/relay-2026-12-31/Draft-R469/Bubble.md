# Changing degree in a small region

[Return to the theorem](Main.md)

Let $u$ be smooth, $p$ a point, and left translate $u(p)$ to $1$. This orthogonal change preserves energy and degree. Write $u(p+\lambda y)=1+\lambda(0,Vy)+O(\lambda^2|y|^2)$ locally, with a real $3\times3$ matrix $V$. Unit length makes the derivative purely imaginary. We use ordinary quaternion multiplication. Reversing the Pauli basis convention reverses a cross-product sign with no effect on the dot products below.

For $O\in O(3)$, let
$$
 q(y)=\frac{(|y|^2-1,2Oy)}{1+|y|^2},\qquad b=q-1 .
$$
The orientation on $S^3$ is outward normal first in scalar-first coordinates. The map on compactified space has degree $-\det O$ by the unique preimage of $-1$. Write its polar angle as $2\arctan(1/|y|)$ and multiply this angle by a fixed smooth nonnegative cutoff $\chi(|y|/R)$ equal to one up to 1, zero from 2 on, between zero and one throughout. Keep the original map near zero. Denote the result by $q_R$. This is a homotopy preserving degree by interpolation of the angle.

Put $R=\lambda^{-3/4}$ and multiply $u(x)$ on the right by $q_R((x-p)/\lambda)$ inside the chart, leaving $u$ unchanged elsewhere. Then
$$
 \deg u_\lambda=\deg u-\det O,\qquad
 E(u_\lambda)=E(u)+\frac3{2\pi}-\frac{\lambda}{\pi}\mathrm{tr}(O^\mathsf TV)+o(\lambda).
$$
Indeed multiplication adds degrees. The pullback of the volume class of $S^3$ to $S^3\times S^3$ has coefficient one on each of the two degree-three summands by restriction to the two factors. Also $u_\lambda\to u$ in $L^2$ since $2\lambda R\to0$.

If $V\ne0$, take a singular value decomposition in descending order and match the first two singular directions, choosing the sign of the last to give either determinant. The trace is at least $\sigma_1+\sigma_2-\sigma_3>0$. Every smooth nonconstant step has such a point. Thus even with equality in the allowance the two neighboring degrees can hide. When the step is constant the expansion gives the limiting price, and [the margin theorem](Endpoint.md) prevents getting there from below or at equality as the change shrinks.

## Calculation in Euclidean coordinates

Use the unnormalized transform $\widehat f(\xi)=\int f(y)e^{-iy\cdot\xi}dy$, $s=|\xi|$, and
$$
 \mathcal E(f)=(2\pi)^{-3}\int s^3|\widehat f|^2d\xi
 =\langle f,|D|^3 f\rangle_{\mathbb R^3}.
$$
This quadratic form uses ordinary spatial volume. Passing to the normalized torus will require another factor $(2\pi)^{-3}$. For $P_a=a/[\pi^2(a^2+|y|^2)^2]$, the inverse radial Fourier integral of $e^{-as}$ gives $P_a$ (integrate $s e^{-as}\sin(s|y|)$). Integrating $2\pi^2P_a$ from one to infinity gives $(1+|y|^2)^{-1}$ with transform $2\pi^2e^{-s}/s$. Differentiating in frequency gives

```math
 \widehat b=-4\pi^2\frac{e^{-s}}s\left(1,i(1+1/s)O\xi/s\right),\quad
 |D|^3 b=(4\pi^2\Delta P_1,-4\pi^2 O\nabla(P_1-\partial_aP_a|_{a=1}))
 =\frac{48q}{(1+|y|^2)^3}.
```

The transforms of the decaying fields can be read distributionally. All displayed energy integrals converge, including at the origin. The identities for the form also follow by smooth truncation, since the gradient and second derivatives converge in $L^2$ and the cubic seminorm squared is bounded by their norm product. Consequently
$$
 \mathcal E(b)=96\int_{\mathbb R^3}(1+|y|^2)^{-4}dy=12\pi^2 .
$$

## Error control and the sign

In rescaled coordinates the departure from the background is $b+d+h$ with $d=q_R-q$ and $h=(u(p+\lambda y)-1)(q_R-1)$, extended by zero for $h$ off support.

* For $r=|y|\ge R$, $d$ and its first two derivatives are bounded by $C r^{-1-j}$ for orders $j=0,1,2$, by differentiating the angle. Below $R$ they vanish. Thus $\mathcal E(d)=O(R^{-2})$ by the gradient and Hessian product bound. The cross pairing with $b$ is $O(R^{-4})$ by the explicit $|D|^3b$.
* For $j=0,1,2$, the derivatives of $h$ are bounded by $C\lambda(1+r)^{-j}$, using $\lambda R\to0$. Hence $\mathcal E(h)=O(\lambda^2\sqrt R)$. Together $\mathcal E(d+h)=o(\lambda)$.
* The remaining first variation is integrable by domination since $|h|/\lambda$ is bounded. For a purely imaginary quaternion $A$, $\langle q,A(q-1)\rangle=-\langle q,A\rangle$ by skew symmetry. Thus
$$
 2\langle |D|^3 b,h\rangle
 =-192\lambda\int\frac{(Oy)\cdot(Vy)}{(1+|y|^2)^4}dy+o(\lambda)
 =-8\pi^2\lambda\mathrm{tr}(O^\mathsf TV)+o(\lambda).
$$
The diagonal integral is $\pi^2/24$ by radial integration, and all mixed terms vanish.

## Back on the torus

Cubic energy is invariant under dilation in dimension three before the volume normalization. For a compact departure $g(x)$ supported in a small chart around $p$, compare periodic and Euclidean energies by writing the unnormalized form as

```math
 \lim_{a\downarrow0}a^{-1}\langle\nabla g,(I-P_a*)\nabla g\rangle .
```

Fourier multiplication proves this formula in both settings with the periodic kernel obtained by summing images against ordinary volume. The other images on support differences are bounded in sum by $Ca\sum_{\ell\ne0}|\ell|^{-4}$. The energy discrepancy before normalization is therefore $`O(\|\nabla g\|_1^2)`$. For the present $g=u_\lambda-u$ we have $`\|\nabla g\|_1=O(\lambda^2 R)`$ and $`\|g\|_1=O(\lambda^3R^2)`$ by the same decay estimates. The torus background cross term is $`O(\|g\|_1)`$ since $|D|^3u$ is bounded. Both errors are $o(\lambda)$. Division by $(2\pi)^3$ proves the stated expansion.

[Two changes can interact](Two.md) · [Integral checks](bubble.txt)
