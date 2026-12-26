# Why the original waves cannot keep a permanent local energy reserve

**Daniel John Murray · The Bounded Observer · R215 · Analytical draft**

[Guide](README.md) · [What changes with mass](Mass.md) · [The binding alternative](Bind.md)

Consider a reader whose path remains strictly inside every propagation cone with a uniform margin. Give the reader any fixed radius. In the R213 massless quartic model the time average of the total field energy inside that moving region tends to zero. Even allowing the radius to grow more slowly than the duration does not rescue a nonzero average.

This rules out an isolated record needing a sustained local positive energy floor in that model. It leaves transient readings, external supplies, cavities, arbitrarily sensitive readout, nonzero backgrounds at infinity and other dynamics open. The result applies both to equal and unequal fronts.

## 1 · Dynamical assumptions

On $\mathbb R^{1+3}$ take finitely many real fields with Lagrangian density

$$
 \mathcal L=\tfrac12\sum_i(t_i^2+2t_i\alpha_i\cdot g_i-g_i^T B_i g_i)-V(u),
 \quad t_i=\partial_t u_i,\quad g_i=\nabla u_i .
$$

The $\alpha_i$ are constant mixed coefficients. The $B_i$ are constant positive definite matrices. Spatial lengths in estimates use any convenient fixed coordinate norm. Each physical velocity cone is specified by the coefficients, with no assumption they coincide. Write

```math
 \pi_i=t_i+\alpha_i\cdot g_i,\quad j_i=B_i g_i-\alpha_i t_i,\quad
 \partial_t\pi_i=\mathrm{div}\,j_i-V_i,\quad V_i=\partial_{u_i}V .
```

The energy density $e=\sum_i(t_i^2+g_i^TB_i g_i)/2+V$ integrates to the conserved energy $E$ by multiplication by the velocities. Assume $V\ge0$ and $u\cdot\nabla V\ge4V$. A nonnegative homogeneous quartic including $\lambda X^2Y^2/2$ gives equality. Use global smooth finite-energy solutions with fields in the homogeneous Sobolev space obtained by completing compact data in the spatial gradient norm. In particular constants at infinity are excluded. The estimates first apply on any interval of smooth existence.

For the quartic with smooth compact initial data the full timeline exists. The cubic force is locally Lipschitz from $H^1$ to $L^2$ by the three-dimensional Sobolev bound. Linear evolution has a bounded energy estimate on finite intervals. Duhamel iteration is contractive on a bounded ball for a sufficiently short interval. Conservation controls the gradient and velocity, and the $L^2$ field norm grows at most by the velocity bound times duration. Differentiating once gives a linear estimate for the energy of first derivatives by the same product bound and induction gives higher regularity. No global theorem is asserted here for arbitrary higher powers.

## 2 · The dilation identity

For a Lipschitz path $c$ put $y=x-c(t)$, $r=|y|$ and $v=c'(t)$ where it exists. Define

$$
 D=\sum_i\pi_i(y\cdot g_i+u_i),\qquad
 J=\sum_i j_i(y\cdot g_i+u_i)+y\mathcal L .
$$

Using the field equation, the spatial product rule and $`\mathrm{div}\,y=3`$ gives

```math
 \partial_t D=\mathrm{div}\,J-
 \left(e+\sum_i\pi_i v\cdot g_i\right)+4V-u\cdot\nabla V. \tag{1}
```

In detail, $j_i\cdot g_i=g_i^TB_i g_i-t_i\alpha_i\cdot g_i$ occurs twice from differentiating the multiplier. The second-derivative terms from it combine with the velocity derivative and the potential gradient into $y\cdot\nabla\mathcal L$. The remaining field terms are those in (1). [Current.lean](Current.lean) verifies the contraction algebra.

Let $G_i=B_i+\alpha_i\alpha_i^T$. Assume for every field almost everywhere along the path

$$
 (v-\alpha_i)^T G_i^{-1}(v-\alpha_i)\le(1-\kappa)^2,\qquad 0<\kappa\le1 .
$$

This is the uniform interior condition, seen by completing the square in the wave operator $(\partial_t+\alpha_i\cdot\nabla)^2-G_i:D^2$. The corresponding kinetic and transport terms inside the parentheses in (1) are

$$
 \tfrac12(\pi_i^2+g_i^TG_i g_i)+\pi_i(v-\alpha_i)\cdot g_i .
$$

Each is bounded below by $\kappa(\pi_i^2+g_i^TG_i g_i)/2$ by Cauchy–Schwarz. Positive definiteness and equivalence of fixed quadratic norms therefore bound the parentheses below by $\kappa_0 e$ for some $\kappa_0>0$. The toll of tracking a nearly characteristic path enters this constant.

## 3 · Localizing without losing a sign

For each duration $T\ge R>0$ and $0<\sigma\le1/2$ take

$$
 w=(1+r^2/R^2)^{-\sigma/2},\quad
 f=w\chi(r/T),\quad \eta=(R/T)^\sigma,
$$

where $\chi$ is a fixed smooth nonincreasing cutoff equal to one through radius one and zero from two onwards. We have $r|\nabla w|\le\sigma w$. On the shell $T\le r\le2T$, $w\le\eta$.

For any component the weighted Hardy estimate is

```math
 \int w\,u_i^2/r^2\le\frac4{(1-\sigma)^2}\int w|g_i|^2 .
```

Indeed $\mathrm{div}(w y/r^2)\ge(1-\sigma)w/r^2$. Integrate against $u_i^2$, then use Cauchy–Schwarz and density. The unweighted version follows at $\sigma=0$.

Write $J_f(t)=\int fD$ and $W=\int_0^T\int w e$. There is a constant $C$ independent of $\sigma,R,T$ and the solution such that

```math
\begin{aligned}
 |J_f(t)|&\le C T\eta E,\\
 J_f(T)-J_f(0)&\le-\kappa_0 W+C\sigma W+CT\eta E.
\end{aligned}
```

To see this, $|D|+|J|\le C r(e+\sum_i u_i^2/r^2)$ and $\sup rf\le2T\eta$. In the integrated equation the derivative terms are $f_tD-\nabla f\cdot J$ with $|f_t|\le |v||\nabla f|$. Derivatives of $w$ cost $C\sigma W$ by weighted Hardy. Derivatives of the cutoff cost $CT\eta E$ by ordinary Hardy. Replacing $f$ by $w$ in the negative bulk costs another $\kappa_0 T\eta E$ since $0\le w-f\le\eta$ outside radius $T$. Enlarge $C$ once to cover all these estimates. These bounds also justify the integrated identity along Lipschitz paths by the chain rule almost everywhere.

## 4 · A finite-duration bound

Choose $\sigma=\kappa_0/[2(C+\kappa_0)]$. Inside radius $R$, $w\ge1/2$. The preceding two estimates give

```math
 \boxed{\frac1T\int_0^T\int_{|x-c(t)|\le R} e(t,x)\,dx\,dt
 \le \frac{12C}{\kappa_0} E (R/T)^\sigma .}
```

[Escape.lean](Escape.lean) verifies this implication from the integrated estimates and the limit for $R/T\to0$. The exponent is a sufficient positive exponent. No optimality is claimed. A fixed lower local energy on a set of times of positive lower density contradicts the bound. Isolated visits at arbitrarily late times are not excluded.

This proof uses a virial estimate, a method with a long history in nonlinear wave equations. For background see [Morawetz and Strauss, 1972](https://doi.org/10.1002/cpa.3160250103). The specific estimates, restrictions and moving path are given here to make the inference checkable.
